"""Grey-dimmed star in a wide binary. Rules: PREREG.md. usage: python twins.py"""
import glob, csv, json, os
import numpy as np
import memguard
rng = np.random.default_rng(1)
NUM = ["ra","dec","parallax","parallax_error","pmra","pmra_error","pmdec","pmdec_error","phot_g_mean_mag",
       "phot_g_mean_flux","phot_bp_mean_flux","phot_rp_mean_flux","phot_bp_mean_flux_over_error",
       "phot_rp_mean_flux_over_error","bp_rp","ruwe","ipd_frac_multi_peak","ipd_frac_odd_win","radial_velocity",
       "radial_velocity_error","ag","ebpminrp","teff","mh"]

def load():
    if os.path.exists("stars.npz"):
        z = np.load("stars.npz"); return {k: z[k] for k in z.files}
    ids, cols = [], {k: [] for k in NUM}
    for f in sorted(glob.glob("chunks/t_*.csv")):
        with open(f, newline="") as fh:
            r = csv.reader(fh); h = next(r); ix = [h.index(k) for k in NUM]; s = h.index("source_id")
            rows = list(r)
        ids.append(np.array([int(x[s].strip('"')) for x in rows], dtype=np.int64))
        for k, i in zip(NUM, ix):
            cols[k].append(np.array([float(x[i]) if x[i] not in ("", "null", "NaN") else np.nan for x in rows]))
    d = {k: np.concatenate(v) for k, v in cols.items()}; d["source_id"] = np.concatenate(ids)
    _, u = np.unique(d["source_id"], return_index=True)
    d = {k: v[u] for k, v in d.items()}
    np.savez("stars.npz", **d); return d

def xyz(ra, dec):
    a, b = np.radians(ra), np.radians(dec)
    return np.stack([np.cos(b)*np.cos(a), np.cos(b)*np.sin(a), np.sin(b)], 1)

def find_pairs(d, shift=0.0):
    """Pairs (i, j). shift: declination offset in degrees applied to the second copy (chance-pair control)."""
    P = xyz(d["ra"], d["dec"])
    Q = P if shift == 0 else xyz(d["ra"], np.clip(d["dec"] + shift, -90, 90))
    plx, n = d["parallax"], len(d["ra"]); M = 1 << 20
    outi, outj = [], []
    lo = 5.0
    while lo < plx.max():
        hi = 2*lo
        I = np.where((plx >= lo) & (plx < hi))[0]; J = np.where((plx >= lo*0.75) & (plx < hi*1.35))[0]
        h = np.radians(20*hi/3600)*1.001           # largest allowed separation in this parallax group
        ci = np.floor(P[I]/h).astype(np.int64) + M//2; cj = np.floor(Q[J]/h).astype(np.int64) + M//2
        kj = (cj[:, 0]*M + cj[:, 1])*M + cj[:, 2]; o = np.argsort(kj); kj, Js = kj[o], J[o]
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                for dz in (-1, 0, 1):
                    k = ((ci[:, 0]+dx)*M + ci[:, 1]+dy)*M + ci[:, 2]+dz
                    a, b = np.searchsorted(kj, k, "left"), np.searchsorted(kj, k, "right")
                    c = b - a; hit = np.where(c > 0)[0]
                    if not len(hit): continue
                    block = np.cumsum(c[hit]) // 1_000_000      # at most about 1M trial pairs in memory at once
                    for w in np.split(hit, np.flatnonzero(np.diff(block)) + 1):
                        ii = np.repeat(w, c[w]); off = np.arange(len(ii)) - np.repeat(np.cumsum(c[w]) - c[w], c[w])
                        jj = Js[a[ii] + off]; ii = I[ii]
                        th = 2*np.arcsin(np.clip(np.linalg.norm(P[ii]-Q[jj], axis=1)/2, 0, 1))*206264.806
                        px = np.maximum(plx[ii], plx[jj])
                        ok = (ii != jj) & (th >= 5) & (th*1000/px <= 20000)
                        ii, jj, th = ii[ok], jj[ok], th[ok]
                        ok = np.abs(plx[ii]-plx[jj]) <= 3*np.hypot(d["parallax_error"][ii], d["parallax_error"][jj])
                        ii, jj, th = ii[ok], jj[ok], th[ok]
                        da, dd = d["pmra"][ii]-d["pmra"][jj], d["pmdec"][ii]-d["pmdec"][jj]; dm = np.hypot(da, dd)
                        sg = np.sqrt((d["pmra_error"][ii]**2+d["pmra_error"][jj]**2)*da**2 +
                                     (d["pmdec_error"][ii]**2+d["pmdec_error"][jj]**2)*dd**2)/np.maximum(dm, 1e-9)
                        ok = dm <= 0.44*np.maximum(plx[ii], plx[jj])**1.5/np.sqrt(th) + 2*sg
                        outi.append(ii[ok]); outj.append(jj[ok])
        lo = hi
    i, j = np.concatenate(outi), np.concatenate(outj)
    if shift == 0:
        a, b = np.minimum(i, j), np.maximum(i, j); u = np.unique(a*n + b); i, j = u//n, u % n
    else:
        u = np.unique(i*n + j); i, j = u//n, u % n
    cnt = np.bincount(i, minlength=n) + np.bincount(j, minlength=n)
    ok = (cnt[i] <= 2) & (cnt[j] <= 2)
    return i[ok], j[ok], len(i)

def make_ridge(d, MG):
    c = d["bp_rp"]; base = (d["parallax"] > 10) & (d["ruwe"] < 1.2) & (c > 0.2) & (c < 4.2)
    g = np.arange(0.3, 4.01, 0.05)
    y = np.interp(g, [0.3, 0.8, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0], [2.7, 4.8, 5.9, 7.6, 8.8, 10.2, 12.0, 14.6])  # rough start
    for it, clip in enumerate([1.5, 1.0, 0.7, 0.6, 0.6]):
        r = MG - np.interp(c, g, y); new = y.copy()
        for k, gc in enumerate(g):
            m = base & (np.abs(c-gc) < 0.035) & (np.abs(r) < clip)
            if m.sum() > 30: new[k] = y[k] + np.median(r[m])
        y = np.convolve(np.pad(new, 1, mode="reflect", reflect_type="odd"), [.25, .5, .25], "valid")
    return g, y

def excess(d):
    """Robust z-score of (BP+RP)/G flux against stars of the same colour and magnitude."""
    c, G = d["bp_rp"], d["phot_g_mean_mag"]
    lr = np.log10((d["phot_bp_mean_flux"]+d["phot_rp_mean_flux"])/d["phot_g_mean_flux"])
    z = np.full(len(c), np.nan)
    ic = np.clip(((c+0.5)/0.1).astype(int), 0, 59); ig = np.clip(G.astype(int), 5, 17)
    key = ic*100+ig; o = np.argsort(key); ks = key[o]; b = np.flatnonzero(np.r_[True, ks[1:] != ks[:-1], True])
    for a, e in zip(b[:-1], b[1:]):
        m = o[a:e]
        if e-a < 20: continue
        p = np.polyfit(c[m], lr[m], 1) if e-a > 200 else [0, np.median(lr[m])]
        r = lr[m]-np.polyval(p, c[m]); r = r-np.median(r); z[m] = r/max(1.4826*np.median(np.abs(r)), 0.002)
    return z

def select(d, i, j, MG, off, ridge, z):
    """Boolean for 'i is the dimmed star, j its companion', and D, sigma."""
    g, y = ridge; c = d["bp_rp"]; slope = np.interp(c, g, np.gradient(y, g))
    sc = 1.0857*np.hypot(1/d["phot_bp_mean_flux_over_error"], 1/d["phot_rp_mean_flux_over_error"])
    s1 = np.hypot(slope*sc, 2.17*d["parallax_error"]/d["parallax"])
    D = off[i]-off[j]; sig = np.sqrt(s1[i]**2 + s1[j]**2 + 0.15**2)
    wd = MG > 3.25*c + 9.63
    base = (~wd[i]) & (~wd[j]) & (c[i] > 0.6) & (c[i] < 3.0) & (c[j] > 0.4) & (c[j] < 3.5) & (np.abs(off[j]) < 1.5)
    clean = np.abs(z[i]) < 4
    return base, clean, base & clean & (off[i] >= 0.75) & (D >= 0.75) & (D > 5*sig), D, sig

def both(i, j): return np.r_[i, j], np.r_[j, i]

if __name__ == "__main__":
    memguard.start(limit_gb=3.0, min_free_gb=1.0)
    d = load(); n = len(d["ra"]); print("stars", n)
    MG = d["phot_g_mean_mag"] + 5*np.log10(d["parallax"]/100)
    ridge = make_ridge(d, MG); off = MG - np.interp(d["bp_rp"], *ridge); z = excess(d)
    print("ridge", [(round(float(a), 2), round(float(b), 2)) for a, b in list(zip(*ridge))[::6]])
    i, j, raw = find_pairs(d); print("pairs", raw, "after cluster cut", len(i))
    I, J = both(i, j); base, clean, cand, D, sig = select(d, I, J, MG, off, ridge, z)
    print("testable star+companion", base.sum(), "clean photometry", (base & clean).sum(), "CANDIDATES", cand.sum())
    q = base & clean
    print("D percentiles 0.1 1 5 50 95 99 99.9:", np.round(np.percentile(D[q], [.1, 1, 5, 50, 95, 99, 99.9]), 2))
    print("too faint D>=0.75:", (q & (D >= .75)).sum(), " of which d(star)>=0.75:", (q & (D >= .75) & (off[I] >= .75)).sum())
    print("failed only on flux excess:", (select(d, I, J, MG, off, ridge, z*0)[2] & ~cand).sum())
    # control 2: chance pairs
    for s in (1.0, -1.0):
        a, b, r = find_pairs(d, s); A, B = both(a, b); bb, cc, kk, _, _ = select(d, A, B, MG, off, ridge, z)
        print(f"shift {s:+}: pairs {len(a)} (ordered), testable {bb.sum()}, candidates {kk.sum()}")
    # control 1: injection (star's G, BP, RP all dimmed; photon error scaled; must stay G<18)
    t = np.where(q)[0]; t = rng.choice(t, min(20000, len(t)), replace=False)
    for f in (.5, .6, .7, .8, .9, .95, .99):
        dm = -2.5*np.log10(1-f); ii, jj = I[t], J[t]
        G2 = d["phot_g_mean_mag"][ii]+dm; M2 = MG[ii]+dm; o2 = off[ii]+dm; c = d["bp_rp"][ii]
        sl = np.interp(c, ridge[0], np.gradient(ridge[1], ridge[0]))
        sc = 1.0857*np.hypot(1/d["phot_bp_mean_flux_over_error"][ii], 1/d["phot_rp_mean_flux_over_error"][ii])/(1-f)
        s2 = np.sqrt((sl*sc)**2 + (2.17*d["parallax_error"][ii]/d["parallax"][ii])**2 + sig[t]**2)
        see = G2 < 18; ok = see & (M2 <= 3.25*c+9.63) & (o2 >= .75) & (o2-off[jj] >= .75) & (o2-off[jj] > 5*s2)
        print(f"blocked {f:.0%}: recovered {ok.mean():.1%} of all, {ok.sum()/max(see.sum(),1):.1%} of those still G<18")
    w = np.where(cand)[0]; w = w[np.argsort(-D[w])]; out = []
    for k in w:
        a, b = I[k], J[k]
        sep = np.degrees(2*np.arcsin(np.linalg.norm(xyz(d["ra"][a:a+1], d["dec"][a:a+1])-xyz(d["ra"][b:b+1], d["dec"][b:b+1]))/2))*3600
        r = {"D": D[k], "sig": sig[k], "sep": sep}
        for nm, x in (("s", a), ("c", b)):
            r[nm] = {"id": str(d["source_id"][x]), "MG": MG[x], "off": off[x], "z": z[x], **{q_: d[q_][x] for q_ in NUM if "flux" not in q_}}
        out.append(r)
    json.dump(out, open("candidates.json", "w"), indent=1, default=float)
    print("\n  D   sig  sep   | star id, G, col, MG, off, plx, ruwe, ipd, z | comp G col off ruwe plx")
    for r in out[:80]:
        s, c = r["s"], r["c"]
        print(f"{r['D']:5.2f} {r['sig']:.2f} {r['sep']:6.1f} | {s['id']:>19} {s['phot_g_mean_mag']:5.2f} {s['bp_rp']:.2f} {s['MG']:5.2f} {s['off']:5.2f} {s['parallax']:6.2f} {s['ruwe']:5.2f} {s['ipd_frac_multi_peak']:3.0f} {s['z']:5.1f} | {c['phot_g_mean_mag']:5.2f} {c['bp_rp']:.2f} {c['off']:5.2f} {c['ruwe']:5.2f} {c['parallax']:6.2f}")
    print("peak memory GB", round(memguard.process()[1], 2))
