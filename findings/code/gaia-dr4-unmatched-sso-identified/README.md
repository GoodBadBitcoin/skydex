# Gaia DR4 unmatched Solar System bundles: identifications and ground links

All scripts use Python 3 with numpy only and expect to be run from this folder.

## Inputs (public, not all stored here)

- Gaia archive TAP, `https://gea.esac.esa.int/tap-server/tap/sync`:
  `SELECT number_mp, type, denomination, transit_id, fov, epoch, ra, dec, approx_g_mag, x_gaia_geocentric, y_gaia_geocentric, z_gaia_geocentric, vx_gaia_geocentric, vy_gaia_geocentric, vz_gaia_geocentric FROM gaiadr4.onboard_sso_af_detection WHERE type = 5`
  saved as `unmatched_bundles.csv` (2,549 bundles, 5,719 rows, about 1 MB, not stored). `gaia_onboard_detections.csv` holds the rows of the catalogued bundles.
- `bundles_first.csv`: first row of each bundle from the file above.
- MPC isolated tracklet file `itf.txt.gz` (downloaded 2026-12-13); `itf_extract.py` cuts it to late 2016 to early 2020.
- Live services: JPL `sb_ident` and Horizons, IMCCE SkyBoT.

Epochs are TCB days since J2010.0; UTC is taken as TCB minus 89.4 s for these dates.

## Run order

1. `skybot_ident.py bundles_first.csv bundles_first.jsonl` (SkyBoT lookup, corrected to Gaia's position; `control_known.*` is the same lookup on asteroids Gaia did match)
2. `multi.py 4` (orbit fit and JPL lookup at first and last detection, bundles with 4+ detections) -> `multi.jsonl`
3. `wide.py` (1 degree JPL lookup for unresolved bundles) -> `wide.jsonl` (about 1 MB, not stored)
4. `link.py` (pairwise joint fits) -> `link.jsonl`
5. `assemble.py` -> `objects.json`
6. `itf_extract.py itf.txt.gz itf_2016_2020.csv 2457680 2458900`, then `itf_match.py` -> `itf_match.jsonl`; with `ITF_RA_SHIFT` or `ITF_DEC_SHIFT` set it writes a control file
7. `joint_itf.py` -> `joint_itf.json`
8. `build_catalog.py` -> `catalog.csv`, `summary.json`
9. `gen_draft.py` writes the finding page from those files

## Known limits

Two-body orbits only. No formal uncertainties. Identifications depend on the state of the JPL and IMCCE catalogues on 2026-12-13.

## Update 2026-12-18: precise refit and multi-year linkages

Result files: `linkages.json` (eight objects: barycentric ICRF state at `t0` in au and au/day, covariance, heliocentric
elements, kept tracklets with per-observation residuals in mas), `itf_tracklets_multiyear.txt` (the 117 MPC lines),
`pfit.json` (Gaia-only precise fits of all objects), `psearch.jsonl` and `psearch2.jsonl` (raw candidates of the two
search passes), `psearch_ctl_*.jsonl` and `psearch_ctl_*_joint.json` (shifted-sky control; `p`/`m` in the file names
stand for the `+`/`-` signs the scripts write).

Extra inputs:
- `sso_obs_type5.csv`: Gaia archive, the `gaiadr4.sso_observation` rows of all `type = 5` sources (9.6 MB, not stored).
  `gaia_precise_linked.csv` holds the rows of the eight linked objects with the same columns.
- `itf.txt.gz` and `ObsCodes.html` from the MPC (2026-12-18); the observatory lines saved as `obscodes.txt`.
- JPL Horizons vectors of the Sun and the planet barycentres, fetched and cached by `nb.py` on first use (`ephem_cache.npz`).

Run order (plain `python`, from this folder):
1. `nbtest.py`, `ctltest.py`: propagator against JPL; Gaia-only fit of 2025 WQ43 against JPL's orbit.
2. `pfit.py` -> `pfit.json`
3. `psearch.py itf.txt.gz 2` -> `psearch.jsonl`; with two more arguments (RA and Dec shift in degrees) it writes a control file.
4. `jointfit.py` -> `jointfit.json`; given a control file it applies the same shift.
5. Second pass: the joint orbits as input (`PS_IN`), output `psearch2.jsonl` (`PS_OUT`), then the joint fit again.
6. `linkage_tables.py` -> the two tables of the finding page, the tracklet line file, and the list of links that meet
   the MPC's night-count criteria.

Limits: no perturbations by large asteroids, Earth and Moon as one body (about 0.2 arcsec over eight years against JPL);
ground observations weighted with an assumed 0.5 arcsec; objects with Gaia arcs under two days were not searched.
