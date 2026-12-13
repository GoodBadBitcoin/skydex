"""Try to link every unmatched bundle to each bundle with >=4 detections: joint orbit fit of the pair.
Candidates: first epochs within 25 d and sky separation < 0.6 deg/day * dt + 1 deg. Output link.jsonl"""
import csv, json, math, collections, warnings
import numpy as np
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
eh([O.tcb_epoch_to_jd_tdb(float(r["epoch"])) for v in B.values() for r in v])
print("earth vectors cached", len(_cache), flush=True)
def head(v): return float(v[0]["epoch"]), math.radians(float(v[0]["ra"])), math.radians(float(v[0]["dec"]))
def sep(a, b):
    return math.degrees(math.acos(max(-1, min(1, math.sin(a[2]) * math.sin(b[2]) + math.cos(a[2]) * math.cos(b[2]) * math.cos(a[1] - b[1])))))
H = {k: head(v) for k, v in B.items()}
big = [k for k, v in B.items() if len(v) >= 4]
out = open("link.jsonl", "w"); seen = set(); n = 0
for k in big:
    for m in B:
        if m == k or (m, k) in seen: continue
        dt = abs(H[k][0] - H[m][0])
        if dt > 25 or sep(H[k], H[m]) > 0.6 * dt + 1.0: continue
        seen.add((k, m)); n += 1
        try: o = O.fit(B[k] + B[m], k + "+" + m)
        except Exception as e: continue
        rec = {"a": k, "b": m, "na": len(B[k]), "nb": len(B[m]), **{x: o[x] for x in ("span_d", "rms_arcsec", "max_abs_res", "a_au", "e", "inc_deg", "gaia_dist_au")}}
        out.write(json.dumps(rec) + "\n"); out.flush()
        if o["rms_arcsec"] < 0.15: print("LINK", rec, flush=True)
print("pairs tried", n, "finished")
