"""Joint n-body fits: Gaia precise astrometry + candidate ground tracklets from psearch.jsonl, with real observatory
positions. Tracklets are added one at a time, nearest in time first; one is kept when its residual rms stays below
1 arcsec and the Gaia fit does not degrade. usage: python jointfit.py itf.txt.gz [psearch file] -> jointfit.json"""
import json, sys, math, numpy as np, nb, pfit, itf_np
SIG_G = 500.0   # mas, assumed error of a ground observation (also absorbs model error over years)
OC = {}
for l in open("obscodes.txt", encoding="latin-1"):
    try: OC[l[0:3]] = (float(l[4:13]), float(l[13:21]), float(l[21:30]))
    except ValueError: pass
def site(code, jd_utc):
    """Barycentric ICRF position of an observatory (au); precession since J2000 applied about the pole only."""
    lon, rc, rs = OC[code]; T = (jd_utc - 2451545.0)
    th = math.radians((280.46061837 + 360.98564736629*T + lon) % 360) - math.radians(46.1/3600*T/365.25)
    e, _ = nb.body("399", jd_utc + 69.184/86400)
    return e + np.array([rc*math.cos(th), rc*math.sin(th), rs]) * 6378.137/149597870.7
def run(src, sfile="psearch.jsonl"):
    JD, RA, DEC, TRK, CODE, MAG = itf_np.load(src)
    if "_ctl_" in sfile:   # shifted-sky control: apply the same shift as psearch.py
        a, b = sfile.replace(".jsonl", "").split("_")[-2:]; RA = (RA + float(a)) % 360; DEC = np.clip(DEC + float(b), -89.9, 89.9)
    P, B = pfit.data(); PF = {tuple(f["bundles"]): f for f in json.load(open("pfit.json"))}
    out = []
    for l in open(sfile):
        s = json.loads(l); f = PF[tuple(s["bundles"])]
        rows, t, obs, ra, dec, W = pfit.prep(sum((P[b] for b in s["bundles"]), []))
        x = np.array(f["state"]); t0 = f["t0"]; chi_g0 = f["chi2"]; ng = len(t); kept = []; rej = []
        T_, O_, RA_, DE_, W_ = t, obs, ra, dec, W
        print("\n==", s["bundles"], "Gaia chi2 %.1f (n %d)" % (chi_g0, ng), flush=True)
        for h in sorted(s["hits"], key=lambda h: abs(h["dt_from_gaia_d"])):
            j = np.nonzero(TRK == h["trk"])[0]
            if any(c not in OC for c in CODE[j]): rej.append(dict(trk=h["trk"], why="no observatory position")); continue
            tt = JD[j] + 69.184/86400; oo = np.array([site(c, d) for c, d in zip(CODE[j], JD[j])])
            T2 = np.concatenate([T_, tt]); O2 = np.vstack([O_, oo]); R2 = np.concatenate([RA_, RA[j]]); D2 = np.concatenate([DE_, DEC[j]])
            W2 = np.concatenate([W_, np.repeat(np.eye(2)[None]/SIG_G, len(j), 0)])
            xn, c, cov, raw = nb.fit6(x, t0, T2, O2, R2, D2, W2, iters=25)
            wres = np.einsum('nij,nj->ni', W2, raw); chi_g = float((wres[:ng]**2).sum()); new = raw[-len(j):]; rms = float(np.sqrt((new**2).sum(1).mean()))/1000
            allg = raw[ng:]; rms_all = float(np.sqrt((allg**2).sum(1).mean()))/1000
            good = rms < 1.0 and rms_all < 1.0 and chi_g < chi_g0 + 25
            print("  %-9s %s %+6.0f d n%d: tracklet rms %.2f\"  all ground rms %.2f\"  Gaia chi2 %.1f  -> %s" % (h["trk"], h["code"], h["dt_from_gaia_d"], len(j), rms, rms_all, chi_g, "KEEP" if good else "reject"), flush=True)
            if good:
                x, T_, O_, RA_, DE_, W_ = xn, T2, O2, R2, D2, W2; kept.append(dict(trk=h["trk"], code=h["code"], jd=h["jd"], n=int(len(j)), mag=h["mag"], rms_arcsec=rms, obs_jd=JD[j].tolist(), res_mas=new.tolist())); last = (cov, chi_g, rms_all)
            else: rej.append(dict(trk=h["trk"], why="rms %.2f, Gaia chi2 %.1f" % (rms, chi_g)))
        rec = dict(bundles=s["bundles"], kept=kept, rejected=rej, gaia_chi2_alone=chi_g0, n_gaia_ccd=ng)
        if kept:
            a, e, inc, q = nb.elements(x[None], t0); nights = sorted({int(k["jd"] + 0.5 - 10/24) for k in kept})   # rough local-night index
            opp = sorted({round((k["jd"] - 2451545)/365.25 + 2000, 1) for k in kept})
            rec.update(state=x.tolist(), t0=t0, cov=last[0].tolist(), gaia_chi2_joint=last[1], ground_rms_arcsec=last[2], a=float(a[0]), e=float(e[0]), i=float(inc[0]), q=float(q[0]),
                       ground_nights=len(nights), span_years=float((max(max(k["obs_jd"]) for k in kept + [dict(obs_jd=[f["t_last"]])]) - min(min(k["obs_jd"]) for k in kept + [dict(obs_jd=[f["t_first"]])]))/365.25))
            print("  JOINT: %d tracklets on %d nights, span %.1f yr, a %.4f e %.4f i %.3f, ground rms %.2f\", Gaia chi2 %.1f (alone %.1f)" % (len(kept), len(nights), rec["span_years"], rec["a"], rec["e"], rec["i"], last[2], last[1], chi_g0), flush=True)
        out.append(rec); json.dump(out, open("jointfit.json" if sfile == "psearch.jsonl" else sfile.replace(".jsonl", "_joint.json"), "w"), indent=1)
if __name__ == "__main__": run(sys.argv[1], *(sys.argv[2:3]))
