# stdlib only; run with python -I. Usage: itf_extract.py itf.txt.gz out.csv jd_min jd_max
import gzip, sys
src, dst, lo, hi = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
def jd(y, m, d):
    if m <= 2: y -= 1; m += 12
    a = y // 100; b = 2 - a + a // 4
    return int(365.25 * (y + 4716)) + int(30.6001 * (m + 1)) + d + b - 1524.5
n = k = bad = 0
with gzip.open(src, "rt", encoding="latin-1") as f, open(dst, "w") as o:
    o.write("trk,jd_utc,ra,dec,mag,band,code\n")
    for line in f:
        n += 1
        if len(line) < 80 or line[14] in "sSvVrR": continue
        try:
            y = int(line[15:19]); m = int(line[20:22]); d = float(line[23:32]); t = jd(y, m, d)
            if not (lo <= t <= hi): continue
            ra = 15 * (float(line[32:34]) + float(line[35:37]) / 60 + float(line[38:44]) / 3600)
            de = float(line[45:47]) + float(line[48:50]) / 60 + float(line[51:56] or 0) / 3600
            if line[44] == "-": de = -de
            trk = line[0:12].strip().replace(",", "_")
            if not all(c.isalnum() or c in "_-.+ " for c in trk): bad += 1; continue
            mag = line[65:70].strip(); band = line[70].strip(); code = line[77:80]
            try: float(mag) if mag else None
            except ValueError: mag = ""
            if not (band.isalnum() or band == ""): band = ""
            if not code.isalnum(): continue
            o.write(f"{trk},{t:.6f},{ra:.6f},{de:.6f},{mag},{band},{code}\n"); k += 1
        except ValueError: bad += 1
print(n, "lines,", k, "kept,", bad, "unparsed")
