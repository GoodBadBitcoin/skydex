"""Precise refit of the unidentified objects with Gaia DR4 per-CCD astrometry (sso_obs_type5.csv), n-body.
usage: python pfit.py            -> pfit.json (state, covariance, elements for every object of objects.json that is not 'known')
       python pfit.py b1 b2 ...  -> fit one object given its bundle ids, print only"""
import csv, json, sys, collections, numpy as np, nb
import orbit_fit as O
def data():
    P = collections.defaultdict(list)
    for r in csv.DictReader(open("sso_obs_type5.csv")): P[r["source_id"]].append(r)
    B = collections.defaultdict(list)
    for r in csv.DictReader(open("unmatched_bundles.csv")): B[r["number_mp"]].append(r)
    return P, B
def prep(rows):
    rows = sorted(rows, key=lambda r: float(r["epoch"]))
    t = np.array([nb.tcb_epoch_to_jd_tdb(float(r["epoch"])) for r in rows]); obs = np.array([[float(r[c]) for c in ("x_gaia", "y_gaia", "z_gaia")] for r in rows])
    ra = np.array([float(r["ra"]) for r in rows]); dec = np.array([float(r["dec"]) for r in rows])
    return rows, t, obs, ra, dec, nb.whiten(rows)
def fit(bundles, P, B, start=None):
    rows, t, obs, ra, dec, W = prep(sum((P[b] for b in bundles), []))
    if start is None:
        f = O.fit(sum((B[b] for b in bundles), [])); t0 = f["t0_jd_tdb"]; sp, sv = nb.body("10", t0)
        S0 = np.array(f["state"]) + np.concatenate([sp, sv])
    else: S0, t0 = start
    x, c, cov, raw = nb.fit6(S0, t0, t, obs, ra, dec, W)
    # along-scan residuals: project raw on the minor axis of each error ellipse
    al = []
    for r, w in zip(raw, W):
        Cm = np.linalg.inv(w.T @ w); ev, evec = np.linalg.eigh(Cm); al.append((r @ evec[:, 0], np.sqrt(ev[0])))
    al = np.array(al); a, e, inc, q = nb.elements(x[None], t0)
    return dict(bundles=bundles, n_ccd=len(t), n_transits=len({r["transit_id"] for r in rows}), arc_d=float(t[-1] - t[0]), t0=t0, state=x.tolist(), cov=cov.tolist(),
                chi2=float(c), dof=2*len(t) - 6, al_rms_mas=float(np.sqrt(np.mean(al[:, 0]**2))), al_sigma_med_mas=float(np.median(al[:, 1])),
                a=float(a[0]), e=float(e[0]), i=float(inc[0]), q=float(q[0]), t_first=float(t[0]), t_last=float(t[-1]))
if __name__ == "__main__":
    P, B = data()
    if len(sys.argv) > 1:
        f = fit(sys.argv[1:], P, B); f.pop("cov"); print(json.dumps(f, indent=1)); sys.exit()
    out = []
    for o in json.load(open("objects.json")):
        if o["st"] == "known" or not all(P.get(b) for b in o["bundles"]): continue
        try: f = fit(o["bundles"], P, B)
        except Exception as ex: print(o["bundles"], "FAILED", repr(ex)[:200], flush=True); continue
        f["st"] = o["st"]; out.append(f)
        print(o["bundles"], "ccd %d tr %d arc %.2f chi2/dof %.1f/%d AL rms %.1f mas (sigma %.1f) a %.3f e %.3f i %.2f" % (f["n_ccd"], f["n_transits"], f["arc_d"], f["chi2"], f["dof"], f["al_rms_mas"], f["al_sigma_med_mas"], f["a"], f["e"], f["i"]), flush=True)
        json.dump(out, open("pfit.json", "w"), indent=1)
