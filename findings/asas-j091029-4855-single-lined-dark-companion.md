---
id: asas-j091029-4855-single-lined-dark-companion
name: ASAS J091029-4855.5
short_description: "Star catalogued as a contact binary is one stretched star whipped around by an unseen partner every 8 hours"
claim: "Gaia DR4 epoch radial velocities show that ASAS J091029-4855.5 (P = 0.33834 d, catalogued as an EW contact binary) is single-lined with K1 = 216 ± 7 km/s, f(M) = 0.35 M☉, and no second line system; light-curve fits favour a near-Roche-filling low-mass star with a dark 0.56-1.07 M☉ companion (white dwarf candidate) over a main-sequence companion."
claim_type: reclassification
status: candidate
kind: dark-companion-candidate
uat:
  - Ellipsoidal variable stars
  - Spectroscopic binary stars
  - White dwarf stars
  - Trinary stars
moving: false
hunt: ellipsoidal-compact-companions

discoverer: "GoodBadBitcoin (@GoodBadBitcoin)"
discovered_date: "2026-12-17"

viewer: data-plot

images:
  cutout: null
  cutout_label: null
  fov_arcsec: 120
  survey: dss2
  blink_surveys: ["dss2", "unwise"]
  scale_label: null
  figure: null
  figure_caption: null

coords:
  ra_deg: 137.61935
  dec_deg: -48.92356
  epoch_mjd: 57936.375

identifiers:
  - Gaia DR4 5326021891021427840
  - Gaia DR3 5326021891021427840
  - ASAS J091029-4855.5
  - ASASSN-V J091028.67-485525.1
  - TIC 355664290
  - UCAC4 206-028129
  - 3eRASS J091028.7-485525
  - LSXPS J091029.2-485526

summary_rows:
  - label: orbit
    value: "P 0.3383382 d · K1 216 ± 7 km/s"
    dim: "42 Gaia DR4 epoch velocities · circular fit"
  - label: mass function
    value: "0.35 M☉"
    dim: "0.32-0.39 · minimum mass of the unseen star"
  - label: second star's lines
    value: "not detected"
    dim: "injected 10 % of the light is recovered"
  - label: companion (model)
    value: "0.56-1.07 M☉, dark"
    dim: "home-made Roche model · not validated"
  - label: third star
    value: "M dwarf at 88 arcsec (~11800 au)"
    dim: "RV -29.5 ± 0.9 vs systemic -25 ± 4 km/s"

viewer_data:
  export_pill: "P = 8.12 h · K1 = 216 km/s · f(M) = 0.35 M☉ · single-lined"
  plot:
    mode: phase
    x_label: "Orbital phase (0 = deeper light minimum, visible star behind)"
    y_label: "Radial velocity (km/s)"
    y_ref: -24.7
    series:
    - label: "Gaia DR4 epoch radial velocities (42 valid transits)"
      color: '#dc2626'
      style: points
      points:
      - [0.0253, -75.8, 13.7]
      - [0.0511, -111.1, 5.2]
      - [0.0538, -119.4, 3.8]
      - [0.0688, -156.9, 4.7]
      - [0.1152, -131.2, 4.5]
      - [0.1536, -214.4, 5.4]
      - [0.1538, -180.1, 6.6]
      - [0.1993, -212.1, 4.1]
      - [0.2398, -278.8, 3.2]
      - [0.2440, -264.9, 4.9]
      - [0.2609, -196.7, 7.1]
      - [0.2686, -284.9, 11.4]
      - [0.2789, -236.1, 6.1]
      - [0.3167, -249.3, 4.5]
      - [0.3484, -178.6, 4.2]
      - [0.3495, -189.5, 4.6]
      - [0.3723, -165.7, 4.1]
      - [0.3971, -109.8, 4.7]
      - [0.4146, -117.5, 43.9]
      - [0.4207, -142.1, 5.0]
      - [0.4585, -46.9, 5.8]
      - [0.4698, -24.6, 11.4]
      - [0.4874, -1.6, 3.9]
      - [0.5047, -24.6, 6.3]
      - [0.5116, 20.8, 2.5]
      - [0.5207, 22.7, 5.4]
      - [0.5682, 114.1, 4.8]
      - [0.5840, 127.3, 12.7]
      - [0.6174, 122.7, 4.7]
      - [0.6206, 149.8, 4.8]
      - [0.6424, 171.3, 4.4]
      - [0.6630, 172.0, 5.7]
      - [0.6717, 204.4, 4.2]
      - [0.7466, 138.9, 5.6]
      - [0.7963, 152.2, 4.2]
      - [0.8031, 167.7, 4.9]
      - [0.8323, 133.1, 2.8]
      - [0.8350, 137.5, 3.9]
      - [0.8535, 142.5, 3.3]
      - [0.8904, 81.5, 9.3]
      - [0.9834, -18.9, 8.6]
      - [0.9961, -40.4, 4.5]
    - label: "Circular orbit fit, K1 = 216 km/s"
      color: '#2563eb'
      style: line
      points:
      - [0.000, -51.0]
      - [0.025, -84.2]
      - [0.050, -115.9]
      - [0.075, -145.4]
      - [0.100, -171.8]
      - [0.125, -194.7]
      - [0.150, -213.4]
      - [0.175, -227.4]
      - [0.200, -236.5]
      - [0.225, -240.3]
      - [0.250, -238.8]
      - [0.275, -232.1]
      - [0.300, -220.2]
      - [0.325, -203.6]
      - [0.350, -182.5]
      - [0.375, -157.6]
      - [0.400, -129.3]
      - [0.425, -98.5]
      - [0.450, -65.9]
      - [0.475, -32.3]
      - [0.500, 1.5]
      - [0.525, 34.7]
      - [0.550, 66.4]
      - [0.575, 95.9]
      - [0.600, 122.4]
      - [0.625, 145.2]
      - [0.650, 163.9]
      - [0.675, 178.0]
      - [0.700, 187.0]
      - [0.725, 190.8]
      - [0.750, 189.4]
      - [0.775, 182.6]
      - [0.800, 170.8]
      - [0.825, 154.1]
      - [0.850, 133.0]
      - [0.875, 108.1]
      - [0.900, 79.8]
      - [0.925, 49.0]
      - [0.950, 16.4]
      - [0.975, -17.2]
      - [1.000, -51.0]

reproduce:
  command: "cd findings/code/asas-j091029-4855-single-lined-dark-companion && sh fetch_odd.sh && python3 odd_mass.py && python3 odd_sb2.py"
  files:
    - path: findings/code/asas-j091029-4855-single-lined-dark-companion/README.md
      label: "What each file is and the order to run them"
    - path: findings/code/asas-j091029-4855-single-lined-dark-companion/key-numbers.json
      label: "Every number quoted in this entry"
    - path: findings/code/asas-j091029-4855-single-lined-dark-companion/gaia_epoch_rv.csv
      label: "Gaia DR4 epoch radial velocities with orbital phase"
    - path: findings/code/asas-j091029-4855-single-lined-dark-companion/gaia_epoch_photometry.csv
      label: "Gaia DR4 epoch photometry (G, BP, RP)"
    - path: findings/code/asas-j091029-4855-single-lined-dark-companion/tess_folded.csv
      label: "TESS QLP light curves folded on the period, four epochs 2019-2025"
    - path: findings/code/asas-j091029-4855-single-lined-dark-companion/odd_mass.py
      label: "Period, radial-velocity orbit and mass function"
    - path: findings/code/asas-j091029-4855-single-lined-dark-companion/odd_sb2.py
      label: "Search for a second line system in the RVS epoch spectra, with injections"
    - path: findings/code/asas-j091029-4855-single-lined-dark-companion/roche.py
      label: "Roche-geometry light-curve model (home-made, not validated against a standard code)"
    - path: findings/code/asas-j091029-4855-single-lined-dark-companion/odd_lc2.py
      label: "Light-curve fits: dark companion versus red dwarf"
    - path: findings/code/asas-j091029-4855-single-lined-dark-companion/PREREG.md
      label: "Pre-registered search that found the star, deviations, and the full follow-up record"
  repo: null
  data_inputs: "Gaia DR4 gaia_source (parallax > 5 mas, G < 18) and DataLink epoch products; TESS QLP light curves at MAST; 2MASS and AllWISE at IRSA"

credit:
  observed_by: "ESA Gaia mission (DPAC); NASA TESS (QLP light curves, Huang et al.); 2MASS; WISE; SkyMapper; SRG/eROSITA"
  measured_by: "Gaia DPAC (epoch radial velocities, photometry and RVS spectra, DR4); MIT Quick-Look Pipeline (TESS photometry)"
  found_by: "GoodBadBitcoin (@GoodBadBitcoin), analysis carried out with Claude (Anthropic)"

data:
  survey: "Gaia; TESS; 2MASS; AllWISE"
  release: "Gaia DR4 (gaia_source, epoch photometry, epoch RVS parameters and spectra via DataLink); TESS QLP sectors 8, 9, 35, 36, 62, 63, 89, 90"
  usage_rules: "Gaia data are public (ESA/Gaia/DPAC acknowledgement). TESS QLP light curves are public at MAST. 2MASS and AllWISE are public at IRSA."

known_check:
  date: "2026-12-18"
  sources:
    - "SIMBAD (Harvard mirror): UCAC4 206-028129, type EB*, 2 references (Mowlavi et al. 2023, Gaia DR3 eclipsing-binary candidates; Green et al. 2023)"
    - "VizieR, all catalogues within 5 arcsec (188 tables); read: VSX, ASAS, ASAS-SN, Green et al. 2023, Ranaivomanana et al. 2025, Kleftogiannis et al. 2025, eRASS1, eRASS:3, Swift LSXPS"
    - "Full text of Green et al. 2023 (arXiv:2211.06194) and Ranaivomanana et al. 2025 (arXiv:2510.23776)"
    - "Gaia DR4 nss_two_body_orbit, rvs_two_body_orbit, vari_compact_companion and other nss/vari tables: no row for this source"
    - "arXiv API, OpenAlex full-text search and Zenodo search for six identifiers: no hit (the Zenodo control query also returned nothing, so that path is not validated)"
    - "Skydex main at 2026-12-18: no file contains any of the identifiers"
  result: "Known variable, catalogued as a contact binary (ASAS-SN EW; Green et al. 2023 give a 96 % contact probability from light-curve shape) and listed by Ranaivomanana et al. 2025 in a light-curve cluster dominated by cataclysmic variables. No published radial velocities, spectroscopy or companion mass found."

reported_to: "not yet"
---

## Plain-language summary
Catalogues list this star, 435 light-years away, as a contact binary: two ordinary stars touching each other. Gaia's individual velocity measurements show only one star, swinging at 216 km/s every 8.1 hours around a partner that contributes no detectable light.

## Introduction
ASAS J091029-4855.5 (G = 12.34) is classified EW by ASAS-SN, and Green et al. (2023) assign it a 96 % contact-binary probability from its TESS light-curve shape. It lies 1.3 mag below the main sequence, which contact binaries do not, and that is how a search for stars much fainter than their co-moving wide companions flagged it.

## Methods
I fitted a circular orbit to the 42 valid Gaia DR4 epoch radial velocities at the photometric period, and searched the 43 epoch RVS spectra for a second line system by iterative two-component disentangling, with injected companions as the control. I then fitted Gaia G, BP, RP and TESS light curves (96 phase points) with a Roche model for two cases: a dark companion, and a main-sequence companion whose mass is fixed by the orbit. A colour test (Gaia, 2MASS) limits any hidden main-sequence star.

## Results
The velocities follow one sinusoid: K1 = 216 ± 7 km/s, systemic -25 ± 4 km/s, f(M) = 0.35 M☉ (0.32-0.39). The visible star is behind its partner at the deeper minimum. A second line system is not detected (relative strength -0.07 to -0.03); an injected companion with 10 % of the light is recovered at +0.08 to +0.15. Gaia and TESS minima stay within 0.028 in phase over 8,562 cycles.

| Model | χ² (96 points) |
|---|---|
| Dark companion | 132 |
| Red dwarf, colours and masses allowed | ≥ 2230 |
| Red dwarf, any masses | 176 (needs M1 ≤ 0.07 M☉) |

Dark-companion fits consistent with the observed brightness give M1 = 0.11-0.53 M☉, M2 = 0.56-1.07 M☉, R1 = 0.44-0.77 R☉, i = 65-90°, Roche filling 0.90-1.00. A main-sequence companion of 0.66 M☉ or more is excluded by the colours. The M dwarf Gaia DR4 5326018901724190592, 88 arcsec away, shares parallax, proper motion and velocity (-29.5 ± 0.9 km/s).

## Discussion
The companion is a white dwarf candidate, not a detected one: there is no ultraviolet photometry, and a neutron star needs the top of the mass range. The Roche model is home-made (blackbody, no spots, no irradiation), was not checked against a standard code, and neither model reaches χ² ≈ 96; the light curve changes between years, so spots are present. The X-ray luminosity (~2.4e+29 erg/s) is at coronal level and does not discriminate. The decisive tests are one ultraviolet measurement and a few ground-based spectra to confirm the single-lined orbit and measure the rotational broadening.

## Corrections
None.
