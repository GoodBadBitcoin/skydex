# Grey-dimmed star in a wide binary (rules frozen 2026-12-17, before any star-level data was downloaded)
Idea: a star behind a grey, light-blocking structure keeps its colour but is too faint for it. A wide companion fixes
distance, age and chemistry, so it removes the two main false positives of single-star searches (wrong parallax,
metal-poor stars). No infrared is used for selection, so the test does not depend on the waste-heat temperature.
Prior work: Zackrisson+ 2018 (arXiv:1804.08351) single stars, parallax vs spectrophotometric distance. No wide-binary
version found on 2026-12-17 (Skydex text search, two web searches; search summaries only).

Data: gaiadr4.gaia_source, parallax>5, parallax_over_error>20, G<18, bp_rp not null.
PAIRS: projected separation <= 20,000 au and >= 5 arcsec; parallaxes agree within 3 sigma; proper-motion difference
<= 0.44 mas/yr * plx^1.5 * theta^-0.5 + 2 sigma; each star in at most 2 pairs (drops clusters).
RIDGE: running median MG(bp_rp) of stars with parallax>10, ruwe<1.2, main-sequence region, iterated.
offset d = MG - ridge(bp_rp); positive = too faint. D = d(star) - d(companion).
WHITE DWARFS removed: MG > 3.25*bp_rp + 9.63 (star and companion).
CANDIDATE: star colour 0.6-3.0, companion colour 0.4-3.5 and |d(companion)| < 1.5; d(star) >= 0.75 and D >= 0.75
(half the light blocked or more); D > 5 sigma (photon errors, colour error times ridge slope, parallax error, plus
0.15 mag floor); BP/RP flux excess within 4 robust sigma of normal for its colour and magnitude.
ruwe is recorded, not cut.
CONTROLS: (1) injection: dim random pair members by 50-99 % and measure recovery; (2) chance pairs: shift one copy
of the catalogue by 1 degree in declination and count pairs and candidates.
VETTING of candidates: 2MASS J,H,Ks (same colour story?), reddening (red dust is not grey), white dwarf + M dwarf blends
(GALEX, odd colours), literature, then WISE excess. A candidate survives only if all ordinary explanations fail.

## Deviations and notes (dated)
- 2026-12-17: download sliced by source_id instead of parallax (archive 60 s limit). Selection unchanged.
- 2026-12-17 result of frozen search: 41,479 pairs, 56,893 testable star+companion with clean photometry, 578 raw candidates
  (twins.log). Chance-pair control: 0. Vetting tests below were designed AFTER seeing this list.
- Vetting V1 glare: companion (or any other Gaia star in the sample) brighter by dG within sep -> suspect if sep < 10 arcsec and dG > 2.
- V2 colour consistency: a grey screen leaves G-Ks and J-Ks as bp_rp predicts; WD+M blends and contaminated BP/RP do not.
- FLAW found in vetting: the frozen rule assumed low metallicity shifts both stars equally. It shifts M dwarfs far more than
  FGK companions, so metal-poor pairs pass. V3 (post hoc): recompute the offset from G-Ks (G is profile-fit, less
  glare-prone than BP/RP) and compare J-Ks at that G-Ks with normal stars; metal-poor M dwarfs are blue in J-Ks, a grey
  screen changes neither colour.

## Result (2026-12-17; vet.log, vet2.log, late.log)
- 571 unique candidate stars. 313 testable with 2MASS: 120 fall below 0.75 mag once G-Ks is used, 190 stay above,
  3 in neither count (no reference value). Of the 190: 45 have disagreeing colours (blend/glare), 50 are metal-poor or fast,
  95 are mild (offset <= 1.46 mag), normal-coloured, NOT individually explained, at the faint edge of the ordinary spread.
- 258 not testable with 2MASS, 240 of them close to a much brighter star: no verdict on those.
- No star is strongly dimmed with normal colours and a normal companion: no Dyson candidate.
- Standout 4700673415768572672: JHK of a late M dwarf (MK 9.17, H-K 0.37) plus extra blue light; not grey dimming.
## Side find: Gaia DR4 5326021891021427840 = ASAS J091029-4855.5 (TIC 355664290), scripts odd_fit.py, odd_mass.py, odd_sb2.py
- G 12.34, 133 pc, MG 6.7; P 0.338338 d (known, ASAS-SN class EW; ASAS DSCT at half period). eRASS1 X-ray source 2.9" away.
- Gaia epoch RVs (42 valid): K 216+-7, gamma -25+-4 km/s (wide companion 5326018901724190592: -29.5). Mass function 0.35 (0.32-0.39).
- No second line set: real data -0.03 to -0.07 of the primary's strength; injected 10 % light recovered at +0.08 to +0.15.
- So the EW (contact) class looks wrong: one luminous star, unseen companion about 0.6-1.1 Msun (M1 0.15-0.7, i 60-90).
  Large ellipsoidal-like variation + small radius suggest a stripped ~0.2-0.3 Msun star near its Roche lobe + white dwarf
  (evolved CV / pre-ELM, cf. El-Badry+ 2021 arXiv:2108.04255). INFERENCE, not shown: no light-curve model, no SED fit, no UV.
- Novelty only partly checked: not in Skydex by Gaia id; two web searches empty; SIMBAD was down.

## Follow-up of ASAS J091029-4855.5 (2026-12-18; odd_sed.py, tess.py, roche.py, odd_lc.py, odd_lc2.py, vz.py)
- Literature: SIMBAD (Harvard mirror) "UCAC4 206-028129", EB*, 2 references. Listed in Ranaivomanana+ 2025 (A&A 704, A70,
  MS-WD valley, t-SNE cluster "CVs", half period), Green+ 2023 (MNRAS 522, 29, TESS ellipsoidal candidate, score 0.91),
  Kleftogiannis+ 2025 (contact-binary O'Connell list), ASAS-SN EW, ASAS DSCT. X-ray: 3eRASS J091028.7-485525
  (1.1e-13 erg/cm2/s -> ~2.4e29 erg/s, Lx/Lbol ~3e-4, coronal level), Swift LSXPS J091029.2-485526. No dynamical mass found
  in any of these tables. Full texts NOT read.
- TESS (QLP, 8 sectors 2019-2025): P 0.3383382 d, smooth minima, no flat or sharp eclipse features; depths and the higher
  maximum change between years (spots).
- Colours (odd_sed.py): normal dwarf companion >= 0.66 Msun excluded; 0.47-0.55 Msun fits as well as or better than a single star.
- Light curves G, BP, RP, TESS, 96 points (own Roche model, blackbody, no spots, NOT validated against PHOEBE or similar):
  dark companion chi2 132; red dwarf with M2 <= 0.62 and M1 >= 0.13: chi2 >= 2230 (eclipses too deep); best red dwarf of any
  kind 176, needs M1 <= 0.07. Dark model alone gives the observed reddening at the deep minimum (+0.062 vs +0.066 mag).
- Dark-model ranges (chi2 within 9 of best, brightness within 0.35 mag): M1 0.11-0.53, M2 0.56-1.07 Msun, R1 0.44-0.77 Rsun,
  i 65-90 deg, Roche filling 0.90-1.00.
- UV: no GALEX/UVOT/XMM-OM coverage. SkyMapper u 14.28, v 13.81, g 12.71: no obvious blue excess (not quantified).
- Papers read in full via fetch agents 2026-12-18 (arXiv HTML): Ranaivomanana+ 2025 (arXiv:2510.23776) does not name the star;
  "CVs" is a t-SNE cluster label by dominant known type, no spectroscopy or masses for any source. Green+ 2023
  (arXiv:2211.06194) does not name it; its P(contact) = 0.958 for this star is a light-curve-shape probability (Eq. 17);
  the star is NOT among its 107 NRES spectroscopic targets (all 107 TIC ids read). So no published RV or companion mass found.
  Not checked: the 2 SIMBAD references (SIMBAD TAP busy), ADS full-text search.
