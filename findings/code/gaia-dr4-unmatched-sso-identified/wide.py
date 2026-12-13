"""Second look at bundles from multi.jsonl that had a failed lookup or no co-moving known object:
JPL lookup with a 1.0 deg half-width at first and last detection. Resumable -> wide.jsonl"""
import csv, json, os, time, collections
import ident as I
def f(x):
    try: return float(x)
    except Exception: return None
todo = []
for l in open("multi.jsonl", encoding="utf-8"):
    d = json.loads(l); j = d["jpl"]
    if any(x["status"] != "ok" for x in j): todo.append(d["bundle"]); continue
    s = [{m[0]: m for m in x.get("matches", [])} for x in j]; ok = False
    for k in s[0]:
        if k in s[1]:
            a, b = s[0][k], s[1][k]
            try: dr = abs(f(a[3]) - f(b[3])) + abs(f(a[4]) - f(b[4]))
            except Exception: continue
            if dr < max(2.0, 8 * d["orbit"]["span_d"]) and f(a[5]) < 400: ok = True
    if not ok: todo.append(d["bundle"])
rows = list(csv.DictReader(open("unmatched_bundles.csv")))
B = collections.OrderedDict()
for r in rows: B.setdefault(r["number_mp"], []).append(r)
done = set()
if os.path.exists("wide.jsonl"):
    for l in open("wide.jsonl"): done.add(json.loads(l)["bundle"])
out = open("wide.jsonl", "a")
print(len(todo), "bundles", flush=True)
for k in todo:
    if k in done: continue
    v = B[k]; rec = {"bundle": k, "nobs": len(v), "jpl": []}
    for d in (v[0], v[-1]):
        pos = [float(d[c]) for c in ("x_gaia_geocentric", "y_gaia_geocentric", "z_gaia_geocentric")]
        vel = [float(d[c]) for c in ("vx_gaia_geocentric", "vy_gaia_geocentric", "vz_gaia_geocentric")]
        e = {"epoch": d["epoch"], "ra": d["ra"], "dec": d["dec"], "g": d["approx_g_mag"]}
        for attempt in range(3):
            try:
                t = time.time(); j = I.ident(float(d["epoch"]), float(d["ra"]), float(d["dec"]), pos, vel, hw=1.0)
                e.update(status="ok", matches=j.get("data_second_pass", []), secs=round(time.time() - t)); break
            except Exception as ex:
                e.update(status="error", error=repr(ex)[:200]); time.sleep(20)
        rec["jpl"].append(e)
    out.write(json.dumps(rec) + "\n"); out.flush()
    print(k, len(v), [(x["status"], len(x.get("matches", [])), x.get("secs")) for x in rec["jpl"]], flush=True)
print("finished")
