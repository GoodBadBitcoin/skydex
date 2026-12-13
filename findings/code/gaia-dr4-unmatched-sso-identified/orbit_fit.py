"""Fit a heliocentric two-body orbit to one Gaia onboard-detection bundle.
Usage: python orbit_fit.py <csv with rows of one object> [label]
Observer: Gaia = Earth (JPL Horizons, heliocentric ICRF) + Gaia geocentric vector from the table.
Method: grid of trial distances at first and last detection (systematic ranging) -> Gauss-Newton on 6 state parameters.
"""
import csv, json, math, sys, urllib.request, urllib.parse
import numpy as np
K2 = 0.01720209895 ** 2   # GM_sun, au^3/d^2
C = 173.1446326846693     # speed of light, au/d
def tcb_epoch_to_jd_tdb(ep):
    jd_tcb = 2455197.5 + ep
    return jd_tcb - (1.550519768e-8 * (jd_tcb - 2443144.5003725) * 86400.0 - 6.55e-5) / 86400.0
def earth_helio(jds):
    out = {}
    for i in range(0, len(jds), 40):
        chunk = jds[i:i + 40]
        p = {"format": "text", "COMMAND": "'399'", "OBJ_DATA": "'NO'", "MAKE_EPHEM": "'YES'", "EPHEM_TYPE": "'VECTORS'",
             "CENTER": "'500@10'", "REF_PLANE": "'FRAME'", "VEC_TABLE": "'2'", "OUT_UNITS": "'AU-D'", "CSV_FORMAT": "'YES'",
             "VEC_CORR": "'NONE'", "TLIST": "'" + " ".join(f"{j:.9f}" for j in chunk) + "'"}
        url = "https://ssd.jpl.nasa.gov/api/horizons.api?" + urllib.parse.urlencode(p)
        txt = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "python-urllib"}), timeout=120).read().decode()
        body = txt.split("$$SOE")[1].split("$$EOE")[0]
        rows = [l.split(",") for l in body.strip().splitlines() if l.strip()]
        assert len(rows) == len(chunk), txt[:1500]
        for j, r in zip(chunk, rows):
            assert abs(float(r[0]) - j) < 1e-6
            out[j] = (np.array([float(r[2]), float(r[3]), float(r[4])]), np.array([float(r[5]), float(r[6]), float(r[7])]))
    return out
def stumpff(z):
    if z > 1e-6: s = math.sqrt(z); return (1 - math.cos(s)) / z, (s - math.sin(s)) / s ** 3
    if z < -1e-6: s = math.sqrt(-z); return (math.cosh(s) - 1) / (-z), (math.sinh(s) - s) / s ** 3
    return 0.5 - z / 24, 1 / 6 - z / 120
def propagate(r0, v0, dt):
    """Universal-variable Kepler propagation."""
    r0n = np.linalg.norm(r0); vr0 = r0.dot(v0) / r0n; alpha = 2 / r0n - v0.dot(v0) / K2
    sq = math.sqrt(K2); chi = sq * abs(alpha) * dt if abs(alpha) > 1e-9 else sq * dt / r0n
    for _ in range(60):
        z = alpha * chi * chi; c2, c3 = stumpff(z)
        F = r0n * vr0 / sq * chi * chi * c2 + (1 - alpha * r0n) * chi ** 3 * c3 + r0n * chi - sq * dt
        dF = r0n * vr0 / sq * chi * (1 - z * c3) + (1 - alpha * r0n) * chi * chi * c2 + r0n
        d = F / dF; chi -= d
        if abs(d) < 1e-13: break
    z = alpha * chi * chi; c2, c3 = stumpff(z)
    f = 1 - chi * chi / r0n * c2; g = dt - chi ** 3 * c3 / sq
    r = f * r0 + g * v0; rn = np.linalg.norm(r)
    fd = sq / (rn * r0n) * (z * c3 - 1) * chi; gd = 1 - chi * chi / rn * c2
    return r, fd * r0 + gd * v0
def unit(ra, dec):
    ra, dec = np.radians(ra), np.radians(dec)
    return np.array([np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec)])
def residuals(x, t, obs_pos, ra, dec, t0):
    res = []
    for i in range(len(t)):
        lt = 0.0
        for _ in range(3):
            r, _v = propagate(x[:3], x[3:], t[i] - t0 - lt); d = r - obs_pos[i]; lt = np.linalg.norm(d) / C
        dn = d / np.linalg.norm(d)
        pra = math.degrees(math.atan2(dn[1], dn[0])) % 360; pdec = math.degrees(math.asin(dn[2]))
        dra = ((ra[i] - pra + 180) % 360 - 180) * math.cos(math.radians(dec[i])) * 3600
        res += [dra, (dec[i] - pdec) * 3600]
    return np.array(res)
def gauss_newton(x, args, iters=40):
    lam = 1e-3; r = residuals(x, *args); c = r.dot(r)
    for _ in range(iters):
        J = np.zeros((len(r), 6))
        for k in range(6):
            h = 1e-7 * max(1.0, abs(x[k])) if k < 3 else 1e-9
            xp = x.copy(); xp[k] += h; J[:, k] = (residuals(xp, *args) - r) / h
        A = J.T @ J; g = J.T @ r
        try: dx = np.linalg.solve(A + lam * np.diag(np.diag(A)), -g)
        except np.linalg.LinAlgError: break
        xn = x + dx
        try: rn = residuals(xn, *args); cn = rn.dot(rn)
        except Exception: cn = float("inf")
        if not np.isfinite(cn) or cn > c: lam *= 10
        else:
            conv = (c - cn) < 1e-10 * max(c, 1e-12); x, r, c = xn, rn, cn; lam = max(lam / 5, 1e-9)
            if conv: break
        if lam > 1e8: break
    return x, r
def elements(r, v):
    h = np.cross(r, v); rn = np.linalg.norm(r); e_vec = np.cross(v, h) / K2 - r / rn; e = np.linalg.norm(e_vec)
    a = 1 / (2 / rn - v.dot(v) / K2)
    eps = math.radians(23.4392911); R = np.array([[1, 0, 0], [0, math.cos(eps), math.sin(eps)], [0, -math.sin(eps), math.cos(eps)]])
    he = R @ h; inc = math.degrees(math.acos(he[2] / np.linalg.norm(he)))
    return a, e, inc, a * (1 - e)
def fit(rows, label=""):
    rows = sorted(rows, key=lambda r: float(r["epoch"]))
    t = np.array([tcb_epoch_to_jd_tdb(float(r["epoch"])) for r in rows])
    ra = np.array([float(r["ra"]) for r in rows]); dec = np.array([float(r["dec"]) for r in rows])
    eh = earth_helio(list(t))
    gpos = np.array([[float(r[c]) for c in ("x_gaia_geocentric", "y_gaia_geocentric", "z_gaia_geocentric")] for r in rows])
    obs = np.array([eh[j][0] for j in t]) + gpos
    t0 = float(t.mean()); args = (t, obs, ra, dec, t0)
    u1, u2 = unit(ra[0], dec[0]), unit(ra[-1], dec[-1]); best = None; sols = []
    grid = [0.02, 0.05, 0.1, 0.2, 0.4, 0.7, 1.0, 1.4, 1.9, 2.5, 3.5, 5, 8, 15, 30, 45]
    for rho in grid:
        for fac in (0.97, 1.0, 1.03):
            p1 = obs[0] + rho * u1; p2 = obs[-1] + rho * fac * u2; v = (p2 - p1) / (t[-1] - t[0])
            x0 = np.concatenate([(p1 + p2) / 2, v])
            try: x, r = gauss_newton(x0, args)
            except Exception: continue
            rms = math.sqrt(r.dot(r) / len(r)); sols.append((rms, rho, x))
            if best is None or rms < best[0]: best = (rms, x, r)
    rms, x, r = best
    a, e, inc, q = elements(x[:3], x[3:])
    imid = len(t) // 2; rr, _ = propagate(x[:3], x[3:], t[imid] - t0)
    out = {"label": label, "n": len(rows), "span_d": round(float(t[-1] - t[0]), 3), "rms_arcsec": round(rms, 3),
           "a_au": round(float(a), 4), "e": round(float(e), 4), "inc_deg": round(inc, 3), "q_au": round(float(q), 4),
           "helio_dist_au": round(float(np.linalg.norm(rr)), 4), "gaia_dist_au": round(float(np.linalg.norm(rr - obs[imid])), 4),
           "max_abs_res": round(float(np.abs(r).max()), 2)}
    # how well is distance constrained: best rms for solutions grouped by resulting Gaia distance
    alt = sorted({(round(s[0], 2), round(float(np.linalg.norm(s[2][:3] - obs.mean(axis=0))), 2)) for s in sols})[:6]
    out["other_minima_rms_dist"] = alt
    out["state"] = [float(v) for v in x]; out["t0_jd_tdb"] = t0
    return out
if __name__ == "__main__":
    rows = list(csv.DictReader(open(sys.argv[1])))
    print(json.dumps(fit(rows, sys.argv[2] if len(sys.argv) > 2 else ""), indent=1))
