"""Builds the MPC identification draft, the tracklet line file and the tables for the Skydex update from linkages.json."""
import json, gzip, os, sys
L = json.load(open('linkages.json'))
want = {(k['trk'], k['code']) for o in L for k in o['kept']}
lines = {}
with gzip.open(sys.argv[1] if len(sys.argv) > 1 else 'itf_download_1218/itf.txt.gz', 'rt', encoding='latin-1') as f:
    for ln in f:
        key = (ln[5:12].strip(), ln[77:80])
        if key in want: lines.setdefault(key, []).append(ln.rstrip('\n'))
def cal(jd):
    z = int(jd + 0.5); a = int((z - 1867216.25)/36524.25); A = z + 1 + a - a//4; B = A + 1524
    C = int((B - 122.1)/365.25); D = int(365.25*C); E = int((B - D)/30.6001)
    d = B - D - int(30.6001*E); m = E - 1 if E < 14 else E - 13; y = C - 4716 if m > 2 else C - 4715
    return y, m, d
os.makedirs('mpc_draft', exist_ok=True)
out = open('mpc_draft/itf_tracklets_multiyear.txt', 'w', newline='\n')
links = {}; rows = []; t2 = []
for o in L:
    ks = sorted(o['kept'], key=lambda k: k['jd'])
    nights = sorted({int(k['jd'] + 0.5) for k in ks})
    apps = [[nights[0]]]
    for n in nights[1:]:
        if n - apps[-1][-1] > 237: apps.append([n])
        else: apps[-1].append(n)
    s = [len(a) for a in apps]; no = len(s)
    ok = (no == 2 and max(s) >= 3 and min(s) >= 2) or (no in (3, 4) and max(s) >= 3) or (no >= 5 and (max(s) >= 3 or sum(x >= 2 for x in s) >= 2))
    for k in ks:
        got = lines.get((k['trk'], k['code']), [])
        assert len(got) == k['n'], (k['trk'], len(got), k['n'])
        for ln in got: out.write(ln + '\n')
        y, m, d = cal(k['jd'])
        t2.append(f"| {' + '.join(o['bundles'])} | {k['trk']} | {k['code']} | {y}-{m:02d}-{d:02d} | {k['n']} | {k['mag']:.1f} | {k['rms_arcsec']:.2f} |")
    nobs = sum(k['n'] for k in ks)
    rows.append(f"| {' + '.join(o['bundles'])} | {len(ks)} | {nobs} | {len(nights)} | {'+'.join(map(str, s))} | {o['span_years']:.1f} | {o['ground_rms_arcsec']:.2f} | {o['gaia_chi2_alone']:.1f} / {o['gaia_chi2_joint']:.1f} ({2*o['n_gaia_ccd']}) | {o['a']:.4f} | {o['e']:.4f} | {o['i']:.3f} | {o['node']:.3f} | {o['argperi']:.3f} | {'yes' if ok else 'no'} |")
    if ok:
        links[f"link_{len(links)}"] = {"trksubs": [[k['trk'], "%04d%02d%02d" % cal(k['jd']), k['code']] for k in ks]}
out.close()
json.dump({"header": {"name": "FILL IN: your name as it should appear, e.g. J. Doe", "email": "FILL IN: your email",
                      "comment": "ITF-to-ITF linkage found by propagating an orbit fitted to Gaia DR4 astrometry of an unmatched object. REPLY_EMAIL"},
           "links": links}, open('mpc_draft/newids.json', 'w'), indent=2)
open('mpc_draft/tables.md', 'w', newline='\n').write(
"| Gaia bundles | Tracklets | Ground obs. | Nights | Nights per apparition | Ground span (yr) | Ground rms (arcsec) | Gaia chi2 alone / joint (N) | a (au) | e | i (deg) | node (deg) | arg. peri. (deg) | Meets MPC night rule |\n|" + "---|"*14 + "\n" + "\n".join(rows) +
"\n\n| Gaia bundles | Tracklet | Obs. code | Date (UTC) | Obs. | Mag | rms (arcsec) |\n|---|---|---|---|---|---|---|\n" + "\n".join(t2) + "\n")
print(open('mpc_draft/tables.md').read()); print(open('mpc_draft/newids.json').read()); print(sum(1 for _ in open('mpc_draft/itf_tracklets_multiyear.txt')))
