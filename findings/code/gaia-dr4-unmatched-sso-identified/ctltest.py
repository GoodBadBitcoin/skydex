import nb, pfit, numpy as np, nbtest_h as H
P, B = pfit.data(); f = pfit.fit(["-4161152721", "-4155550221"], P, B); t0 = f["t0"]; S = np.array(f["state"])[None]
jd = [round(t0 + d) + 0.5 for d in (-400, -150, -30, 0, 30, 150, 400, 900)]; a = H.vec("DES=2025 WQ43;", jd)
R, V = nb.propagate(S, t0, jd)
ep, _ = zip(*[nb.body("399", t) for t in jd])
for t, r, x, e in zip(jd, R[0], a, ep):
    u1 = (r - e)/np.linalg.norm(r - e); u2 = (x[:3] - e)/np.linalg.norm(x[:3] - e)
    print("%+6.0f d  sky offset from JPL orbit: %8.2f arcsec" % (t - t0, np.degrees(np.arccos(min(1, u1 @ u2)))*3600))
print("JPL a,e,i:", [round(float(v), 4) for v in np.array(nb.elements(a[3:4], jd[3]))[:3, 0]], " ours:", round(f["a"], 4), round(f["e"], 4), round(f["i"], 3))
