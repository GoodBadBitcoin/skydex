"""Compare the no-counterpart objects (objects.json, st != known) with MPC isolated-tracklet observations near in time.
A tracklet counts as a candidate when >= 2 of its observations sit at the same offset from the predicted track."""
import csv, json, math, collections, warnings, bisect
import numpy as np, os, sys
SHIFT = float(os.environ.get("ITF_RA_SHIFT", "0"))
DSHIFT = float(os.environ.get("ITF_DEC_SHIFT", "0"))
import orbit_fit as O
warnings.simplefilter("ignore")
_orig = O.earth_helio; _cache = {}
def eh(jds):
    miss = sorted({j for j in jds if j not in _cache})
    if miss: _cache.update(_orig(miss))
    return {j: _cache[j] for j in jds}
O.earth_helio = eh
B = collections.OrderedDict()
for r in csv.DictReader(open("unmatched_bundles.csv")): B.setdefault(r["number_mp"], []).append(r)
itf = sorted(((float(r["jd_utc"]), float(r["ra"]), float(r["dec"]), r["trk"], r["mag"], r["code"]) for r in csv.DictReader(open("itf_2016_2020.csv")) if r["trk"]), key=lambda x: x[0])
T = [x[0] for x in itf]
print("itf obs", len(itf), flush=True)
objs = [o for o in json.load(open("objects.json")) if o["st"] != "known"]
out = open("itf_match.jsonl" if SHIFT == 0 and DSHIFT == 0 else f"itf_control_{SHIFT:+.1f}_{DSHIFT:+.1f}.jsonl", "w")
for o in objs:
    rows = sum((B[k] for k in o["bundles"]), [])
    f = O.fit(rows); x = np.array(f["state"]); t0 = f["t0_jd_tdb"]
    ep = [O.tcb_epoch_to_jd_tdb(float(r["epoch"])) for r in rows]; W = min(30.0, max(4.0, 3 * f["span_d"]))
    lo, hi = min(ep) - W, max(ep) + W
    grid = [round(lo + 0.25 * i, 6) for i in range(int((hi - lo) / 0.25) + 2)]
    E = eh(grid); ge = np.array([E[g][0] for g in grid])
    # predicted geocentric track on the grid (for prefilter) 
    cand = collections.defaultdict(list)
    for i in range(bisect.bisect_left(T, lo), bisect.bisect_right(T, hi - 0.3)):
        jd, ra, dec, trk, mag, code = itf[i]; ra = (ra + SHIFT) % 360; dec = dec + DSHIFT; t = jd + 69.184 / 86400
        u = (t - lo) / 0.25; k = int(u); w = u - k; e = ge[k] * (1 - w) + ge[k + 1] * w
        lt = 0.0
        for _ in range(2):
            r, _v = O.propagate(x[:3], x[3:], t - t0 - lt); d = r - e; lt = np.linalg.norm(d) / O.C
        dn = d / np.linalg.norm(d); pra = math.degrees(math.atan2(dn[1], dn[0])) % 360; pdec = math.degrees(math.asin(dn[2]))
        dx = ((ra - pra + 180) % 360 - 180) * math.cos(math.radians(dec)) * 3600; dy = (dec - pdec) * 3600
        if abs(dx) < 3600 and abs(dy) < 3600: cand[trk].append((round(jd, 4), round(dx, 1), round(dy, 1), mag, code))
    hits = []
    for trk, v in cand.items():
        if len(v) < 2: continue
        sx = max(a[1] for a in v) - min(a[1] for a in v); sy = max(a[2] for a in v) - min(a[2] for a in v)
        dt = max(a[0] for a in v) - min(a[0] for a in v)
        if dt > 0.005 and max(sx, sy) < 6: hits.append((round(math.hypot(v[0][1], v[0][2])), trk, len(v), round(dt, 3), v[0]))
    hits.sort()
    rec = {"bundles": o["bundles"], "n": f["n"], "arc": f["span_d"], "rms": f["rms_arcsec"], "window_d": W, "tracklets_in_1deg": len(cand), "hits": hits[:5]}
    out.write(json.dumps(rec) + "\n"); out.flush()
    print(o["bundles"], "n", f["n"], "arc", f["span_d"], "W", W, "tracklets", len(cand), "hits", hits[:3], flush=True)
print("finished")
