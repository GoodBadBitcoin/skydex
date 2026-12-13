"""Identify Gaia onboard detections with IMCCE SkyBoT (geocentric), corrected to Gaia's position.

SkyBoT returns geocentric RA/Dec and geocentric distance. Gaia sits about 0.01 au from Earth, so the
direction seen from Gaia differs by up to degrees for near objects. For each SkyBoT object we compute
the direction from Gaia:  r_gaia_view = Dg * u(RA,Dec) - r_gaia_geocentric,  and compare with the detection.
Usage: python skybot_ident.py <input.csv> <output.jsonl> [maxrows]
Input rows need: number_mp, transit_id, epoch, ra, dec, approx_g_mag, x/y/z_gaia_geocentric.
"""
import csv, json, math, os, sys, time, urllib.request, urllib.parse
RADIUS_DEG = float(__import__("os").environ.get("SKYBOT_RD", "2.0"))          # cone radius; parallax 0.011 au / 0.3 au = 2.1 deg, so objects nearer than ~0.3 au can be missed
TCB_MINUS_UTC_S = 89.4    # TCB-TDB ~20.2 s (2017-2020) + TDB-UTC 69.184 s (37 leap seconds from 2017-01-01)
def unit(ra, dec):
    ra, dec = math.radians(ra), math.radians(dec)
    return (math.cos(dec) * math.cos(ra), math.cos(dec) * math.sin(ra), math.sin(dec))
def sep_arcsec(a, b):
    d = sum(x * y for x, y in zip(a, b)); c = [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]
    return math.degrees(math.atan2(math.sqrt(sum(x * x for x in c)), d)) * 3600
def hms_to_deg(s):
    h, m, x = s.split(); return 15 * (float(h) + float(m) / 60 + float(x) / 3600)
def dms_to_deg(s):
    d, m, x = s.split(); sg = -1 if d.strip().startswith('-') else 1
    return sg * (abs(float(d)) + float(m) / 60 + float(x) / 3600)
def skybot(jd_utc, ra, dec, rd=RADIUS_DEG):
    p = {"-ep": f"{jd_utc:.7f}", "-ra": f"{ra:.6f}", "-dec": f"{dec:.6f}", "-rd": rd, "-mime": "text", "-output": "obs",
         "-loc": "500", "-filter": "0", "-objFilter": "101", "-refsys": "EQJ2000", "-from": "curl"}
    url = "https://ssp.imcce.fr/webservices/skybot/api/conesearch.php?" + urllib.parse.urlencode(p)
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "python-urllib"}), timeout=120) as r:
        txt = r.read().decode("utf-8", "replace")
    flag = None; objs = []
    for line in txt.splitlines():
        if line.startswith("# Flag:"): flag = line.split(":")[1].strip()
        if line.startswith("#") or not line.strip(): continue
        f = [x.strip() for x in line.split("|")]
        if len(f) < 12: continue
        try:
            objs.append({"num": f[0], "name": f[1], "ra": hms_to_deg(f[2]), "dec": dms_to_deg(f[3]), "cls": f[4],
                         "mv": f[5], "err": f[6], "dra": float(f[8]), "ddec": float(f[9]), "dg": float(f[10]), "dh": float(f[11])})
        except Exception: pass
    return flag, objs
def identify(row, shift_deg=0.0):
    ep = float(row["epoch"]); ra = float(row["ra"]); dec = float(row["dec"]) + shift_deg
    jd_utc = 2455197.5 + ep - TCB_MINUS_UTC_S / 86400.0
    g = [float(row[c]) for c in ("x_gaia_geocentric", "y_gaia_geocentric", "z_gaia_geocentric")]
    flag, objs = skybot(jd_utc, ra, dec)
    u0 = unit(ra, dec); best = []
    for o in objs:
        u = unit(o["ra"], o["dec"]); v = [o["dg"] * u[i] - g[i] for i in range(3)]
        n = math.sqrt(sum(x * x for x in v)); v = [x / n for x in v]
        best.append((sep_arcsec(u0, v), o))
    best.sort(key=lambda t: t[0])
    return flag, len(objs), [{"sep": round(s, 2), "num": o["num"], "name": o["name"], "cls": o["cls"], "mv": o["mv"], "err": o["err"],
                              "dra": o["dra"], "ddec": o["ddec"], "dg": o["dg"]} for s, o in best[:3]]
if __name__ == "__main__":
    inp, outp = sys.argv[1], sys.argv[2]; maxrows = int(sys.argv[3]) if len(sys.argv) > 3 else None
    shift = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
    rows = list(csv.DictReader(open(inp)))
    if maxrows: rows = rows[:maxrows]
    done = set()
    if os.path.exists(outp):
        for l in open(outp):
            try: done.add(json.loads(l)["transit_id"])
            except Exception: pass
    out = open(outp, "a"); t0 = time.time(); n = 0
    for r in rows:
        if r["transit_id"] in done: continue
        rec = {"bundle": r["number_mp"], "denom": r.get("denomination", ""), "transit_id": r["transit_id"], "epoch": r["epoch"],
               "ra": r["ra"], "dec": r["dec"], "g": r["approx_g_mag"]}
        for attempt in range(4):
            try:
                flag, nobj, best = identify(r, shift)
                if nobj == 0 and attempt < 2: time.sleep(5); continue   # an empty cone is suspicious: ask again before accepting it
                rec.update(status="ok", flag=flag, n_cone=nobj, best=best, rd=RADIUS_DEG); break
            except Exception as e:
                rec.update(status="error", error=repr(e)[:200]); time.sleep(8 * (attempt + 1))
        out.write(json.dumps(rec) + "\n"); out.flush(); n += 1
        if n % 50 == 0: print(n, "done,", round((time.time() - t0) / n, 2), "s each", flush=True)
        time.sleep(0.3)
    print("finished", n, flush=True)
