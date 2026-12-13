"""Query JPL sb_ident for one Gaia onboard detection. Usage: python -I ident.py epoch ra dec x y z vx vy vz [halfwidth_deg]"""
import sys, json, urllib.request, urllib.parse
AU = 149597870.7
def hms(ra):
    h = ra / 15.0; hh = int(h); m = (h - hh) * 60; mm = int(m); s = (m - mm) * 60
    return f"{hh:02d}-{mm:02d}-{s:05.2f}"
def dms(dec):
    sg = 'M' if dec < 0 else ''; d = abs(dec); dd = int(d); m = (d - dd) * 60; mm = int(m); s = (m - mm) * 60
    return f"{sg}{dd:02d}-{mm:02d}-{s:04.1f}"
def ident(epoch, ra, dec, pos, vel, hw=0.05, two_pass=True):
    # Gaia epoch: TCB days since J2010.0 (JD 2455197.5). TCB-UTC difference (~90 s) ignored here: identification only.
    jd = 2455197.5 + epoch
    xobs = ",".join(f"{v*AU:.3f}" for v in pos) + "," + ",".join(f"{v*AU/86400.0:.6f}" for v in vel)
    p = {"obs-time": f"{jd:.6f}", "xobs": xobs, "fov-ra-center": hms(ra), "fov-dec-center": dms(dec),
         "fov-ra-hwidth": hw, "fov-dec-hwidth": hw, "two-pass": "true" if two_pass else "false", "mag-required": "false"}
    url = "https://ssd-api.jpl.nasa.gov/sb_ident.api?" + urllib.parse.urlencode(p)
    req = urllib.request.Request(url, headers={"User-Agent": "python-urllib"})
    with urllib.request.urlopen(req, timeout=400) as r:
        return json.load(r)
if __name__ == "__main__":
    a = [float(x) for x in sys.argv[1:10]]
    hw = float(sys.argv[10]) if len(sys.argv) > 10 else 0.05
    j = ident(a[0], a[1], a[2], a[3:6], a[6:9], hw)
    print(json.dumps({k: j[k] for k in j if k not in ("data_first_pass",)}, indent=1)[:3000])
