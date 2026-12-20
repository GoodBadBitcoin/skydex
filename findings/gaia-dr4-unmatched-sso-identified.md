---
id: gaia-dr4-unmatched-sso-identified
name: "Gaia DR4 unidentified asteroids: 8 linked to ground tracklets"
batch_count: 68
short_description: "Gaia's larger unidentified moving objects: 42 are known asteroids or comets, 8 link to ground tracklets over 4 to 13 yr"
claim: "Of the 79 Gaia DR4 'Unmatched' Solar System bundles with four or more onboard detections, which merge with linked smaller bundles into 68 distinct objects, 29 coincide within 10 arcsec with a catalogued asteroid or comet, 13 more are candidate identifications at larger offsets, and eight of the remaining 26 (all those with Gaia arcs of two days or more) link to 33 isolated ground-based tracklets on 3 to 6 nights each, spanning 4 to 13 years, with joint n-body fit ground residuals of 0.25 to 0.54 arcsec rms per object and unchanged Gaia residuals, giving candidate multi-opposition main-belt objects."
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
  - "ITF C6F2T82"
  - "ITF C6QKGA2"
  - "ITF P116s24"
  - "ITF MZJA510"
  - "ITF MZAJa37"
  - "ITF SQ713F3"
  - "ITF P21ZSdM"
  - "ITF P222us1"
  - "ITF UB3ED30"
  - "ITF P105KWs"
  - "ITF P10zsGz"
  - "ITF P10ANan"
  - "ITF C9WJJW2"
  - "ITF P10QZEX"
  - "ITF C6QHC42"
  - "ITF C6ZDUW2"
  - "ITF C1HL455"
  - "ITF P22si1p"
  - "ITF TXACDAE"
  - "ITF OGS4899"
  - "ITF UABFEC4"
  - "ITF ZJ9DEE5"
  - "ITF C6ZD0C2"
  - "ITF CF9A7K2"
  - "ITF VVB7DD0"
  - "ITF P10HLYj"
  - "ITF P10IFzh"
  - "ITF CA09PZ2"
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
    value: "8 objects, 33 isolated tracklets, 117 observations"
    dim: "3 to 6 ground nights each over 4.2 to 13.2 yr; ground rms 0.25 to 0.54 arcsec per object (n-body joint fit)"
  - label: control
    value: "30 of 33 tracklets fit below 0.5 arcsec vs 0 of 18 in 6 shifted skies"
    dim: "same search and joint fit, isolated tracklets shifted by 0.5 or 1 deg; 3 shifted hits pass the 1 arcsec cut at 0.64 to 0.88"
  - label: still unidentified
    value: "18 objects"
    dim: "all with Gaia arcs under 2 days; no co-moving known object within 1 deg at JPL"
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
    - { a: 2.3717, e: 0.3036, i: 7.3311, node: 48.4719, peri: 319.2337, label: "P10D7OX + P10DzLB + 2 more" }
    - { a: 2.5535, e: 0.2809, i: 11.4239, node: 348.9191, peri: 236.7559, label: "P116s24 + MZJA510 + 1 more" }
    - { a: 3.3499, e: 0.3757, i: 23.7540, node: 23.6560, peri: 278.2281, label: "SQ713F3 + P21ZSdM + 1 more" }
    - { a: 2.4323, e: 0.2544, i: 22.7609, node: 286.2262, peri: 226.4361, label: "UB3ED30 + P105KWs + 3 more" }
    - { a: 3.1777, e: 0.2216, i: 23.7664, node: 258.9982, peri: 266.7549, label: "P10A0v4 + P10QZEX + 4 more" }
    - { a: 2.7560, e: 0.3781, i: 30.8329, node: 95.9825, peri: 71.9981, label: "TXACDAE + OGS4899 + 3 more" }
    - { a: 2.2433, e: 0.2976, i: 21.9074, node: 257.2895, peri: 122.1295, label: "C14F5P2 + C15X2D2 + 1 more" }
    - { a: 2.6012, e: 0.2154, i: 16.9223, node: 312.0854, peri: 20.3114, label: "VVB7DD0 + P10HLYj + 2 more" }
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
    - path: findings/code/gaia-dr4-unmatched-sso-identified/linkages.json
      label: "The eight multi-year linkages: state vector, covariance, elements, per-observation residuals of every tracklet"
    - path: findings/code/gaia-dr4-unmatched-sso-identified/itf_tracklets_multiyear.txt
      label: "The 117 ground observations of the 33 linked tracklets (MPC 80-column lines, isolated tracklet file of 2026-12-18)"
    - path: findings/code/gaia-dr4-unmatched-sso-identified/gaia_precise_linked.csv
      label: "Gaia DR4 per-CCD astrometry (sso_observation rows) of the eight linked objects"
    - path: findings/code/gaia-dr4-unmatched-sso-identified/nb.py
      label: "N-body propagator and weighted orbit fit (Sun, eight planet systems, relativistic term)"
    - path: findings/code/gaia-dr4-unmatched-sso-identified/pfit.py
      label: "Refit of each object with Gaia per-CCD positions and full error ellipses"
    - path: findings/code/gaia-dr4-unmatched-sso-identified/psearch.py
      label: "Search of the isolated tracklet file along each orbit's uncertainty strip, with optional sky shift for the control"
    - path: findings/code/gaia-dr4-unmatched-sso-identified/jointfit.py
      label: "Joint n-body fit of Gaia and topocentric ground observations, one tracklet added at a time"
    - path: findings/code/gaia-dr4-unmatched-sso-identified/README.md
      label: "Queries, run order, and what each file is"
  repo: null
  data_inputs: "Gaia archive TAP (gea.esac.esa.int): SELECT * FROM gaiadr4.onboard_sso_af_detection WHERE type = 5; MPC isolated tracklet file itf.txt.gz as downloaded 2026-12-13; JPL sb_ident and Horizons APIs; IMCCE SkyBoT cone search. Update of 2026-12-18: gaiadr4.sso_observation rows of the type 5 sources; itf.txt.gz and ObsCodes.html as downloaded 2026-12-18; JPL Horizons vectors of the Sun and planet barycentres; JPL sbdb_query API"
credit:
  observed_by: "ESA Gaia mission (DPAC); Pan-STARRS 1 and 2 (F51, F52); Catalina Sky Survey (703) and Mt. Lemmon Survey (G96); Siding Spring Survey (E12); ESA Optical Ground Station (J04); Altay Astronomical Observatory (N94); Kitt Peak-Bok (V00)"
  measured_by: "Gaia DPAC (onboard detections and per-CCD astrometry, DR4); the observing teams of F51, F52, 703, G96, E12, J04, N94 and V00 (astrometry in the MPC isolated tracklet file)"
  found_by: "GoodBadBitcoin (@GoodBadBitcoin), analysis carried out with Claude (Anthropic)"
data:
  survey: "Gaia; MPC isolated tracklet file"
  release: "Gaia DR4 (gaiadr4.onboard_sso_af_detection, gaiadr4.sso_source, gaiadr4.sso_observation); itf.txt.gz of 2026-12-13 and 2026-12-18"
  usage_rules: "Gaia data are public (ESA/Gaia/DPAC acknowledgement). MPC isolated tracklet astrometry is public."
known_check:
  date: "2026-12-18"
  sources:
    - "JPL sb_ident API, numerically integrated second pass, observer = Gaia state vector, 0.3 deg and then 1.0 deg half-width, at first and last detection"
    - "IMCCE SkyBoT cone search (0.7 deg) at the first detection, corrected to Gaia's position"
    - "MPC isolated tracklet file (itf.txt.gz, 2026-12-13)"
    - "Skydex main at c1c1aa8 (text search for the tables, tracklet IDs and designations)"
    - "2026-12-18: JPL sbdb_query element search around each of the eight joint orbits"
    - "2026-12-18: MPC isolated tracklet file of that day (all 33 linked tracklets still listed as isolated)"
    - "2026-12-19: Skydex main at 3d76ab8 (text search for the 28 newly linked tracklet IDs: no mention)"
  result: "42 of 68 objects have a known counterpart or candidate counterpart; 26 have none in JPL within 1 deg. Update 2026-12-18: none of the eight joint orbits matches a designated object in JPL's catalogue; the only near matches in a, e, i (508800 and 2016 FQ178, for -4160833562) differ by more than 140 deg in argument of perihelion. MPChecker was not queried. Seven JPL lookups failed on first try and were repeated; one bundle (129782 candidate) never got a JPL answer."
reported_to: "MPC identifications service, 2026-12-19: one link submitted (-4159412197: TXACDAE, OGS4899, UABFEC4, ZJ9DEE5, C6ZD0C2), receipt acknowledged, no submission number returned; still pending on 2026-12-20 (the five tracklets remain in the isolated tracklet file). The other seven links are not submitted because they do not meet the MPC night-count criteria."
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

**Three links to ground-based isolated tracklets (first search, 2026-12-13).** Each unidentified object's Gaia-only orbit was propagated over the surrounding days and compared
with the MPC isolated tracklet file. A tracklet counts when at least two of its observations sit at the same offset (within 6 arcsec) from the
predicted track. Then one orbit was fitted to Gaia and ground observations together (observatory positions from JPL Horizons).

| Gaia bundles | Gaia dates (UTC) | Gaia det. | Ground tracklets | Ground obs. | Joint arc (d) | Miss before fit (arcsec) | Gaia rms (arcsec) | Ground rms (arcsec) | a (au) | e | i (deg) | G |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -4159179792 + -4158481698 | 2019-10-11 to 2019-10-22 | 9 | C14F5P2 + C15X2D2 | 6 | 16.8 | 2.3 | 0.059 | 0.132 | 2.243 | 0.298 | 21.91 | 20.42 |
| -4163298756 + -4161142666 | 2017-10-07 to 2017-10-18 | 7 | P10D7OX + P10DzLB | 7 | 32.68 | 12.4 | 0.039 | 0.078 | 2.372 | 0.304 | 7.33 | 20.2 |
| -4160102809 + -4159353812 | 2017-03-22 to 2017-03-31 | 7 | P10A0v4 | 4 | 24.32 | 3.7 | 0.035 | 0.083 | 3.177 | 0.222 | 23.77 | 20.44 |

"Miss before fit" is how far the Gaia-only orbit was from the first ground observation; the ground data were not used to find the orbit.

**Update 2026-12-18: all eight objects with Gaia arcs of two days or more link to ground tracklets across 4 to 13 years.**
Each unidentified object was refitted with Gaia's per-CCD astrometry (`gaiadr4.sso_observation`, full error ellipses, along-scan residuals 2 to 9 mas)
using an n-body model (Sun, eight planet systems from JPL Horizons, relativistic term of the Sun). Each orbit was followed through 2010 to 2026
as a swarm of 300 orbits drawn from the fit covariance, and the whole isolated tracklet file (8.9 million observations) was searched for tracklets
inside the uncertainty strip that move with the nearest swarm orbit. Candidates were then added one at a time to a joint n-body fit with the real
observatory positions; a tracklet was kept when it fits below 1 arcsec rms without degrading the Gaia fit. A second search pass used the joint orbits.
The three earlier links (table further down) are confirmed and extended; five more objects are linked for the first time.

| Gaia bundles | Tracklets | Ground obs. | Nights | Nights per apparition | Ground span (yr) | Ground rms (arcsec) | Gaia chi2 alone / joint (N) | a (au) | e | i (deg) | node (deg) | arg. peri. (deg) | Meets MPC multi-apparition rule |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -4163298756 + -4161142666 | 4 | 14 | 4 | 2+2 | 4.2 | 0.26 | 81.6 / 84.0 (100) | 2.3717 | 0.3036 | 7.331 | 48.472 | 319.234 | no |
| -4160833562 + -4158277800 | 3 | 9 | 3 | 1+2 | 5.4 | 0.54 | 133.4 / 139.3 (240) | 2.5535 | 0.2809 | 11.424 | 348.919 | 236.756 | no |
| -4160755723 + -4157390683 | 3 | 12 | 3 | 1+2 | 13.2 | 0.33 | 80.5 / 81.1 (152) | 3.3499 | 0.3757 | 23.754 | 23.656 | 278.228 | no |
| -4160252528 + -4158942881 | 5 | 17 | 5 | 2+2+1 | 10.8 | 0.52 | 231.9 / 234.0 (362) | 2.4323 | 0.2544 | 22.761 | 286.226 | 226.436 | no |
| -4160102809 + -4159353812 | 6 | 23 | 6 | 1+1+2+2 | 9.7 | 0.25 | 72.4 / 79.1 (96) | 3.1777 | 0.2216 | 23.766 | 258.998 | 266.755 | no |
| -4159412197 | 5 | 19 | 5 | 3+1+1 | 9.1 | 0.45 | 64.2 / 65.5 (122) | 2.7560 | 0.3781 | 30.833 | 95.982 | 71.998 | yes |
| -4159179792 + -4158481698 | 3 | 10 | 3 | 2+1 | 7.2 | 0.27 | 64.2 / 68.2 (98) | 2.2433 | 0.2976 | 21.907 | 257.290 | 122.130 | no |
| -4159022555 + -4156977495 | 4 | 13 | 4 | 1+2+1 | 9.1 | 0.38 | 41.7 / 46.8 (82) | 2.6012 | 0.2154 | 16.922 | 312.085 | 20.311 | no |

"Gaia chi2 alone / joint (N)" is the chi-square of the N Gaia along- and across-scan residuals before and after adding the ground data.
Elements are heliocentric osculating, ecliptic J2000, at the epoch in `linkages.json`. The last column applies the MPC's published night-count
criteria for multi-apparition links of isolated tracklets (apparitions split at gaps over 237 days) to the ground tracklets alone.

| Gaia bundles | Tracklet | Obs. code | Date (UTC) | Obs. | Mag | rms (arcsec) |
|---|---|---|---|---|---|---|
| -4163298756 + -4161142666 | P10D7OX | F51 | 2017-09-15 | 4 | 19.7 | 0.06 |
| -4163298756 + -4161142666 | P10DzLB | F51 | 2017-09-23 | 3 | 19.6 | 0.22 |
| -4163298756 + -4161142666 | C6F2T82 | G96 | 2021-11-06 | 4 | 21.5 | 0.27 |
| -4163298756 + -4161142666 | C6QKGA2 | G96 | 2021-11-28 | 3 | 20.7 | 0.25 |
| -4160833562 + -4158277800 | P116s24 | F51 | 2020-09-17 | 3 | 22.4 | 0.17 |
| -4160833562 + -4158277800 | MZJA510 | N94 | 2024-10-05 | 3 | 21.1 | 0.26 |
| -4160833562 + -4158277800 | MZAJa37 | N94 | 2024-10-09 | 3 | 21.4 | 0.83 |
| -4160755723 + -4157390683 | SQ713F3 | E12 | 2011-08-30 | 4 | 19.6 | 0.41 |
| -4160755723 + -4157390683 | P21ZSdM | F52 | 2024-10-01 | 4 | 21.8 | 0.23 |
| -4160755723 + -4157390683 | P222us1 | F52 | 2024-11-28 | 4 | 21.8 | 0.21 |
| -4160252528 + -4158942881 | UB3ED30 | 703 | 2013-01-16 | 3 | 20.0 | 0.88 |
| -4160252528 + -4158942881 | P105KWs | F51 | 2013-01-21 | 2 | 19.4 | 0.07 |
| -4160252528 + -4158942881 | P10zsGz | F51 | 2017-02-17 | 4 | 20.1 | 0.09 |
| -4160252528 + -4158942881 | P10ANan | F51 | 2017-04-04 | 4 | 19.8 | 0.10 |
| -4160252528 + -4158942881 | C9WJJW2 | G96 | 2023-11-13 | 4 | 22.0 | 0.40 |
| -4160102809 + -4159353812 | P10A0v4 | F51 | 2017-03-07 | 4 | 20.3 | 0.17 |
| -4160102809 + -4159353812 | P10QZEX | F51 | 2019-08-28 | 4 | 22.6 | 0.13 |
| -4160102809 + -4159353812 | C6QHC42 | G96 | 2021-11-28 | 4 | 21.1 | 0.32 |
| -4160102809 + -4159353812 | C6ZDUW2 | G96 | 2022-01-06 | 3 | 22.0 | 0.45 |
| -4160102809 + -4159353812 | C1HL455 | V00 | 2026-11-05 | 4 | 21.4 | 0.19 |
| -4160102809 + -4159353812 | P22si1p | F52 | 2026-11-14 | 4 | 22.0 | 0.18 |
| -4159412197 | TXACDAE | G96 | 2012-12-08 | 4 | 20.6 | 0.83 |
| -4159412197 | OGS4899 | J04 | 2012-12-16 | 4 | 20.0 | 0.26 |
| -4159412197 | UABFEC4 | G96 | 2013-01-06 | 4 | 19.6 | 0.17 |
| -4159412197 | ZJ9DEE5 | G96 | 2018-05-10 | 4 | 20.7 | 0.20 |
| -4159412197 | C6ZD0C2 | G96 | 2022-01-06 | 3 | 20.5 | 0.19 |
| -4159179792 + -4158481698 | C14F5P2 | G96 | 2019-10-06 | 3 | 20.5 | 0.35 |
| -4159179792 + -4158481698 | C15X2D2 | G96 | 2019-10-18 | 3 | 20.2 | 0.19 |
| -4159179792 + -4158481698 | CF9A7K2 | G96 | 2026-12-16 | 4 | 21.4 | 0.33 |
| -4159022555 + -4156977495 | VVB7DD0 | G96 | 2014-11-13 | 4 | 21.3 | 0.40 |
| -4159022555 + -4156977495 | P10HLYj | F51 | 2018-06-12 | 3 | 20.7 | 0.16 |
| -4159022555 + -4156977495 | P10IFzh | F51 | 2018-08-07 | 3 | 20.2 | 0.04 |
| -4159022555 + -4156977495 | CA09PZ2 | G96 | 2023-12-11 | 3 | 20.4 | 0.51 |

Three tracklets fit more loosely (MZAJa37 0.83, UB3ED30 0.88, TXACDAE 0.83 arcsec; in TXACDAE one of four positions is 1.4 arcsec off).
Each belongs to an object with at least two tight tracklets in other years.

**Control for the multi-year search.** The same search and joint fit were run on six shifted skies (isolated tracklets moved by 0.5 or 1 degree).
Real sky: 33 tracklets kept, 30 of them below 0.5 arcsec rms. Shifted skies: 18 raw candidates, 15 rejected by the joint fit, 3 kept at 0.64, 0.66
and 0.88 arcsec, none below 0.5 arcsec. So a single loose tracklet could be chance; a set of tight ones on one orbit is not explained by chance.

**Method check on a known object.** The 8.8-day Gaia arc of 2025 WQ43 (a bundle identified above), fitted the same way, gives a = 2.7584 au,
e = 0.3128, i = 24.416 deg against JPL's 2.7583, 0.3129, 24.414, and predicts JPL's position to 2 arcsec at 30 days, 33 to 50 arcsec at 150 days
and 240 arcsec at 900 days. The propagator alone agrees with JPL to 320 km after 3000 days for three asteroids.

**Control (first search, 2026-12-13).** The identical tracklet search was repeated with the isolated-tracklet sky shifted by 1.5 or 3 degrees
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

Unidentified objects without a ground link (the five objects with arcs over two days that stood here until 2026-12-18 are now in the linkage table under Evidence):

| Gaia bundles | Det. | Arc (d) | First seen (UTC) | RA (deg) | Dec (deg) | G | a (au) | e | i (deg) | Orbit |
|---|---|---|---|---|---|---|---|---|---|---|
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

- Orbits in the catalogue and in the first-search table are two-body fits (Sun only, no planetary perturbations), approximate and without formal uncertainties.
- The eight multi-year orbits are n-body fits with covariance (`linkages.json`). The model leaves out the large asteroids and treats Earth and Moon as one body; measured against JPL this costs about 0.2 arcsec over eight years, comparable to the ground residuals.
- Ground observations were weighted with an assumed 0.5 arcsec error; star-catalogue corrections were not applied to older astrometry.
- Orbits from arcs shorter than 1.5 days are marked "short-arc, indicative only". Three of them are plainly unphysical (for example e > 1) and should be read as "unconstrained".
- Offsets larger than 10 arcsec (13 objects, up to 10 arcmin) are candidate identifications: same motion and brightness at both ends of the bundle, but not confirmed by a joint fit with the object's later observations.

## Confidence

Judgment calls, not computed probabilities. The 29 identifications within 10 arcsec are secure (chance expectation about 2 in the full 2,549-bundle sample).
The eight multi-year links are strong: 3 to 6 ground nights each in two to four apparitions on one orbit that also fits Gaia at the few-mas level, with a control that produces no tight false tracklet. The weakest is -4160833562 (three ground nights, one tracklet at 0.83 arcsec). None is confirmed by the MPC (the one qualifying link was submitted on 2026-12-19 and is pending): by its published night-count criteria only -4159412197 qualifies for automatic acceptance from the ground tracklets alone, because the other seven have at most two ground nights in any one apparition, and Gaia's astrometry of these objects is not in the MPC database.
"Unidentified" means no counterpart was found in the sources listed, not that none exists: a catalogued object with a poor orbit could lie more than 1 degree away.

## Left out

- The 2,470 bundles with two or three detections, except where they linked to a larger bundle. Only 1% of the two-detection bundles lie within 10 arcsec of a known object, against 32% of the larger ones, so many may be spurious pairings; this was not tested.
- The catalogue and the first search use the coarser onboard positions; only the multi-year update uses Gaia's precise per-CCD astrometry.
- The multi-year search covered only objects with Gaia arcs of two days or more. The 18 short-arc objects need a ranging search (their orbit uncertainty is not Gaussian); one of them (-4157956556) has no precise astrometry.
- Links between two small bundles were not searched.
- For single bundles the isolated-tracklet search covered only 4 days either side.

## Open questions

- Further tracklets in the apparitions that now hold one or two ground nights would let the MPC accept the other seven links; new survey data may supply them.
- MPChecker was not queried; the comparison with designated objects is an element search at JPL.
- Do the 13 large-offset identifications survive a joint fit with those objects' MPC observations?
- Can a ranging search link any of the 18 short-arc objects?

## Reproduce

Files are under `findings/code/gaia-dr4-unmatched-sso-identified/`; `README.md` gives the archive queries and run order. `build_catalog.py` regenerates `catalog.csv` and `summary.json`; `joint_itf.py` regenerates the three joint fits; `itf_match.py` with `ITF_RA_SHIFT` / `ITF_DEC_SHIFT` set runs the control. For the multi-year update run `pfit.py`, `psearch.py`, `jointfit.py` in that order (details in `README.md`); `linkage_tables.py` rebuilds the two tables from `linkages.json`. The lookups call live services (JPL, IMCCE), so identifications can change as catalogues grow.

## Corrections

- 2026-12-18: Extended, nothing withdrawn. Refit with Gaia per-CCD astrometry and an n-body model; search of the whole isolated tracklet file over 2010 to 2026. The three ground links of 2026-12-13 are confirmed and now span 4 to 10 years; five more objects are linked (8 objects, 33 tracklets). Title, claim, summary rows, identifiers, orbit list, credit and known-object check updated; five rows moved from the unidentified table to the new linkage table; "still unidentified" goes from 23 to 18. The two-body elements of the first-search table are kept as published.
- 2026-12-20: `reported_to` updated. The link for -4159412197 was submitted to the MPC identifications service on 2026-12-19 and acknowledged; in the isolated tracklet file of 2026-12-20 its five tracklets are still listed, so the outcome is open. No other change.
