"""Build catalog.csv (one row per distinct object) and summary.json from the intermediate result files."""
import csv, json, math, re, io, contextlib, warnings, collections
import numpy as np
import orbit_fit as O
warnings.simplefilter("ignore")
_orig = O.earth_helio; _cache = {}
def eh(jds):
    miss = sorted({j for j in jds if j not in _cache})
    if miss: _cache.update(_orig(miss))
    return {j: _cache[j] for j in jds}
O.earth_helio = eh
with contextlib.redirect_stdout(io.StringIO()):
    import assemble as A
def utc(epoch):
    jd = 2455197.5 + float(epoch) - 89.4 / 86400; z = int(jd + 0.5); f = jd + 0.5 - z
    al = int((z - 1867216.25) / 36524.25); a = z + 1 + al - al // 4; b = a + 1524; c = int((b - 122.1) / 365.25); d = int(365.25 * c); e = int((b - d) / 30.6001)
    day = b - d - int(30.6001 * e) + f; mo = e - 1 if e < 14 else e - 13; yr = c - 4716 if mo > 2 else c - 4715
    return yr, f"{yr:04d}-{mo:02d}-{day:08.5f}"
J = {tuple(sorted(r["bundles"])): r for r in json.load(open("joint_itf.json"))}
rows = []
for o in A.objs:
    ks = o["bundles"]; det = sorted(sum((A.B[k] for k in ks), []), key=lambda r: float(r["epoch"]))
    f = O.fit(det); yr, d0 = utc(det[0]["epoch"]); _, d1 = utc(det[-1]["epoch"])
    idk = [k for k in ks if k in A.ident]; name = A.ident[idk[0]][0] if idk else ""
    name = re.sub(r"[()]", "", name).strip(); off = A.ident[idk[0]][1] if idk else ""; drift = A.ident[idk[0]][2] if idk else ""
    m = re.search(r"\b(19|20)\d\d\b", name); dyr = int(m.group(0)) if m else None
    j = J.get(tuple(sorted(ks)))
    if name: status = "known" if float(off) <= 10 and not (drift is None and float(off) > 3) else "known-candidate"
    elif j: status = "unidentified+ITF-link"
    else: status = "unidentified"
    rows.append({"gaia_bundles": " ".join(ks), "n_gaia_bundles": len(ks), "n_detections": len(det), "arc_days": f["span_d"],
        "first_utc": d0, "last_utc": d1, "ra_first_deg": det[0]["ra"], "dec_first_deg": det[0]["dec"],
        "g_mag_median": round(float(np.median([float(r["approx_g_mag"]) for r in det])), 2), "status": status, "identification": name,
        "id_source": ("" if not name else ("JPL sb_ident, first and last detection" if drift is not None else "IMCCE SkyBoT, first detection")), "offset_arcsec": off, "relative_drift_arcsec_per_day": "" if drift is None else drift,
        "designated_after_gaia_observation": "" if not name or dyr is None else ("yes" if dyr > yr else "no"),
        "fit_rms_arcsec": f["rms_arcsec"], "a_au": f["a_au"], "e": f["e"], "i_deg": f["inc_deg"], "gaia_dist_au": f["gaia_dist_au"],
        "orbit_quality": "ok" if f["span_d"] >= 1.5 else "short-arc, indicative only",
        "itf_tracklets": " ".join(j["tracklets"]) if j else "", "joint_arc_days": j["arc_d"] if j else ""})
rows.sort(key=lambda r: (r["status"], -r["n_detections"]))
with open("catalog.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
c = collections.Counter(r["status"] for r in rows)
S = {"bundles_total": len(A.B), "detections_total": sum(len(v) for v in A.B.values()), "bundles_ge4": sum(1 for v in A.B.values() if len(v) >= 4),
     "bundles_in_catalog": sum(r["n_gaia_bundles"] for r in rows), "objects": len(rows), "by_status": dict(c),
     "known_after": sum(1 for r in rows if r["designated_after_gaia_observation"] == "yes"), "known_before": sum(1 for r in rows if r["designated_after_gaia_observation"] == "no"),
     "known_other": sum(1 for r in rows if r["identification"] and r["designated_after_gaia_observation"] == ""),
     "links": len(A.links), "max_fit_rms": max(r["fit_rms_arcsec"] for r in rows)}
json.dump(S, open("summary.json", "w"), indent=1); print(json.dumps(S, indent=1))
for r in rows: print(r["status"][:14], r["n_detections"], r["arc_days"], r["identification"], r["offset_arcsec"], r["designated_after_gaia_observation"], r["a_au"], r["e"], r["i_deg"])
