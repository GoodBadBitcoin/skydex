"""Parse the MPC isolated tracklet file into numpy arrays (cached as .npz next to the source).
usage: python itf_np.py path/itf.txt.gz"""
import gzip, sys, os, numpy as np
def jd(y, m, d):
    if m <= 2: y -= 1; m += 12
    a = y // 100; b = 2 - a + a // 4
    return int(365.25 * (y + 4716)) + int(30.6001 * (m + 1)) + d + b - 1524.5
def load(src):
    out = src + ".npz"
    if os.path.exists(out):
        z = np.load(out); return z["jd"], z["ra"], z["dec"], z["trk"], z["code"], z["mag"]
    J, R, D, T, Cc, Mg = [], [], [], [], [], []
    with gzip.open(src, "rt", encoding="latin-1") as f:
        for line in f:
            if len(line) < 80 or line[14] in "sSvVrR": continue
            trk = line[0:12].strip()
            if not trk: continue
            try:
                t = jd(int(line[15:19]), int(line[20:22]), float(line[23:32]))
                ra = 15 * (float(line[32:34]) + float(line[35:37]) / 60 + float(line[38:44]) / 3600)
                de = float(line[45:47]) + float(line[48:50]) / 60 + float(line[51:56] or 0) / 3600
                if line[44] == "-": de = -de
                try: mg = float(line[65:70])
                except ValueError: mg = np.nan
            except ValueError: continue
            J.append(t); R.append(ra); D.append(de); T.append(trk); Cc.append(line[77:80]); Mg.append(mg)
    a = [np.array(J), np.array(R), np.array(D), np.array(T, dtype="U12"), np.array(Cc, dtype="U3"), np.array(Mg, dtype="f4")]
    o = np.argsort(a[0], kind="stable"); a = [x[o] for x in a]
    np.savez(out, jd=a[0], ra=a[1], dec=a[2], trk=a[3], code=a[4], mag=a[5]); return a
if __name__ == "__main__":
    a = load(sys.argv[1]); print(len(a[0]), "observations", len(set(a[3].tolist())), "tracklets", "JD", a[0][0], a[0][-1])
    y = ((a[0] - 2451544.5) / 365.25 + 2000).astype(int); u, c = np.unique(y, return_counts=True); print(dict(zip(u.tolist(), c.tolist())))
