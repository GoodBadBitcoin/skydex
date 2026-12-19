"""Search the MPC isolated tracklet file along the precise Gaia orbits (pfit.json), all years where the prediction
uncertainty (from the fit covariance, propagated with a sample swarm) stays below MAXSIG arcsec along the track.
usage: python psearch.py itf.txt.gz [min_arc_days=2] [ra_shift dec_shift]  -> psearch.jsonl (or psearch_ctl_<shift>.jsonl)
A tracklet is a candidate when >= 2 of its observations lie inside the uncertainty strip and it moves with the
nearest swarm orbit (offset changes by < 4 arcsec across the tracklet)."""
import json, sys, os, math, collections, numpy as np, nb, itf_np
PS_IN = os.environ.get("PS_IN", "pfit.json"); PS_OUT = os.environ.get("PS_OUT", "psearch.jsonl")
MAXSIG = 3600.0; NS = 300
src = sys.argv[1]; MINARC = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0
SH = (float(sys.argv[3]), float(sys.argv[4])) if len(sys.argv) > 4 else (0.0, 0.0)
JD, RA, DEC, TRK, CODE, MAG = itf_np.load(src); RA = (RA + SH[0]) % 360; DEC = np.clip(DEC + SH[1], -89.9, 89.9)
TT = JD + 69.184/86400
def herm(tab, grid0, t):
    """tab (n,6) or (M,n,6) on a 1-day grid starting at grid0; t array (N) -> pos (...,N,3), vel."""
    u = t - grid0; i = np.floor(u).astype(int); s = (u - i)
    p0, v0, p1, v1 = tab[..., i, :3], tab[..., i, 3:], tab[..., i + 1, :3], tab[..., i + 1, 3:]; s = s[:, None]
    pos = (2*s**3 - 3*s**2 + 1)*p0 + (s**3 - 2*s**2 + s)*v0 + (-2*s**3 + 3*s**2)*p1 + (s**3 - s**2)*v1
    vel = (6*s**2 - 6*s)*p0 + (3*s**2 - 4*s + 1)*v0 + (-6*s**2 + 6*s)*p1 + (3*s**2 - 2*s)*v1
    return pos, vel
def tangent(d, d0):
    """Offsets (arcsec) of directions d (...,3) from reference directions d0 (N,3) in local east/north."""
    u0 = d0/np.linalg.norm(d0, axis=-1, keepdims=True); u = d/np.linalg.norm(d, axis=-1, keepdims=True)
    east = np.cross(np.array([0, 0, 1.0]), u0); east /= np.linalg.norm(east, axis=-1, keepdims=True); north = np.cross(u0, east)
    return np.sum(u*east, -1)*206264.8, np.sum(u*north, -1)*206264.8
out = open(PS_OUT if SH == (0.0, 0.0) else "psearch_ctl_%+.1f_%+.1f.jsonl" % SH, "w")
rng = np.random.default_rng(1)
for f in json.load(open(PS_IN)):
    if f["arc_d"] < MINARC: continue
    x = np.array(f["state"]); cov = np.array(f["cov"])*max(1.0, f["chi2"]/f["dof"]); t0 = f["t0"]
    S = np.vstack([x, rng.multivariate_normal(x, cov, NS)])
    g0 = math.floor(max(nb.JD0 + 3, TT[0], 2455197.5)) + 0.5; g1 = math.floor(min(nb.JD1 - 3, TT[-1])) - 0.5; grid = np.arange(g0, g1 + 0.5, 1.0)
    R, V = nb.propagate(S, t0, grid, hmax=1.0); tab = np.concatenate([R, V], axis=2)            # (M, n, 6)
    E = nb.EPH["399"][(grid - nb.JD0).astype(int)]                                              # Earth on the grid
    dx, dy = tangent(R - E[None, :, :3], (R[0] - E[:, :3]))                                      # swarm offsets from nominal, (M,n)
    sig = np.zeros((len(grid), 2)); ax = np.zeros((len(grid), 2))
    for k in range(len(grid)):
        Cm = np.cov(np.vstack([dx[1:, k], dy[1:, k]])); ev, evec = np.linalg.eigh(Cm); sig[k] = np.sqrt(ev[1]), np.sqrt(max(ev[0], 0)); ax[k] = evec[:, 1]
    ok = sig[:, 0] < MAXSIG; days = grid[ok]
    lo, hi = np.searchsorted(TT, days.min()), np.searchsorted(TT, days.max())
    idx = np.arange(lo, hi); tt = TT[idx]; k = np.clip(np.round(tt - g0).astype(int), 0, len(grid) - 1); idx = idx[ok[k]]; tt = TT[idx]; k = k[ok[k]]
    # nominal prediction with light time, geocentre
    e, _ = herm(nb.EPH["399"], nb.JD0, tt); p, v = herm(tab[0], g0, tt); lt = np.linalg.norm(p - e, axis=1)/nb.C; p = p - v*lt[:, None]
    ra, dec = np.radians(RA[idx]), np.radians(DEC[idx]); od = np.stack([np.cos(dec)*np.cos(ra), np.cos(dec)*np.sin(ra), np.sin(dec)], 1)
    ox, oy = tangent(od, p - e); front = np.sum(od*(p - e), 1) > 0
    par = ox*ax[k, 0] + oy*ax[k, 1]; perp = -ox*ax[k, 1] + oy*ax[k, 0]
    m = front & (np.abs(par) < 4*sig[k, 0] + 20) & (np.abs(perp) < 4*sig[k, 1] + 20)
    cand = collections.defaultdict(list)
    for j in np.nonzero(m)[0]: cand[TRK[idx[j]]].append(j)
    hits = []
    for trk, js in cand.items():
        if len(js) < 2 or tt[js[-1]] - tt[js[0]] < 0.005: continue
        ja, jb = js[0], js[-1]; tab_t = np.array([tt[ja], tt[jb]])
        ee, _ = herm(nb.EPH["399"], nb.JD0, tab_t); pp, vv = herm(tab, g0, tab_t); ltt = np.linalg.norm(pp - ee[None], axis=2)/nb.C; pp = pp - vv*ltt[:, :, None]
        sx, sy = tangent(od[[ja, jb]][None], pp - ee[None])                                   # offsets of the 2 obs from each swarm orbit (M,2)
        best = int(np.argmin(np.hypot(sx[:, 0], sy[:, 0]))); dd = math.hypot(sx[best, 1] - sx[best, 0], sy[best, 1] - sy[best, 0])
        # co-motion is nearly the same for every swarm orbit near the tracklet; use the nearest one
        if dd < 4.0: hits.append(dict(trk=str(trk), n=len(js), jd=float(JD[idx[ja]]), dt_from_gaia_d=float(tt[ja] - t0), code=str(CODE[idx[ja]]), mag=float(MAG[idx[ja]]),
                                      par_arcsec=float(par[ja]), perp_arcsec=float(perp[ja]), sig_par=float(sig[k[ja], 0]), sig_perp=float(sig[k[ja], 1]), nearest_swarm_arcsec=float(math.hypot(sx[best, 0], sy[best, 0])), comotion_arcsec=dd))
    hits.sort(key=lambda h: h["jd"])
    rec = dict(bundles=f["bundles"], arc_d=f["arc_d"], usable_days=int(ok.sum()), usable_from=float(days.min()), usable_to=float(days.max()), obs_tested=int(len(idx)), obs_in_strip=int(m.sum()), hits=hits)
    out.write(json.dumps(rec) + "\n"); out.flush()
    print(f["bundles"], "arc %.1f usable %d d (JD %.0f..%.0f, %+.0f..%+.0f d) tested %d in strip %d hits %d" % (f["arc_d"], ok.sum(), days.min(), days.max(), days.min() - t0, days.max() - t0, len(idx), m.sum(), len(hits)), flush=True)
    for h in hits: print("    %-10s n%d %s JD %.3f (%+.0f d) mag %.1f par %+.0f (sig %.0f) perp %+.1f (sig %.1f) nearest %.1f comotion %.2f" % (h["trk"], h["n"], h["code"], h["jd"], h["dt_from_gaia_d"], h["mag"], h["par_arcsec"], h["sig_par"], h["perp_arcsec"], h["sig_perp"], h["nearest_swarm_arcsec"], h["comotion_arcsec"]), flush=True)
