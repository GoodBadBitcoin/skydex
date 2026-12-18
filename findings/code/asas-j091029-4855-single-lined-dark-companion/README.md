# asas-j091029-4855-single-lined-dark-companion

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
