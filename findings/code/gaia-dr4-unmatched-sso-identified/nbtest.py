import nb, numpy as np, urllib.request, urllib.parse, sys
def vec(cmd, jds):
    p = {'format': 'text', 'COMMAND': "'%s'" % cmd, 'OBJ_DATA': "'NO'", 'MAKE_EPHEM': "'YES'", 'EPHEM_TYPE': "'VECTORS'", 'CENTER': "'500@0'", 'REF_PLANE': "'FRAME'", 'VEC_TABLE': "'2'", 'OUT_UNITS': "'AU-D'", 'CSV_FORMAT': "'YES'", 'VEC_CORR': "'NONE'", 'TLIST': "'" + ' '.join('%.1f' % j for j in jds) + "'"}
    t = urllib.request.urlopen('https://ssd.jpl.nasa.gov/api/horizons.api?' + urllib.parse.urlencode(p), timeout=120).read().decode()
    if '$$SOE' not in t: print(t[-800:]); sys.exit(1)
    return np.array([[float(x) for x in l.split(',')[2:8]] for l in t.split('$$SOE')[1].split('$$EOE')[0].strip().splitlines()])
jd = [2457850.5, 2458000.5, 2458015.5, 2458150.5]
for name in ('433;', '10000;'):
    a = vec(name, jd); R, V = nb.propagate(a[1:2], jd[1], jd)
    for t, r, x in zip(jd, R[0], a): print(name, t - jd[1], 'd  error %.1f km' % (np.linalg.norm(r - x[:3])*1.496e8))
