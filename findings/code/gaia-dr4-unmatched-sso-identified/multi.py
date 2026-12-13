"""For every unmatched bundle with >= MIN detections: fit an orbit, and ask JPL (from Gaia's position, numerically
integrated second pass) which known objects lie within 0.3 deg at the first and last detection. Resumable -> multi.jsonl"""
import csv, json, os, sys, time, collections
from ident import ident
from orbit_fit import fit
MIN = int(sys.argv[1]) if len(sys.argv) > 1 else 4
rows = list(csv.DictReader(open("unmatched_bundles.csv")))
B = collections.OrderedDict()
for r in rows: B.setdefault(r["number_mp"], []).append(r)
todo = sorted([k for k, v in B.items() if len(v) >= MIN], key=lambda k: -len(B[k]))
done = set()
if os.path.exists("multi.jsonl"):
    for l in open("multi.jsonl"):
        try: done.add(json.loads(l)["bundle"])
        except Exception: pass
out = open("multi.jsonl", "a")
for k in todo:
    if k in done: continue
    v = B[k]; rec = {"bundle": k, "nobs": len(v)}
    try: rec["orbit"] = fit(v, k)
    except Exception as e: rec["orbit_error"] = repr(e)[:200]
    rec["jpl"] = []
    for d in (v[0], v[-1]):
        pos = [float(d[c]) for c in ("x_gaia_geocentric", "y_gaia_geocentric", "z_gaia_geocentric")]
        vel = [float(d[c]) for c in ("vx_gaia_geocentric", "vy_gaia_geocentric", "vz_gaia_geocentric")]
        e = {"epoch": d["epoch"], "ra": d["ra"], "dec": d["dec"], "g": d["approx_g_mag"]}
        for attempt in range(3):
            try:
                j = ident(float(d["epoch"]), float(d["ra"]), float(d["dec"]), pos, vel, hw=0.3)
                e.update(status="ok", matches=j.get("data_second_pass", [])); break
            except Exception as ex:
                e.update(status="error", error=repr(ex)[:200]); time.sleep(15)
        rec["jpl"].append(e)
    out.write(json.dumps(rec) + "\n"); out.flush()
    print(k, len(v), rec.get("orbit", {}).get("rms_arcsec"), rec.get("orbit", {}).get("a_au"), flush=True)
print("finished")
