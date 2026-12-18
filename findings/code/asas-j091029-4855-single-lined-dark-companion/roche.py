"""Minimal Roche-geometry light-curve model: tidally distorted star 1 + optional spherical star 2 with mutual eclipses.
Units: orbital separation = 1. Star 1 at origin, star 2 at x = 1. Q = M2/M1. Phase 0: star 2 in front of star 1."""
import numpy as np
H, C, KB = 6.62607e-34, 2.99792e8, 1.380649e-23
BANDS = {"G": (640e-9, 0.70), "BP": (515e-9, 0.80), "RP": (780e-9, 0.62), "T": (790e-9, 0.60)}

def planck(lam, T): return 1.0/(np.exp(H*C/(lam*KB*T)) - 1.0)

def omega(x, y, z, Q):
    return 1/np.sqrt(x*x+y*y+z*z) + Q/np.sqrt((x-1)**2+y*y+z*z) + 0.5*(1+Q)*((x-Q/(1+Q))**2 + y*y)

def grad(x, y, z, Q):
    r1 = (x*x+y*y+z*z)**1.5; r2 = ((x-1)**2+y*y+z*z)**1.5
    return (-x/r1 - Q*(x-1)/r2 + (1+Q)*(x-Q/(1+Q)), -y/r1 - Q*y/r2 + (1+Q)*y, -z/r1 - Q*z/r2)

def xl1(Q):
    a, b = 1e-4, 1-1e-4
    for _ in range(80):
        m = (a+b)/2
        a, b = (m, b) if grad(m, 0., 0., Q)[0] < 0 else (a, m)
    return (a+b)/2

class Star1:
    def __init__(self, Q, fill, beta=0.08, nt=36, nphi=72):
        self.Q = Q; L = xl1(Q); self.om = omega(fill*L, 0., 0., Q); self.L = L
        th = (np.arange(nt)+.5)*np.pi/nt; ph = (np.arange(nphi)+.5)*2*np.pi/nphi; th, ph = np.meshgrid(th, ph, indexing="ij")
        d = np.stack([np.sin(th)*np.cos(ph), np.sin(th)*np.sin(ph), np.cos(th)])   # ray directions, x toward star 2
        lo = np.full(th.shape, 1e-3); hi = np.full(th.shape, L)
        for _ in range(45):
            m = (lo+hi)/2; inside = omega(d[0]*m, d[1]*m, d[2]*m, Q) > self.om
            lo = np.where(inside, m, lo); hi = np.where(inside, hi, m)
        r = (lo+hi)/2; self.p = d*r; g = np.stack(grad(*self.p, Q)); gm = np.sqrt((g**2).sum(0)); self.n = -g/gm
        cosb = (self.n*d).sum(0); self.dA = r*r*np.sin(th)*(np.pi/nt)*(2*np.pi/nphi)/cosb
        self.g = gm; self.gmean = (gm*self.dA).sum()/self.dA.sum(); self.beta = beta
        self.rvol = (3*((r**3)*np.sin(th)*(np.pi/nt)*(2*np.pi/nphi)).sum()/3/(4*np.pi))**(1/3)*1.0
        self.rvol = ((r**3*np.sin(th)*(np.pi/nt)*(2*np.pi/nphi)).sum()/(4*np.pi))**(1/3)
    def temp(self, T1): return T1*(self.g/self.gmean)**self.beta
    def inside(self, q):
        r = np.sqrt((q**2).sum(0)); return (omega(*q, self.Q) > self.om) & (r < self.L)

def sphere(R2, n=14):
    th = (np.arange(n)+.5)*np.pi/n; ph = (np.arange(2*n)+.5)*np.pi/n; th, ph = np.meshgrid(th, ph, indexing="ij")
    d = np.stack([np.sin(th)*np.cos(ph), np.sin(th)*np.sin(ph), np.cos(th)])
    return d, R2*R2*np.sin(th)*(np.pi/n)**2

def curve(phases, incl, s1, T1, R2=0.0, T2=0.0, bands=("G", "BP", "RP", "T")):
    """Flux (arbitrary units, same for all phases) per band. R2 = 0 means a dark point-like companion."""
    i = np.radians(incl); out = {b: [] for b in bands}; T = s1.temp(T1)
    I1 = {b: planck(BANDS[b][0], T) for b in bands}
    if R2 > 0: d2, dA2 = sphere(R2); I2 = {b: planck(BANDS[b][0], T2) for b in bands}; c2 = np.array([1., 0., 0.])
    for f in phases:
        o = np.array([np.sin(i)*np.cos(2*np.pi*f), np.sin(i)*np.sin(2*np.pi*f), np.cos(i)])
        mu = np.tensordot(o, s1.n, 1); vis = mu > 0
        if R2 > 0:
            w = c2[:, None, None] - s1.p; along = np.tensordot(o, w, 1); perp2 = (w**2).sum(0) - along**2
            vis &= ~((along > 0) & (perp2 < R2*R2))
            mu2 = np.tensordot(o, d2, 1); v2 = mu2 > 0; p2 = c2[:, None, None] + R2*d2
            t0 = -np.tensordot(o, p2, 1)                    # parameter of closest approach to star 1's centre
            hid = np.zeros(mu2.shape, bool)
            for ds in np.linspace(-s1.L, s1.L, 25):
                s = t0 + ds; hid |= (s > 0) & s1.inside(p2 + o[:, None, None]*s)
            v2 &= ~hid
        for b in bands:
            u = BANDS[b][1]; F = (I1[b]*(1-u+u*mu)*mu*s1.dA)[vis].sum()
            if R2 > 0: F += I2[b]*((1-0.6+0.6*mu2)*mu2*dA2)[v2].sum()
            out[b].append(F)
    return {b: np.array(v) for b, v in out.items()}

if __name__ == "__main__":
    ph = np.linspace(0, 1, 41)[:-1]
    for Q, inc, fill in ((3, 90, 1.0), (3, 75, 1.0), (3, 60, 1.0), (3, 90, .9), (1.5, 90, 1.0), (6, 90, 1.0)):
        s = Star1(Q, fill); c = curve(ph, inc, s, 5200)
        print(f"dark companion Q={Q} i={inc} fill={fill}: r_vol={s.rvol:.3f}", {b: "min0 %.3f min.5 %.3f mag" % (-2.5*np.log10(v[0]/v.max()), -2.5*np.log10(v[20]/v.max())) for b, v in c.items() if b in ("G", "T")})
    s = Star1(3.5, 1.0); c = curve(ph, 80, s, 5600, R2=0.27, T2=3800)
    print("with red dwarf, i=80:", {b: "min0 %.3f min.5 %.3f" % (-2.5*np.log10(v[0]/v.max()), -2.5*np.log10(v[20]/v.max())) for b, v in c.items()})
    # sanity: sphere limit (tiny fill) must give a flat curve
    s = Star1(3, 0.2); c = curve(ph, 90, s, 5200); print("small star, flatness (should be ~0):", float(np.ptp(-2.5*np.log10(c["G"]))))
