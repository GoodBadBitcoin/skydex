---
id: gaia-dr4-unmatched-sso-identified
name: "Gaia DR4 unidentified asteroids: 3 linked to ground tracklets"
batch_count: 68
short_description: "Gaia's larger unidentified moving objects: 42 are known asteroids or comets, 3 link to unlinked ground tracklets"
claim: "Of the 79 Gaia DR4 'Unmatched' Solar System bundles with four or more onboard detections, which merge with linked smaller bundles into 68 distinct objects, 29 coincide within 10 arcsec with a catalogued asteroid or comet, 13 more are candidate identifications at larger offsets, and three of the remaining 26 link to isolated ground-based tracklets (Pan-STARRS and Catalina) with joint-fit ground residuals of 0.08 to 0.13 arcsec rms, giving candidate main-belt objects with arcs of 17 to 33 days."
claim_type: link
status: candidate
kind: main-belt-asteroid
moving: true
discoverer: "GoodBadBitcoin (@GoodBadBitcoin)"
discovered_date: "2026-12-13"
viewer: solar-orbit
coords:
  ra_deg: 337.316100
  dec_deg: -22.904335
  epoch_mjd: 58033.78981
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
    value: "79 bundles with 4+ detections -> 68 objects"
    dim: "from 2549 Unmatched bundles (5719 detections); 24 pairwise links"
  - label: identified
    value: "29 within 10 arcsec, 13 candidates beyond"
    dim: "23 designated after Gaia saw them, 17 before, 2 comets"
  - label: ground links
    value: "3 objects, 5 isolated tracklets, 17 observations"
    dim: "joint arcs 16.8 to 32.68 d; ground rms 0.078 to 0.132 arcsec"
  - label: control
    value: "5 co-moving tracklets on track vs 0 in 6 shifted skies"
    dim: "same code, isolated tracklets shifted by 1.5 or 3 deg"
  - label: still unidentified
    value: "23 objects"
    dim: "no co-moving known object within 1 deg at JPL; mostly declination -40 to -67"
viewer_data:
  export_pill: "Gaia DR4 unidentified objects linked to ground tracklets"
  el:
    a: 2.37177
    e: 0.30361
    i: 7.331
    node: 48.4722
    peri: 319.2381
    M0: 354.9161
    n: 0.2698334
    epoch: 2458038.71814
  obs_jd:
    - 2458011.8711
    - 2458011.88012
    - 2458011.88913
    - 2458011.89814
    - 2458019.84987
    - 2458019.86084
    - 2458019.88293
    - 2458034.29061
    - 2458034.36469
    - 2458034.5408
    - 2458034.61487
    - 2458044.29724
    - 2458044.37131
    - 2458044.54744
  orbits:
    - { a: 2.2432, e: 0.2976, i: 21.9064, node: 257.2932, peri: 122.1131, label: "C14F5P2 + C15X2D2" }
    - { a: 2.37177, e: 0.30361, i: 7.331, node: 48.4722, peri: 319.2381, label: "P10D7OX + P10DzLB" }
    - { a: 3.17736, e: 0.22156, i: 23.7657, node: 259.0049, peri: 266.7075, label: "P10A0v4" }
reproduce:
  command: python3 findings/code/gaia-dr4-unmatched-sso-identified/build_catalog.py
  files:
    - path: findings/code/gaia-dr4-unmatched-sso-identified/catalog.csv
      label: "One row per distinct object: bundles, dates, identification, offsets, fitted orbit"
    - path: findings/code/gaia-dr4-unmatched-sso-identified/joint_itf.json
      label: "Joint Gaia + ground fits for the three linkages: elements, residuals, state vectors"
    - path: findings/code/gaia-dr4-unmatched-sso-identified/itf_tracklets.txt
      label: "The 17 ground observations (MPC 80-column lines from the isolated tracklet file)"
    - path: findings/code/gaia-dr4-unmatched-sso-identified/gaia_onboard_detections.csv
      label: "Gaia DR4 onboard detections of every catalogued bundle, as returned by the archive"
    - path: findings/code/gaia-dr4-unmatched-sso-identified/build_catalog.py
      label: "Builds catalog.csv and summary.json from the intermediate results"
    - path: findings/code/gaia-dr4-unmatched-sso-identified/orbit_fit.py
      label: "Two-body orbit fit with light time and ranging start values"
    - path: findings/code/gaia-dr4-unmatched-sso-identified/joint_itf.py
      label: "Joint fit of Gaia and topocentric ground observations"
    - path: findings/code/gaia-dr4-unmatched-sso-identified/itf_match.py
      label: "Match against isolated tracklets, with optional sky shift for the control"
    - path: findings/code/gaia-dr4-unmatched-sso-identified/README.md
      label: "Queries, run order, and what each file is"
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
  result: "42 of 68 objects have a known counterpart or candidate counterpart; 26 have none in JPL within 1 deg. MPChecker was not queried. Seven JPL lookups failed on first try and were repeated; one bundle (129782 candidate) never got a JPL answer."
reported_to: "not yet"
---

## Evidence

**What the sample is.** Gaia DR4 publishes onboard detections of moving objects that its pipeline did not match to a known body
(`gaiadr4.onboard_sso_af_detection`, `type = 5`, `denomination = 'Unmatched'`): 2549 bundles, 5719 detections,
December 2016 to January 2020. Gaia's own release counts 1,957 unidentified objects, so the existence of this set is documented and is not the claim here.
This entry covers the 79 bundles with four or more detections, plus smaller bundles that link to them.

**They are real moving objects.** Each of the 68 objects fits a heliocentric two-body orbit with rms 0.069 arcsec or better
(onboard positions are quoted at about 0.05 arcsec).

**Identification method recovers known asteroids.** The same SkyBoT lookup with the same Gaia parallax correction was run on 113 faint
(G > 20.2) asteroids that Gaia *did* match: 112 were recovered within 2 arcsec, 109 under the exact number Gaia gives; the one miss was an empty
service answer. JPL sb_ident with Gaia's state vector returned asteroid 668643 at 0.32 arcsec from Gaia's position.

**Linking between bundles.** For each larger bundle, every bundle seen within 25 days nearby was fitted jointly: 24 pairs fit at
0.07 arcsec rms or better, and the best non-link is at 9 arcsec. Two pairs that were identified separately as the same asteroid also link to each
other (2023 TQ127, 2021 TB213).

**Three links to ground-based isolated tracklets.** Each unidentified object's Gaia-only orbit was propagated over the surrounding days and compared
with the MPC isolated tracklet file. A tracklet counts when at least two of its observations sit at the same offset (within 6 arcsec) from the
predicted track. Then one orbit was fitted to Gaia and ground observations together (observatory positions from JPL Horizons).

| Gaia bundles | Gaia dates (UTC) | Gaia det. | Ground tracklets | Ground obs. | Joint arc (d) | Miss before fit (arcsec) | Gaia rms (arcsec) | Ground rms (arcsec) | a (au) | e | i (deg) | G |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -4159179792 + -4158481698 | 2019-10-11 to 2019-10-22 | 9 | C14F5P2 + C15X2D2 | 6 | 16.8 | 2.3 | 0.059 | 0.132 | 2.243 | 0.298 | 21.91 | 20.42 |
| -4163298756 + -4161142666 | 2017-10-07 to 2017-10-18 | 7 | P10D7OX + P10DzLB | 7 | 32.68 | 12.4 | 0.039 | 0.078 | 2.372 | 0.304 | 7.33 | 20.2 |
| -4160102809 + -4159353812 | 2017-03-22 to 2017-03-31 | 7 | P10A0v4 | 4 | 24.32 | 3.7 | 0.035 | 0.083 | 3.177 | 0.222 | 23.77 | 20.44 |

"Miss before fit" is how far the Gaia-only orbit was from the first ground observation; the ground data were not used to find the orbit.

**Control.** The identical tracklet search was repeated with the isolated-tracklet sky shifted by 1.5 or 3 degrees
(6 shifts). Real sky: 5 co-moving tracklets within 60 arcsec of a predicted track. Shifted skies: 0, 0, 0, 0, 0, 0.

**Two services disagree, and it matters.** 2025 PF1 lies 0.2 arcsec from two separate bundles according to SkyBoT, while the JPL lookup did not
list it in the field. With JPL alone it would have been called unidentified.

## Measured

Identified objects (offset = separation of the catalogued position from Gaia's first detection, as seen from Gaia):

| Object | Gaia det. | Arc (d) | First seen (UTC) | Offset (arcsec) | Designated after Gaia saw it | Source |
|---|---|---|---|---|---|---|
| 45P/Honda-Mrkos-Pajdusakova | 17 | 2.325 | 2017-04-06 | 0.6 | comet | JPL sb_ident |
| 2025 WQ43 | 14 | 8.756 | 2017-03-15 | 0.7 | yes | JPL sb_ident |
| 2024 LL20 | 11 | 2.001 | 2019-09-09 | 0.3 | yes | JPL sb_ident |
| 104249 2000 EQ136 | 10 | 3.076 | 2019-07-05 | 0.2 | no | JPL sb_ident |
| 2025 PF1 | 10 | 9.433 | 2018-04-05 | 0.17 | yes | IMCCE SkyBoT |
| 2012 BT193 | 10 | 4.428 | 2017-06-29 | 0.7 | no | JPL sb_ident |
| 2021 TB213 | 10 | 2.427 | 2017-12-25 | 1.4 | yes | JPL sb_ident |
| 2014 TG49 | 10 | 1.825 | 2019-09-11 | 0.7 | no | JPL sb_ident |
| 2017 MG42 | 9 | 2.928 | 2017-07-05 | 0.9 | no | JPL sb_ident |
| 49506 1999 CE20 | 8 | 7.078 | 2018-01-01 | 0.3 | no | JPL sb_ident |
| 2018 VK203 | 7 | 11.833 | 2018-11-28 | 0.22 | no | IMCCE SkyBoT |
| 2012 JA74 | 7 | 3.076 | 2019-09-04 | 1.3 | no | JPL sb_ident |
| 2017 DE183 | 7 | 5.328 | 2017-03-08 | 0.9 | no | JPL sb_ident |
| 2022 EA26 | 7 | 1.575 | 2017-07-31 | 6.1 | yes | JPL sb_ident |
| 829119 2005 YB100 | 6 | 11.831 | 2017-10-03 | 0.32 | no | IMCCE SkyBoT |
| 845130 2017 RK177 | 6 | 12.331 | 2017-10-03 | 0.29 | no | IMCCE SkyBoT |
| 2013 VN98 | 5 | 0.825 | 2017-10-06 | 1.0 | no | JPL sb_ident |
| 2014 RT72 | 5 | 1.075 | 2019-07-17 | 1.6 | no | JPL sb_ident |
| 2025 NQ159 | 5 | 0.825 | 2017-11-23 | 1.1 | yes | JPL sb_ident |
| 2026 TC | 5 | 0.5 | 2017-01-21 | 0.6 | yes | JPL sb_ident |
| 2023 BH22 | 4 | 0.324 | 2019-04-03 | 1.4 | yes | JPL sb_ident |
| 315P/LONEOS | 4 | 0.324 | 2017-04-08 | 0.9 | comet | JPL sb_ident |
| 2020 VN43 | 4 | 0.324 | 2017-05-21 | 2.1 | yes | JPL sb_ident |
| 2019 UQ204 | 4 | 0.426 | 2019-11-18 | 0.9 | no | JPL sb_ident |
| 2025 OP7 | 4 | 0.426 | 2017-10-07 | 0.7 | yes | JPL sb_ident |
| 2022 EL15 | 4 | 0.324 | 2018-08-15 | 1.0 | yes | JPL sb_ident |
| 2020 WA34 | 4 | 0.574 | 2019-09-08 | 0.1 | yes | JPL sb_ident |
| 2013 GC172 | 4 | 0.574 | 2018-07-18 | 1.0 | no | JPL sb_ident |
| 2025 NJ8 | 4 | 0.426 | 2019-06-12 | 6.2 | yes | JPL sb_ident |
| 2023 XK36 | 40 | 5.755 | 2017-09-30 | 236.4 | yes | JPL sb_ident |
| 2023 TQ127 | 18 | 6.255 | 2018-07-22 | 133.0 | yes | JPL sb_ident |
| 2014 NT61 | 11 | 5.078 | 2019-05-22 | 604.7 | no | JPL sb_ident |
| 2024 RE10 | 9 | 4.077 | 2019-09-06 | 29.5 | yes | JPL sb_ident |
| 2026 TG173 | 8 | 15.083 | 2017-09-23 | 317.9 | yes | JPL sb_ident |
| 2023 FK26 | 8 | 1.325 | 2019-06-15 | 21.6 | yes | JPL sb_ident |
| 2024 BW21 | 5 | 0.574 | 2019-12-13 | 27.7 | yes | JPL sb_ident |
| 2026 DD63 | 4 | 0.574 | 2018-05-08 | 267.5 | yes | JPL sb_ident |
| 2022 BO80 | 4 | 0.5 | 2016-12-14 | 131.3 | yes | JPL sb_ident |
| 2014 WW6 | 4 | 0.5 | 2018-08-10 | 54.1 | no | JPL sb_ident |
| 2024 HF16 | 4 | 0.574 | 2018-06-07 | 250.3 | yes | JPL sb_ident |
| 2025 YS10 | 4 | 0.5 | 2019-04-17 | 279.3 | yes | JPL sb_ident |
| 129782 1999 JJ53 | 4 | 0.324 | 2016-12-21 | 8.52 | no | IMCCE SkyBoT |

Unidentified objects without a ground link:

| Gaia bundles | Det. | Arc (d) | First seen (UTC) | RA (deg) | Dec (deg) | G | a (au) | e | i (deg) | Orbit |
|---|---|---|---|---|---|---|---|---|---|---|
| -4160252528 + -4158942881 | 28 | 6.079 | 2017-03-09 | 166.8967 | -41.6350 | 20.18 | 2.4322 | 0.2545 | 22.759 | ok |
| -4160833562 + -4158277800 | 17 | 4.827 | 2019-05-27 | 296.9903 | -41.3370 | 20.44 | 2.5483 | 0.2793 | 11.424 | ok |
| -4160755723 + -4157390683 | 11 | 15.51 | 2017-07-23 | 285.5274 | -65.0718 | 19.98 | 3.3456 | 0.375 | 23.749 | ok |
| -4159412197 | 9 | 2.001 | 2018-05-02 | 254.3969 | 15.7019 | 20.67 | 2.73 | 0.3724 | 30.726 | ok |
| -4159022555 + -4156977495 | 7 | 2.252 | 2018-08-25 | 287.6653 | -25.3395 | 20.69 | 2.5942 | 0.2173 | 16.787 | ok |
| -4162462678 | 6 | 0.751 | 2019-04-09 | 189.0889 | -52.1845 | 20.06 | 2.675 | 0.3266 | 27.059 | short-arc, indicative only |
| -4158592381 | 6 | 0.824 | 2018-07-10 | 321.0371 | 11.0525 | 20.45 | 2.7145 | 0.2013 | 14.985 | short-arc, indicative only |
| -4164438146 | 5 | 0.677 | 2018-08-11 | 337.2810 | -60.9838 | 20.64 | 1.9126 | 0.075 | 23.753 | short-arc, indicative only |
| -4164401278 | 5 | 1.001 | 2019-11-08 | 5.9127 | -12.6019 | 20.5 | 2.6014 | 0.2697 | 14.988 | short-arc, indicative only |
| -4162886397 | 5 | 1.075 | 2019-09-07 | 319.1400 | -44.7847 | 20.42 | 2.5842 | 0.3465 | 15.724 | short-arc, indicative only |
| -4162445662 | 5 | 0.75 | 2016-12-18 | 118.3386 | 62.8411 | 20.42 | 2.9654 | 0.3923 | 25.54 | short-arc, indicative only |
| -4162401559 | 5 | 0.676 | 2018-05-26 | 286.1017 | -53.3469 | 20.19 | 3.3124 | 0.5483 | 16.01 | short-arc, indicative only |
| -4161653804 | 5 | 0.825 | 2017-08-06 | 273.8607 | -44.9172 | 20.58 | 2.5504 | 0.2417 | 11.965 | short-arc, indicative only |
| -4159108958 | 5 | 0.75 | 2018-05-26 | 274.9790 | -60.7614 | 19.12 | 3.0807 | 0.4928 | 19.583 | short-arc, indicative only |
| -4157956556 | 5 | 0.5 | 2019-07-17 | 341.3777 | -50.0879 | 20.55 | 2.967 | 0.495 | 22.793 | short-arc, indicative only |
| -4156683932 | 5 | 0.677 | 2017-04-29 | 263.7827 | -15.0520 | 20.34 | 2.9982 | 0.3043 | 26.419 | short-arc, indicative only |
| -4164510564 | 4 | 0.75 | 2017-10-27 | 11.6915 | 55.2728 | 20.21 | 3.0929 | 0.4631 | 31.554 | short-arc, indicative only |
| -4163320937 | 4 | 0.324 | 2018-08-08 | 280.8614 | -56.3334 | 19.18 | 3.5144 | 0.5656 | 17.077 | short-arc, indicative only |
| -4162694205 | 4 | 0.324 | 2018-08-03 | 286.2459 | -67.2547 | 20.34 | -0.0738 | 13.5302 | 81.949 | short-arc, indicative only |
| -4161537028 | 4 | 0.574 | 2017-05-20 | 189.6248 | -49.1131 | 20.52 | 3.1574 | 0.2835 | 24.696 | short-arc, indicative only |
| -4160431458 | 4 | 0.324 | 2018-03-14 | 181.5345 | -53.3431 | 20.3 | 2.9572 | 0.4532 | 24.608 | short-arc, indicative only |
| -4158895344 | 4 | 0.751 | 2018-10-01 | 47.3036 | -19.0933 | 20.68 | 2.7524 | 0.3379 | 17.831 | short-arc, indicative only |
| -4157896222 | 4 | 0.5 | 2018-10-21 | 354.1328 | -22.1726 | 20.48 | 2.561 | 0.2729 | 12.807 | short-arc, indicative only |

Positions, times and magnitudes are Gaia's published values, unmodified; see `gaia_onboard_detections.csv`. Ground observations are the MPC lines in `itf_tracklets.txt`.

## Inferred

- Orbits are two-body fits (Sun only, no planetary perturbations). Over 17 to 33 days this is good to roughly an arcsecond; the residuals suggest it was sufficient, but the elements are approximate and carry no formal uncertainties.
- Orbits from arcs shorter than 1.5 days are marked "short-arc, indicative only". Three of them are plainly unphysical (for example e > 1) and should be read as "unconstrained".
- Offsets larger than 10 arcsec (13 objects, up to 10 arcmin) are candidate identifications: same motion and brightness at both ends of the bundle, but not confirmed by a joint fit with the object's later observations.

## Confidence

Judgment calls, not computed probabilities. The 29 identifications within 10 arcsec are secure (chance expectation about 2 in the full 2,549-bundle sample).
The three ground links are strong for the two objects with two tracklets on different nights and moderate for the one with a single 40-minute tracklet.
"Unidentified" means no counterpart was found in the sources listed, not that none exists: a catalogued object with a poor orbit could lie more than 1 degree away.

## Left out

- The 2,470 bundles with two or three detections, except where they linked to a larger bundle. Only 1% of the two-detection bundles lie within 10 arcsec of a known object, against 32% of the larger ones, so many may be spurious pairings; this was not tested.
- Gaia's precise per-CCD astrometry (`gaiadr4.sso_observation`) was downloaded but not used; fits use the coarser onboard positions.
- Links between two small bundles were not searched.
- For single bundles the isolated-tracklet search covered only 4 days either side.

## Open questions

- Do the three linked objects match any designated object with a short arc? MPChecker and a full orbit-catalogue comparison with the joint elements would answer that.
- Do the 13 large-offset identifications survive a joint fit with those objects' MPC observations?
- Do the precise Gaia positions extend the reach of the tracklet search for the remaining 23 objects?

## Reproduce

Files are under `findings/code/gaia-dr4-unmatched-sso-identified/`; `README.md` gives the archive queries and run order. `build_catalog.py` regenerates `catalog.csv` and `summary.json`; `joint_itf.py` regenerates the three joint fits; `itf_match.py` with `ITF_RA_SHIFT` / `ITF_DEC_SHIFT` set runs the control. The lookups call live services (JPL, IMCCE), so identifications can change as catalogues grow.

## Corrections

None.
