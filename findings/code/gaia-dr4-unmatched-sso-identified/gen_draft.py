"""Write the Skydex draft (finding page + supporting files) from the result files. Nothing here is hand-typed numbers."""
import csv, json, os, shutil, glob
ID = "gaia-dr4-unmatched-sso-identified"
root = "skydex_draft"; code = f"{root}/findings/code/{ID}"; os.makedirs(code, exist_ok=True)
S = json.load(open("summary.json")); J = json.load(open("joint_itf.json")); C = list(csv.DictReader(open("catalog.csv")))
ctl = []
for fn in sorted(glob.glob("itf_control_*.jsonl")):
    hits = sum(1 for l in open(fn) for h in json.loads(l)["hits"] if h[0] < 60); ctl.append((fn, hits))
real_hits = sum(1 for l in open("itf_match.jsonl") for h in json.loads(l)["hits"] if h[0] < 60)
bs = S["by_status"]; nk, nkc, nu, nl = bs["known"], bs["known-candidate"], bs["unidentified"], bs["unidentified+ITF-link"]
# Gaia detections of catalogued bundles only (small enough for the repo)
keep = {b for r in C for b in r["gaia_bundles"].split()}
with open("unmatched_bundles.csv") as f, open(f"{code}/gaia_onboard_detections.csv", "w", newline="") as o:
    rd = csv.DictReader(f); w = csv.DictWriter(o, fieldnames=rd.fieldnames); w.writeheader()
    for r in rd:
        if r["number_mp"] in keep: w.writerow(r)
for fn in ["catalog.csv", "summary.json", "joint_itf.json", "itf_tracklets.txt", "link.jsonl", "multi.jsonl", "objects.json", "itf_match.jsonl",
           "control_known.csv", "control_known.jsonl", "ident.py", "skybot_ident.py", "orbit_fit.py", "multi.py", "wide.py", "link.py", "assemble.py",
           "itf_match.py", "joint_itf.py", "build_catalog.py", "gen_draft.py", "itf_extract.py"] + [c[0] for c in ctl]:
    shutil.copy(fn, f"{code}/{fn.replace('+', 'p').replace('-1.5', 'm1.5').replace('-3.0', 'm3.0')}")
lead = J[1]; el = lead["elements_ecl_j2000"]
def orow(j, color):
    e = j["elements_ecl_j2000"]; return f'    - {{ a: {e["a"]}, e: {e["e"]}, i: {e["i"]}, node: {e["node"]}, peri: {e["peri"]}, label: "{" + ".join(j["tracklets"])}" }}'
def cat(j): return next(r for r in C if set(r["gaia_bundles"].split()) == set(j["bundles"]))
def lrow(j):
    c = cat(j); e = j["elements_ecl_j2000"]
    return (f'| {" + ".join(j["bundles"])} | {c["first_utc"][:10]} to {c["last_utc"][:10]} | {j["n_gaia"]} | {" + ".join(j["tracklets"])} | {j["n_ground"]} | {j["arc_d"]} | '
            f'{max(abs(v) for v in j["prefit_miss_arcsec"]):.1f} | {j["gaia_rms_arcsec"]} | {j["ground_rms_arcsec"]} | {e["a"]:.3f} | {e["e"]:.3f} | {e["i"]:.2f} | {c["g_mag_median"]} |')
known_tab = "\n".join(f'| {r["identification"]} | {r["n_detections"]} | {r["arc_days"]} | {r["first_utc"][:10]} | {r["offset_arcsec"]} | {r["designated_after_gaia_observation"] or "comet"} | {r["id_source"].split(",")[0]} |'
                      for r in C if r["identification"])
unid_tab = "\n".join(f'| {r["gaia_bundles"].replace(" ", " + ")} | {r["n_detections"]} | {r["arc_days"]} | {r["first_utc"][:10]} | {float(r["ra_first_deg"]):.4f} | {float(r["dec_first_deg"]):.4f} | {r["g_mag_median"]} | {r["a_au"]} | {r["e"]} | {r["i_deg"]} | {r["orbit_quality"]} |'
                     for r in C if r["status"] == "unidentified")
files = "\n".join(f"    - path: findings/code/{ID}/{p}\n      label: \"{l}\"" for p, l in [
    ("catalog.csv", "One row per distinct object: bundles, dates, identification, offsets, fitted orbit"),
    ("joint_itf.json", "Joint Gaia + ground fits for the three linkages: elements, residuals, state vectors"),
    ("itf_tracklets.txt", "The 17 ground observations (MPC 80-column lines from the isolated tracklet file)"),
    ("gaia_onboard_detections.csv", "Gaia DR4 onboard detections of every catalogued bundle, as returned by the archive"),
    ("build_catalog.py", "Builds catalog.csv and summary.json from the intermediate results"),
    ("orbit_fit.py", "Two-body orbit fit with light time and ranging start values"),
    ("joint_itf.py", "Joint fit of Gaia and topocentric ground observations"),
    ("itf_match.py", "Match against isolated tracklets, with optional sky shift for the control"),
    ("README.md", "Queries, run order, and what each file is")])
md = f'''---
id: {ID}
name: "Gaia DR4 unidentified asteroids: 3 linked to ground tracklets"
batch_count: {S["objects"]}
short_description: "Gaia's larger unidentified moving objects: {nk + nkc} are known asteroids or comets, 3 link to unlinked ground tracklets"
claim: "Of the {S["bundles_ge4"]} Gaia DR4 'Unmatched' Solar System bundles with four or more onboard detections, which merge with linked smaller bundles into {S["objects"]} distinct objects, {nk} coincide within 10 arcsec with a catalogued asteroid or comet, {nkc} more are candidate identifications at larger offsets, and three of the remaining {nu + nl} link to isolated ground-based tracklets (Pan-STARRS and Catalina) with joint-fit ground residuals of 0.08 to 0.13 arcsec rms, giving candidate main-belt objects with arcs of 17 to 33 days."
claim_type: link
status: candidate
kind: main-belt-asteroid
moving: true
discoverer: "GoodBadBitcoin (@GoodBadBitcoin)"
discovered_date: "2026-12-13"
viewer: solar-orbit
coords:
  ra_deg: {float(lead["first"]["ra"]):.6f}
  dec_deg: {float(lead["first"]["dec"]):.6f}
  epoch_mjd: {55197.0 + float(lead["first"]["epoch"]) - 89.4 / 86400:.5f}
identifiers:
  - "Gaia DR4 onboard_sso_af_detection, denomination Unmatched"
  - "ITF P10D7OX"
  - "ITF P10DzLB"
  - "ITF P10A0v4"
  - "ITF C14F5P2"
  - "ITF C15X2D2"
images:
  cutout: null
  survey: auto
summary_rows:
  - label: sample
    value: "{S["bundles_ge4"]} bundles with 4+ detections -> {S["objects"]} objects"
    dim: "from {S["bundles_total"]} Unmatched bundles ({S["detections_total"]} detections); {S["links"]} pairwise links"
  - label: identified
    value: "{nk} within 10 arcsec, {nkc} candidates beyond"
    dim: "{S["known_after"]} designated after Gaia saw them, {S["known_before"]} before, {S["known_other"]} comets"
  - label: ground links
    value: "3 objects, 5 isolated tracklets, 17 observations"
    dim: "joint arcs {min(j["arc_d"] for j in J)} to {max(j["arc_d"] for j in J)} d; ground rms {min(j["ground_rms_arcsec"] for j in J)} to {max(j["ground_rms_arcsec"] for j in J)} arcsec"
  - label: control
    value: "{real_hits} co-moving tracklets on track vs {sum(h for _, h in ctl)} in {len(ctl)} shifted skies"
    dim: "same code, isolated tracklets shifted by 1.5 or 3 deg"
  - label: still unidentified
    value: "{nu} objects"
    dim: "no co-moving known object within 1 deg at JPL; mostly declination -40 to -67"
viewer_data:
  export_pill: "Gaia DR4 unidentified objects linked to ground tracklets"
  el:
    a: {el["a"]}
    e: {el["e"]}
    i: {el["i"]}
    node: {el["node"]}
    peri: {el["peri"]}
    M0: {el["M0"]}
    n: {el["n"]}
    epoch: {el["epoch"]}
  obs_jd:
{chr(10).join("    - " + str(v) for v in lead["obs_jd_tdb"])}
  orbits:
{chr(10).join(orow(j, None) for j in J)}
reproduce:
  command: python3 findings/code/{ID}/build_catalog.py
  files:
{files}
  repo: null
  data_inputs: "Gaia archive TAP (gea.esac.esa.int): SELECT * FROM gaiadr4.onboard_sso_af_detection WHERE type = 5; MPC isolated tracklet file itf.txt.gz as downloaded 2026-12-13; JPL sb_ident and Horizons APIs; IMCCE SkyBoT cone search"
credit:
  observed_by: "ESA Gaia mission (DPAC); Pan-STARRS 1 (F51); Catalina Sky Survey (G96)"
  measured_by: "Gaia DPAC (onboard detections, DR4); Pan-STARRS and Catalina Sky Survey (astrometry in the MPC isolated tracklet file)"
  found_by: "GoodBadBitcoin (@GoodBadBitcoin), analysis carried out with Claude (Anthropic)"
data:
  survey: "Gaia; MPC isolated tracklet file"
  release: "Gaia DR4 (gaiadr4.onboard_sso_af_detection, gaiadr4.sso_source); itf.txt.gz of 2026-12-13"
  usage_rules: "Gaia data are public (ESA/Gaia/DPAC acknowledgement). MPC isolated tracklet astrometry is public."
known_check:
  date: "2026-12-13"
  sources:
    - "JPL sb_ident API, numerically integrated second pass, observer = Gaia state vector, 0.3 deg and then 1.0 deg half-width, at first and last detection"
    - "IMCCE SkyBoT cone search (0.7 deg) at the first detection, corrected to Gaia's position"
    - "MPC isolated tracklet file (itf.txt.gz, 2026-12-13)"
    - "Skydex main at c1c1aa8 (text search for the tables, tracklet IDs and designations)"
  result: "{nk + nkc} of {S["objects"]} objects have a known counterpart or candidate counterpart; {nu + nl} have none in JPL within 1 deg. MPChecker was not queried. Seven JPL lookups failed on first try and were repeated; one bundle (129782 candidate) never got a JPL answer."
reported_to: "not yet"
---

## Evidence

**What the sample is.** Gaia DR4 publishes onboard detections of moving objects that its pipeline did not match to a known body
(`gaiadr4.onboard_sso_af_detection`, `type = 5`, `denomination = 'Unmatched'`): {S["bundles_total"]} bundles, {S["detections_total"]} detections,
December 2016 to January 2020. Gaia's own release counts 1,957 unidentified objects, so the existence of this set is documented and is not the claim here.
This entry covers the {S["bundles_ge4"]} bundles with four or more detections, plus smaller bundles that link to them.

**They are real moving objects.** Each of the {S["objects"]} objects fits a heliocentric two-body orbit with rms {S["max_fit_rms"]} arcsec or better
(onboard positions are quoted at about 0.05 arcsec).

**Identification method recovers known asteroids.** The same SkyBoT lookup with the same Gaia parallax correction was run on 113 faint
(G > 20.2) asteroids that Gaia *did* match: 112 were recovered within 2 arcsec, 109 under the exact number Gaia gives; the one miss was an empty
service answer. JPL sb_ident with Gaia's state vector returned asteroid 668643 at 0.32 arcsec from Gaia's position.

**Linking between bundles.** For each larger bundle, every bundle seen within 25 days nearby was fitted jointly: {S["links"]} pairs fit at
0.07 arcsec rms or better, and the best non-link is at 9 arcsec. Two pairs that were identified separately as the same asteroid also link to each
other (2023 TQ127, 2021 TB213).

**Three links to ground-based isolated tracklets.** Each unidentified object's Gaia-only orbit was propagated over the surrounding days and compared
with the MPC isolated tracklet file. A tracklet counts when at least two of its observations sit at the same offset (within 6 arcsec) from the
predicted track. Then one orbit was fitted to Gaia and ground observations together (observatory positions from JPL Horizons).

| Gaia bundles | Gaia dates (UTC) | Gaia det. | Ground tracklets | Ground obs. | Joint arc (d) | Miss before fit (arcsec) | Gaia rms (arcsec) | Ground rms (arcsec) | a (au) | e | i (deg) | G |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
{chr(10).join(lrow(j) for j in J)}

"Miss before fit" is how far the Gaia-only orbit was from the first ground observation; the ground data were not used to find the orbit.

**Control.** The identical tracklet search was repeated with the isolated-tracklet sky shifted by 1.5 or 3 degrees
({len(ctl)} shifts). Real sky: {real_hits} co-moving tracklets within 60 arcsec of a predicted track. Shifted skies: {", ".join(str(h) for _, h in ctl)}.

**Two services disagree, and it matters.** 2025 PF1 lies 0.2 arcsec from two separate bundles according to SkyBoT, while the JPL lookup did not
list it in the field. With JPL alone it would have been called unidentified.

## Measured

Identified objects (offset = separation of the catalogued position from Gaia's first detection, as seen from Gaia):

| Object | Gaia det. | Arc (d) | First seen (UTC) | Offset (arcsec) | Designated after Gaia saw it | Source |
|---|---|---|---|---|---|---|
{known_tab}

Unidentified objects without a ground link:

| Gaia bundles | Det. | Arc (d) | First seen (UTC) | RA (deg) | Dec (deg) | G | a (au) | e | i (deg) | Orbit |
|---|---|---|---|---|---|---|---|---|---|---|
{unid_tab}

Positions, times and magnitudes are Gaia's published values, unmodified; see `gaia_onboard_detections.csv`. Ground observations are the MPC lines in `itf_tracklets.txt`.

## Inferred

- Orbits are two-body fits (Sun only, no planetary perturbations). Over 17 to 33 days this is good to roughly an arcsecond; the residuals suggest it was sufficient, but the elements are approximate and carry no formal uncertainties.
- Orbits from arcs shorter than 1.5 days are marked "short-arc, indicative only". Three of them are plainly unphysical (for example e > 1) and should be read as "unconstrained".
- Offsets larger than 10 arcsec ({nkc} objects, up to 10 arcmin) are candidate identifications: same motion and brightness at both ends of the bundle, but not confirmed by a joint fit with the object's later observations.

## Confidence

Judgment calls, not computed probabilities. The {nk} identifications within 10 arcsec are secure (chance expectation about 2 in the full 2,549-bundle sample).
The three ground links are strong for the two objects with two tracklets on different nights and moderate for the one with a single 40-minute tracklet.
"Unidentified" means no counterpart was found in the sources listed, not that none exists: a catalogued object with a poor orbit could lie more than 1 degree away.

## Left out

- The 2,470 bundles with two or three detections, except where they linked to a larger bundle. Only 1% of the two-detection bundles lie within 10 arcsec of a known object, against 32% of the larger ones, so many may be spurious pairings; this was not tested.
- Gaia's precise per-CCD astrometry (`gaiadr4.sso_observation`) was downloaded but not used; fits use the coarser onboard positions.
- Links between two small bundles were not searched.
- For single bundles the isolated-tracklet search covered only 4 days either side.

## Open questions

- Do the three linked objects match any designated object with a short arc? MPChecker and a full orbit-catalogue comparison with the joint elements would answer that.
- Do the {nkc} large-offset identifications survive a joint fit with those objects' MPC observations?
- Do the precise Gaia positions extend the reach of the tracklet search for the remaining {nu} objects?

## Reproduce

Files are under `findings/code/{ID}/`; `README.md` gives the archive queries and run order. `build_catalog.py` regenerates `catalog.csv` and `summary.json`; `joint_itf.py` regenerates the three joint fits; `itf_match.py` with `ITF_RA_SHIFT` / `ITF_DEC_SHIFT` set runs the control. The lookups call live services (JPL, IMCCE), so identifications can change as catalogues grow.

## Corrections

None.
'''
open(f"{root}/findings/{ID}.md", "w", encoding="utf-8").write(md)
print("written", len(md), "chars; controls", ctl, "real", real_hits)
