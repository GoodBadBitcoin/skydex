"""Joint two-body fit of Gaia onboard detections + MPC isolated tracklets (topocentric)."""
import csv, json, math, collections, warnings, urllib.request, urllib.parse
import numpy as np
import orbit_fit as O
warnings.simplefilter("ignore")
def site_helio(code, jds):
    out = {}
    jds = sorted(set(jds))
    for i in range(0, len(jds), 30):
        ch = jds[i:i + 30]
        p = {"format": "text", "COMMAND": "'10'", "OBJ_DATA": "'NO'", "MAKE_EPHEM": "'YES'", "EPHEM_TYPE": "'VECTORS'",
             "CENTER": f"'{code}@399'", "REF_PLANE": "'FRAME'", "VEC_TABLE": "'2'", "OUT_UNITS": "'AU-D'", "CSV_FORMAT": "'YES'",
             "VEC_CORR": "'NONE'", "TLIST": "'" + " ".join(f"{j:.9f}" for j in ch) + "'"}
        txt = urllib.request.urlopen(urllib.request.Request("https://ssd.jpl.nasa.gov/api/horizons.api?" + urllib.parse.urlencode(p), headers={"User-Agent": "python-urllib"}), timeout=120).read().decode()
        rows = [l.split(",") for l in txt.split("$$SOE")[1].split("$$EOE")[0].strip().splitlines() if l.strip()]
        assert len(rows) == len(ch), txt[:800]
        for j, r in zip(ch, rows): out[j] = -np.array([float(r[2]), float(r[3]), float(r[4])])
    return out
B = collections.OrderedDict()
for r in csv.DictReader(open("unmatched_bundles.csv")): B.setdefault(r["number_mp"], []).append(r)
ITF = collections.defaultdict(list)
want = {"C15X2D2", "C14F5P2", "P10DzLB", "P10D7OX", "P10A0v4"}
for r in csv.DictReader(open("itf_2016_2020.csv")):
    if r["trk"] in want: ITF[r["trk"]].append(r)
def gn(x, res, w, iters=30):
    lam = 1e-3; r = res(x) * w; c = r.dot(r)
    for _ in range(iters):
        J = np.zeros((len(r), 6))
        for k in range(6):
            h = 1e-7 * max(1.0, abs(x[k])) if k < 3 else 1e-9; xp = x.copy(); xp[k] += h; J[:, k] = (res(xp) * w - r) / h
        A = J.T @ J; g = J.T @ r
        while True:
            dx = np.linalg.solve(A + lam * np.diag(np.diag(A)), -g); r2 = res(x + dx) * w; c2 = r2.dot(r2)
            if c2 < c: x = x + dx; r = r2; lam = max(lam / 5, 1e-9); done = (c - c2) < 1e-10 * c; c = c2; break
            lam *= 5
            if lam > 1e8: done = True; break
        if done: break
    return x
def full_elements(y, t0):
    K2 = 0.01720209895 ** 2; eps = math.radians(23.4392911)
    R = np.array([[1, 0, 0], [0, math.cos(eps), math.sin(eps)], [0, -math.sin(eps), math.cos(eps)]])
    r = R @ y[:3]; v = R @ y[3:]; h = np.cross(r, v); rn = np.linalg.norm(r)
    ev = np.cross(v, h) / K2 - r / rn; e = np.linalg.norm(ev); a = 1 / (2 / rn - v.dot(v) / K2)
    inc = math.acos(h[2] / np.linalg.norm(h)); nv = np.array([-h[1], h[0], 0.0]); node = math.atan2(nv[1], nv[0]) % (2 * math.pi)
    peri = math.acos(max(-1, min(1, nv.dot(ev) / (np.linalg.norm(nv) * e))))
    if ev[2] < 0: peri = 2 * math.pi - peri
    nu = math.acos(max(-1, min(1, ev.dot(r) / (e * rn))))
    if r.dot(v) < 0: nu = 2 * math.pi - nu
    E = 2 * math.atan2(math.sqrt(1 - e) * math.sin(nu / 2), math.sqrt(1 + e) * math.cos(nu / 2)); M = (E - e * math.sin(E)) % (2 * math.pi)
    n = math.degrees(math.sqrt(K2 / a ** 3))
    return {"a": round(float(a), 5), "e": round(float(e), 5), "i": round(math.degrees(inc), 4), "node": round(math.degrees(node), 4),
            "peri": round(math.degrees(peri), 4), "M0": round(math.degrees(M), 4), "n": round(n, 7), "epoch": round(t0, 5)}
RESULTS = []
def run(bundles, trks):
    rows = sorted(sum((B[k] for k in bundles), []), key=lambda r: float(r["epoch"]))
    f = O.fit(rows); x = np.array(f["state"]); t0 = f["t0_jd_tdb"]
    tg = np.array([O.tcb_epoch_to_jd_tdb(float(r["epoch"])) for r in rows]); E = O.earth_helio(list(tg))
    og = np.array([E[j][0] for j in tg]) + np.array([[float(r[c]) for c in ("x_gaia_geocentric", "y_gaia_geocentric", "z_gaia_geocentric")] for r in rows])
    rg = [float(r["ra"]) for r in rows]; dg = [float(r["dec"]) for r in rows]
    print("\n===", bundles, "Gaia only: n", f["n"], "arc", f["span_d"], "rms", f["rms_arcsec"], "a e i", f["a_au"], f["e"], f["inc_deg"])
    for use in ([trks[0]], trks) if len(trks) > 1 else ([trks[0]],):
        obs = sum((ITF[t] for t in use), [])
        tt = [round(float(r["jd_utc"]) + 69.184 / 86400, 9) for r in obs]; S = {}
        for code in {r["code"] for r in obs}: S[code] = site_helio(code, [t for t, r in zip(tt, obs) if r["code"] == code])
        ot = np.array([S[r["code"]][t] for t, r in zip(tt, obs)])
        t = np.concatenate([tg, tt]); P = np.vstack([og, ot]); ra = np.array(rg + [float(r["ra"]) for r in obs]); dec = np.array(dg + [float(r["dec"]) for r in obs])
        w = np.concatenate([np.full(2 * len(tg), 1 / 0.06), np.full(2 * len(tt), 1 / 0.25)])
        res = lambda y: O.residuals(y, t, P, ra, dec, t0)
        pre = O.residuals(x, t, P, ra, dec, t0)[2 * len(tg):]
        y = gn(x.copy(), res, w); r = res(y); a, e, inc, q = O.elements(y[:3], y[3:])
        rgaia = r[:2 * len(tg)]; rgr = r[2 * len(tg):]
        print(" tracklets", use, "| total arc %.1f d" % (t.max() - t.min()), "| prediction miss before fit (arcsec):", [round(float(v), 1) for v in pre[:2]])
        print("   after joint fit: Gaia rms %.3f max %.2f | ground rms %.2f max %.2f | a %.4f e %.4f i %.3f" % (math.sqrt(rgaia.dot(rgaia) / len(rgaia)), abs(rgaia).max(), math.sqrt(rgr.dot(rgr) / len(rgr)), abs(rgr).max(), a, e, inc))
        print("   ground residuals:", [round(float(v), 2) for v in rgr])
        if use == trks:
            RESULTS.append({"bundles": bundles, "tracklets": trks, "n_gaia": len(tg), "n_ground": len(tt), "arc_d": round(float(t.max() - t.min()), 2),
                "gaia_only": {k: f[k] for k in ("span_d", "rms_arcsec", "a_au", "e", "inc_deg")}, "prefit_miss_arcsec": [round(float(v), 2) for v in pre],
                "gaia_rms_arcsec": round(math.sqrt(rgaia.dot(rgaia) / len(rgaia)), 3), "gaia_max_arcsec": round(float(abs(rgaia).max()), 3),
                "ground_rms_arcsec": round(math.sqrt(rgr.dot(rgr) / len(rgr)), 3), "ground_max_arcsec": round(float(abs(rgr).max()), 3),
                "ground_residuals_arcsec": [round(float(v), 3) for v in rgr], "elements_ecl_j2000": full_elements(y, t0),
                "obs_jd_tdb": [round(float(v), 5) for v in sorted(t)], "state_icrf_helio_au_aud": [float(v) for v in y], "t0_jd_tdb": t0,
                "first": {"ra": rows[0]["ra"], "dec": rows[0]["dec"], "epoch": rows[0]["epoch"], "g": rows[0]["approx_g_mag"]}})
run(["-4159179792", "-4158481698"], ["C14F5P2", "C15X2D2"])
run(["-4163298756", "-4161142666"], ["P10D7OX", "P10DzLB"])
run(["-4160102809", "-4159353812"], ["P10A0v4"])
json.dump(RESULTS, open("joint_itf.json", "w"), indent=1)
