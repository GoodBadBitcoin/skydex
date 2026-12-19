import numpy as np, urllib.request, urllib.parse
def vec(cmd, jds):
    """Barycentric state vectors from JPL Horizons at sorted JD TDB list."""
    p = {'format': 'text', 'COMMAND': "'%s'" % cmd, 'OBJ_DATA': "'NO'", 'MAKE_EPHEM': "'YES'", 'EPHEM_TYPE': "'VECTORS'", 'CENTER': "'500@0'", 'REF_PLANE': "'FRAME'", 'VEC_TABLE': "'2'", 'OUT_UNITS': "'AU-D'", 'CSV_FORMAT': "'YES'", 'VEC_CORR': "'NONE'", 'TLIST': "'" + ' '.join('%.6f' % j for j in sorted(jds)) + "'"}
    t = urllib.request.urlopen('https://ssd.jpl.nasa.gov/api/horizons.api?' + urllib.parse.urlencode(p), timeout=120).read().decode()
    if '$$SOE' not in t: raise RuntimeError(t[-600:])
    return np.array([[float(x) for x in l.split(',')[2:8]] for l in t.split('$$SOE')[1].split('$$EOE')[0].strip().splitlines()])
