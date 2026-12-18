"""Builds the Skydex draft (entry + code bundle) from the analysis outputs. Every number in the entry comes from here."""
import io, contextlib, json, os, shutil, re, numpy as np
ID="asas-j091029-4855-single-lined-dark-companion"; OUT="skydex_draft/findings"; CODE=f"{OUT}/code/{ID}"
shutil.rmtree("skydex_draft",ignore_errors=True); os.makedirs(CODE+"/logs")
ns={}
with contextlib.redirect_stdout(io.StringIO()): exec(open("odd_mass.py").read(),ns)
K,g0,fm=ns["K"],ns["c"][0],ns["fm"]; bs,fb=ns["bs"],ns["fb"]; f,T0=ns["f"],ns["T0"]; rv=ns["rv"]; c=ns["c"]
eph=json.load(open("odd/ephem.json")); lc=open("odd/logs/odd_lc2.log").read(); sb=open("odd/logs/odd_sb2.log").read()
def rng(name,block): m=re.search(r"  %s: ([\d.]+) to ([\d.]+)"%name,block); return float(m.group(1)),float(m.group(2))
blk=lc.split("...and with predicted brightness")[1]
M1,M2,R1,inc,fill=[rng(n,blk) for n in("M1","M2","R1","inclination","fill")]
dark=float(re.search(r"DARK: best chi2 (\d+\.\d)",lc).group(1)); mdall=float(re.search(r"best overall:\n\s*([\d.]+)",lc).group(1)); mdok=float(re.search(r"M1>=0.13\): \d+\n\s*([\d.]+)",lc).group(1))
real=[float(x) for x in re.findall(r"np\.float64\((-?[\d.]+)\)",sb.split("real data):")[1].split("\n")[0])]
inj10=[float(x) for l in sb.split("\n") if "light 10%" in l for x in re.findall(r"np\.float64\((-?[\d.]+)\)",l)]
key={"period_d":0.3383382,"T0_bjd_tcb":eph["gaia_T0_bjd"],"K1_kms":round(K,1),"K1_err":round(float(bs[:,0].std()),1),"gamma_kms":round(g0,1),"gamma_err":round(float(bs[:,1].std()),1),
 "mass_function_msun":round(fm,3),"mass_function_16_84":[round(float(x),3) for x in np.percentile(fb,[16,84])],"n_rv_valid":int(sum(1 for r in rv if r[5])),"n_rv_all":len(rv),
 "second_line_strength_real_range":[min(real),max(real)],"second_line_strength_injected_10pct_range":[min(inj10),max(inj10)],
 "lc_chi2_dark":dark,"lc_chi2_red_dwarf_allowed":mdok,"lc_chi2_red_dwarf_any":mdall,"lc_points":96,
 "dark_model_ranges":{"M1_msun":M1,"M2_msun":M2,"R1_rsun":R1,"incl_deg":inc,"roche_fill":fill},
 "tess_minus_gaia_phase":{k[5:]:round(v["O-C_phase"],3) for k,v in eph.items() if k.startswith("tess_")},
 "star":{"gaia_dr4":"5326021891021427840","ra":137.61935,"dec":-48.92356,"G":12.339,"bp_rp":0.948,"parallax_mas":7.4918,"parallax_err":0.0052,"MG":6.71,"ms_offset_mag":1.32},
 "wide_companion":{"gaia_dr4":"5326018901724190592","sep_arcsec":88.1,"sep_au":round(88.1/7.4918*1000,-2),"rv_kms":-29.5,"rv_err":0.9,"G":13.61,"bp_rp":1.81},
 "xray":{"erass3_flux_cgs":1.145e-13,"Lx_erg_s":round(1.145e-13*4*np.pi*(1000/7.4918*3.0857e18)**2,-27)}}
json.dump(key,open(CODE+"/key-numbers.json","w"),indent=1)
# data tables
with open(CODE+"/gaia_epoch_rv.csv","w",newline="\n") as fh:
    fh.write("obs_time_bjd_tcb,phase,rv_kms,rv_err_kms,valid\n")
    for r in sorted(rv,key=lambda r:r[0]): fh.write("%.6f,%.4f,%.2f,%.2f,%d\n"%(r[0]+2455197.5,((r[0]-T0)*f)%1,r[1],r[2],r[5]))
import vot
with open(CODE+"/gaia_epoch_photometry.csv","w",newline="\n") as fh:
    fh.write("g_time_bjd_tcb,g_mag,bp_mag,rp_mag\n")
    for r in vot.read("odd/EPOCH_PHOTOMETRY.out"):
        if r["g_mag"] is not None: fh.write("%.6f,%.4f,%s,%s\n"%(r["g_obs_time"]+2455197.5,r["g_mag"],"" if r["bp_mag"] is None else "%.4f"%r["bp_mag"],"" if r["rp_mag"] is None else "%.4f"%r["rp_mag"]))
with open(CODE+"/tess_folded.csv","w",newline="\n") as fh:
    fh.write("phase,flux_2019,flux_2021,flux_2023,flux_2025\n"); F=[np.load("odd/tess_fold_%d.npy"%s) for s in(8,35,62,89)]
    for k in range(50): fh.write("%.2f,"%(k/50)+",".join("%.4f"%x[k] for x in F)+"\n")
for fn in["odd_fit.py","odd_mass.py","odd_sb2.py","odd_sed.py","odd_lc.py","odd_lc2.py","odd_ephem.py","tess.py","roche.py","vot.py","fitsbt.py","vz.py","memguard.py","gen_draft.py",
          "twins.py","vet.py","vet2.py","late.py","fetch.sh","fetch_rest.sh","tap_async.py","PREREG.md"]: shutil.copy(fn,CODE)
shutil.copy("odd/fetch_odd.sh",CODE); shutil.copy("odd/prior/prior_check.txt",CODE+"/logs"); shutil.copy("odd/lc_fit.json",CODE)
for fn in os.listdir("odd/logs"): shutil.copy("odd/logs/"+fn,CODE+"/logs")
for fn in("twins.log","vet.log","vet2.log","late.log"): shutil.copy(fn,CODE+"/logs")
open(CODE+"/README.md","w",newline="\n").write(f"""# {ID}

All inputs are public. Python 3 with numpy only.

**The binary (this entry)**
1. `sh fetch_odd.sh` downloads Gaia DR4 epoch photometry, epoch radial velocities and epoch RVS spectra for
   Gaia DR4 5326021891021427840, and eight TESS QLP light curves, into `./odd`.
2. `python3 odd_mass.py` period, radial-velocity orbit, mass function (`logs/odd_mass.log`).
3. `python3 odd_sb2.py` search for a second set of lines, with injected test signals (`logs/odd_sb2.log`).
4. `python3 tess.py` then `python3 odd_ephem.py` TESS folds and the Gaia-TESS timing check.
5. `python3 odd_lc.py` then `python3 odd_lc2.py` light-curve fits with `roche.py` (dark companion vs red dwarf).
6. `python3 gen_draft.py` rebuilds `key-numbers.json` and the data tables from those outputs.

**How it was found**
`fetch.sh` + `fetch_rest.sh` download 1,546,901 Gaia DR4 stars within 200 pc; `twins.py` runs a pre-registered search
for stars much fainter than a co-moving wide companion predicts (rules, a flaw found afterwards, and results in
`PREREG.md`); `vet.py`, `vet2.py`, `late.py` vet the 571 hits (they need 2MASS and AllWISE via IRSA TAP).
`odd_sed.py` (colour test for a hidden normal star) reuses that sample, so it needs step "How it was found" first.

**Files**: `gaia_epoch_rv.csv`, `gaia_epoch_photometry.csv`, `tess_folded.csv`, `key-numbers.json`, `lc_fit.json`, `logs/`.

**Known limits**: `roche.py` is a home-made Roche model (blackbody, linear limb darkening, no spots, no irradiation) and
has not been compared with PHOEBE or a similar code. `memguard.py` only limits memory on Windows.
""")
# plot series
pts=[r for r in sorted(rv,key=lambda r:((r[0]-T0)*f)%1) if r[5]]
ser="\n".join("      - [%.4f, %.1f, %.1f]"%(((r[0]-T0)*f)%1,r[1],r[2]) for r in pts)
ph=np.linspace(0,1,41); mod="\n".join("      - [%.3f, %.1f]"%(p,c[0]+c[1]*np.cos(2*np.pi*p)+c[2]*np.sin(2*np.pi*p)) for p in ph)
k=key; mf=k["mass_function_16_84"]; tm=k["tess_minus_gaia_phase"]
fmtr=lambda a:"%.2f-%.2f"%a
md=f"""---
id: {ID}
name: ASAS J091029-4855.5
short_description: "Star catalogued as a contact binary is one stretched star whipped around by an unseen partner every 8 hours"
claim: "Gaia DR4 epoch radial velocities show that ASAS J091029-4855.5 (P = 0.33834 d, catalogued as an EW contact binary) is single-lined with K1 = {K:.0f} ± {k['K1_err']:.0f} km/s, f(M) = {fm:.2f} M☉, and no second line system; light-curve fits favour a near-Roche-filling low-mass star with a dark {M2[0]:.2f}-{M2[1]:.2f} M☉ companion (white dwarf candidate) over a main-sequence companion."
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
    value: "P 0.3383382 d · K1 {K:.0f} ± {k['K1_err']:.0f} km/s"
    dim: "{k['n_rv_valid']} Gaia DR4 epoch velocities · circular fit"
  - label: mass function
    value: "{fm:.2f} M☉"
    dim: "{mf[0]:.2f}-{mf[1]:.2f} · minimum mass of the unseen star"
  - label: second star's lines
    value: "not detected"
    dim: "injected 10 % of the light is recovered"
  - label: companion (model)
    value: "{fmtr(M2)} M☉, dark"
    dim: "home-made Roche model · not validated"
  - label: third star
    value: "M dwarf at 88 arcsec (~{k['wide_companion']['sep_au']:.0f} au)"
    dim: "RV -29.5 ± 0.9 vs systemic {g0:.0f} ± {k['gamma_err']:.0f} km/s"

viewer_data:
  export_pill: "P = 8.12 h · K1 = {K:.0f} km/s · f(M) = {fm:.2f} M☉ · single-lined"
  plot:
    mode: phase
    x_label: "Orbital phase (0 = deeper light minimum, visible star behind)"
    y_label: "Radial velocity (km/s)"
    y_ref: {g0:.1f}
    series:
    - label: "Gaia DR4 epoch radial velocities ({k['n_rv_valid']} valid transits)"
      color: '#dc2626'
      style: points
      points:
{ser}
    - label: "Circular orbit fit, K1 = {K:.0f} km/s"
      color: '#2563eb'
      style: line
      points:
{mod}

reproduce:
  command: "cd findings/code/{ID} && sh fetch_odd.sh && python3 odd_mass.py && python3 odd_sb2.py"
  files:
    - path: findings/code/{ID}/README.md
      label: "What each file is and the order to run them"
    - path: findings/code/{ID}/key-numbers.json
      label: "Every number quoted in this entry"
    - path: findings/code/{ID}/gaia_epoch_rv.csv
      label: "Gaia DR4 epoch radial velocities with orbital phase"
    - path: findings/code/{ID}/gaia_epoch_photometry.csv
      label: "Gaia DR4 epoch photometry (G, BP, RP)"
    - path: findings/code/{ID}/tess_folded.csv
      label: "TESS QLP light curves folded on the period, four epochs 2019-2025"
    - path: findings/code/{ID}/odd_mass.py
      label: "Period, radial-velocity orbit and mass function"
    - path: findings/code/{ID}/odd_sb2.py
      label: "Search for a second line system in the RVS epoch spectra, with injections"
    - path: findings/code/{ID}/roche.py
      label: "Roche-geometry light-curve model (home-made, not validated against a standard code)"
    - path: findings/code/{ID}/odd_lc2.py
      label: "Light-curve fits: dark companion versus red dwarf"
    - path: findings/code/{ID}/PREREG.md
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
Catalogues list this star, 435 light-years away, as a contact binary: two ordinary stars touching each other. Gaia's individual velocity measurements show only one star, swinging at {K:.0f} km/s every 8.1 hours around a partner that contributes no detectable light.

## Introduction
ASAS J091029-4855.5 (G = 12.34) is classified EW by ASAS-SN, and Green et al. (2023) assign it a 96 % contact-binary probability from its TESS light-curve shape. It lies {k['star']['ms_offset_mag']:.1f} mag below the main sequence, which contact binaries do not, and that is how a search for stars much fainter than their co-moving wide companions flagged it.

## Methods
I fitted a circular orbit to the {k['n_rv_valid']} valid Gaia DR4 epoch radial velocities at the photometric period, and searched the 43 epoch RVS spectra for a second line system by iterative two-component disentangling, with injected companions as the control. I then fitted Gaia G, BP, RP and TESS light curves ({k['lc_points']} phase points) with a Roche model for two cases: a dark companion, and a main-sequence companion whose mass is fixed by the orbit. A colour test (Gaia, 2MASS) limits any hidden main-sequence star.

## Results
The velocities follow one sinusoid: K1 = {K:.0f} ± {k['K1_err']:.0f} km/s, systemic {g0:.0f} ± {k['gamma_err']:.0f} km/s, f(M) = {fm:.2f} M☉ ({mf[0]:.2f}-{mf[1]:.2f}). The visible star is behind its partner at the deeper minimum. A second line system is not detected (relative strength {min(real):+.2f} to {max(real):+.2f}); an injected companion with 10 % of the light is recovered at {min(inj10):+.2f} to {max(inj10):+.2f}. Gaia and TESS minima stay within {max(abs(v) for v in tm.values()):.3f} in phase over 8,562 cycles.

| Model | χ² ({k['lc_points']} points) |
|---|---|
| Dark companion | {dark:.0f} |
| Red dwarf, colours and masses allowed | ≥ {mdok:.0f} |
| Red dwarf, any masses | {mdall:.0f} (needs M1 ≤ 0.07 M☉) |

Dark-companion fits consistent with the observed brightness give M1 = {fmtr(M1)} M☉, M2 = {fmtr(M2)} M☉, R1 = {fmtr(R1)} R☉, i = {inc[0]:.0f}-{inc[1]:.0f}°, Roche filling {fmtr(fill)}. A main-sequence companion of 0.66 M☉ or more is excluded by the colours. The M dwarf Gaia DR4 5326018901724190592, 88 arcsec away, shares parallax, proper motion and velocity (-29.5 ± 0.9 km/s).

## Discussion
The companion is a white dwarf candidate, not a detected one: there is no ultraviolet photometry, and a neutron star needs the top of the mass range. The Roche model is home-made (blackbody, no spots, no irradiation), was not checked against a standard code, and neither model reaches χ² ≈ {k['lc_points']}; the light curve changes between years, so spots are present. The X-ray luminosity (~{k['xray']['Lx_erg_s']:.1e} erg/s) is at coronal level and does not discriminate. The decisive tests are one ultraviolet measurement and a few ground-based spectra to confirm the single-lined orbit and measure the rotational broadening.

## Corrections
None.
"""
open(f"{OUT}/{ID}.md","w",encoding="utf8",newline="\n").write(md)
body=md.split("\n---\n",1)[1]; print("body words",len(body.split())); print(json.dumps(key,indent=0)[:1500])
