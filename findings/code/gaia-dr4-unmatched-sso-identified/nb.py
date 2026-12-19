"""Barycentric n-body propagation (Sun + 8 planet systems from JPL Horizons, cached) and precise-astrometry fits.
All times JD TDB, units au and days, frame ICRF. Vectorised over many orbits at once."""
import os, math, urllib.request, urllib.parse, numpy as np
BODIES = {"10": 2.9591220828559e-4, "1": 4.9125e-11, "2": 7.2435e-10, "3": 8.9970e-10, "4": 9.5495e-11,
          "5": 2.8253e-7, "6": 8.4597e-8, "7": 1.2920e-8, "8": 1.5244e-8}
JD0, JD1 = 2454832.5, 2461500.5   # 2009-01 to 2027-04
C = 173.1446326846693
def _fetch(cmd):
    p = {"format": "text", "COMMAND": "'%s'" % cmd, "OBJ_DATA": "'NO'", "MAKE_EPHEM": "'YES'", "EPHEM_TYPE": "'VECTORS'", "CENTER": "'500@0'",
         "REF_PLANE": "'FRAME'", "VEC_TABLE": "'2'", "OUT_UNITS": "'AU-D'", "CSV_FORMAT": "'YES'", "VEC_CORR": "'NONE'",
         "START_TIME": "'JD%.1f'" % JD0, "STOP_TIME": "'JD%.1f'" % JD1, "STEP_SIZE": "'1d'"}
    txt = urllib.request.urlopen(urllib.request.Request("https://ssd.jpl.nasa.gov/api/horizons.api?" + urllib.parse.urlencode(p), headers={"User-Agent": "python-urllib"}), timeout=180).read().decode()
    rows = [l.split(",") for l in txt.split("$$SOE")[1].split("$$EOE")[0].strip().splitlines()]
    a = np.array([[float(x) for x in r[2:8]] for r in rows]); assert len(a) == int(JD1 - JD0) + 1 and abs(float(rows[0][0]) - JD0) < 1e-6
    return a
def load():
    fn = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ephem_cache.npz")
    if os.path.exists(fn): return dict(np.load(fn))
    d = {k: _fetch(k) for k in list(BODIES) + ["399"]}; np.savez(fn, **d); return d
EPH = load(); PERT = np.stack([EPH[k] for k in BODIES]); GM = np.array(list(BODIES.values()))
def _herm(tab, t):
    """tab (..., n, 6) on a 1-day grid; t scalar -> pos, vel."""
    u = t - JD0; i = int(math.floor(u)); s = u - i
    p0, v0, p1, v1 = tab[..., i, :3], tab[..., i, 3:], tab[..., i + 1, :3], tab[..., i + 1, 3:]
    h00, h10, h01, h11 = 2*s**3 - 3*s**2 + 1, s**3 - 2*s**2 + s, -2*s**3 + 3*s**2, s**3 - s**2
    d00, d10, d01, d11 = 6*s**2 - 6*s, 3*s**2 - 4*s + 1, -6*s**2 + 6*s, 3*s**2 - 2*s
    return h00*p0 + h10*v0 + h01*p1 + h11*v1, d00*p0 + d10*v0 + d01*p1 + d11*v1
def body(k, t): return _herm(EPH[k], t)
def acc(r, t, v=None):
    pp, pv = _herm(PERT, t); d = r[:, None, :] - pp[None, :, :]
    a = -(GM[None, :, None] * d / (np.sum(d*d, axis=2) ** 1.5)[:, :, None]).sum(axis=1)
    if v is not None:   # Schwarzschild term of the Sun (general relativity)
        rs = d[:, 0, :]; vs = v - pv[0][None]; rn = np.linalg.norm(rs, axis=1)[:, None]; mu = GM[0]
        a = a + mu/(C*C*rn**3) * ((4*mu/rn - np.sum(vs*vs, 1)[:, None])*rs + 4*np.sum(rs*vs, 1)[:, None]*vs)
    return a
def _rk4(r, v, t, h):
    k1v = acc(r, t, v); k1r = v
    k2r = v + 0.5*h*k1v; k2v = acc(r + 0.5*h*k1r, t + 0.5*h, k2r)
    k3r = v + 0.5*h*k2v; k3v = acc(r + 0.5*h*k2r, t + 0.5*h, k3r)
    k4r = v + h*k3v; k4v = acc(r + h*k3r, t + h, k4r)
    return r + h/6*(k1r + 2*k2r + 2*k3r + k4r), v + h/6*(k1v + 2*k2v + 2*k3v + k4v)
def propagate(S, t0, times, hmax=0.5):
    """S (M,6) at t0 -> R (M,N,3), V (M,N,3) at the given times (any order)."""
    times = np.asarray(times, float); M = len(S); R = np.zeros((M, len(times), 3)); V = np.zeros_like(R)
    for sign in (1, -1):
        idx = [i for i in np.argsort(sign*times) if sign*(times[i] - t0) >= 0 and (sign > 0 or times[i] != t0)]
        r, v, t = S[:, :3].copy(), S[:, 3:].copy(), t0
        for i in idx:
            dt = times[i] - t; n = max(1, int(math.ceil(abs(dt)/hmax))) if dt != 0 else 0
            for _ in range(n): r, v = _rk4(r, v, t, dt/n); t += dt/n
            R[:, i], V[:, i] = r, v
    return R, V
def radec(S, t0, times, obs):
    """Astrometric direction seen from obs (N,3) at times; first-order light time. Returns ra, dec in degrees (M,N) and distance."""
    R, V = propagate(S, t0, times); d = R - obs[None]; lt = np.linalg.norm(d, axis=2)/C; d = d - V*lt[:, :, None]
    rho = np.linalg.norm(d, axis=2)
    return np.degrees(np.arctan2(d[..., 1], d[..., 0])) % 360, np.degrees(np.arcsin(d[..., 2]/rho)), rho
def whiten(rows):
    """Per-observation 2x2 matrices W with W^T W = C^-1 (C = random + systematic covariance, mas^2, in ra*cos(dec), dec)."""
    W = []
    for r in rows:
        Cm = np.zeros((2, 2))
        for s in ("random", "systematic"):
            a, d, c = float(r["ra_error_" + s]), float(r["dec_error_" + s]), float(r["ra_dec_correlation_" + s])
            Cm += np.array([[a*a, a*d*c], [a*d*c, d*d]])
        Cm += np.eye(2) * 1.0   # 1 mas floor
        W.append(np.linalg.cholesky(np.linalg.inv(Cm)).T)
    return np.array(W)
def resid(S, t0, t, obs, ra, dec, W):
    """Whitened residuals (M, 2N); also raw residuals in mas (M,N,2)."""
    pra, pdec, _ = radec(S, t0, t, obs)
    dx = ((ra[None] - pra + 180) % 360 - 180) * np.cos(np.radians(dec))[None] * 3.6e6; dy = (dec[None] - pdec) * 3.6e6
    raw = np.stack([dx, dy], axis=2); w = np.einsum('nij,mnj->mni', W, raw)
    return w.reshape(len(S), -1), raw
def fit6(S0, t0, t, obs, ra, dec, W, iters=30):
    """Levenberg-Marquardt on the 6 state components. Returns state, chi2, covariance, raw residuals."""
    x = np.array(S0, float); sc = np.array([1e-7]*3 + [1e-9]*3); lam = 1e-3
    r, raw = resid(x[None], t0, t, obs, ra, dec, W); r = r[0]; c = r @ r
    for _ in range(iters):
        P = x[None] + np.diag(sc); rp, _ = resid(P, t0, t, obs, ra, dec, W); J = ((rp - r[None]) / sc[:, None]).T
        A = J.T @ J; g = J.T @ r; D = np.diag(np.diag(A))
        ok = False
        for _k in range(12):
            try: dx = np.linalg.solve(A + lam*D, -g)
            except np.linalg.LinAlgError: lam *= 10; continue
            rn, rawn = resid((x + dx)[None], t0, t, obs, ra, dec, W); rn = rn[0]; cn = rn @ rn
            if np.isfinite(cn) and cn < c: ok = True; break
            lam *= 10
        if not ok: break
        conv = c - cn < 1e-6; x, r, raw, c = x + dx, rn, rawn, cn; lam = max(lam/5, 1e-9)
        if conv: break
    P = x[None] + np.diag(sc); rp, _ = resid(P, t0, t, obs, ra, dec, W); J = ((rp - r[None]) / sc[:, None]).T
    cov = np.linalg.pinv(J.T @ J)
    return x, c, cov, raw[0]
K2 = BODIES["10"]
def elements(S, t):
    """Heliocentric osculating a, e, i (ecliptic), q for barycentric states S (M,6) at time t."""
    sp, sv = body("10", t); r = S[:, :3] - sp; v = S[:, 3:] - sv
    h = np.cross(r, v); rn = np.linalg.norm(r, axis=1); ev = np.cross(v, h)/K2 - r/rn[:, None]; e = np.linalg.norm(ev, axis=1)
    a = 1/(2/rn - np.sum(v*v, axis=1)/K2); eps = math.radians(23.4392911)
    hz = -math.sin(eps)*h[:, 1] + math.cos(eps)*h[:, 2]; inc = np.degrees(np.arccos(hz/np.linalg.norm(h, axis=1)))
    return a, e, inc, a*(1 - e)
def tcb_epoch_to_jd_tdb(ep):
    jd = 2455197.5 + ep
    return jd - (1.550519768e-8 * (jd - 2443144.5003725) * 86400.0 - 6.55e-5) / 86400.0
