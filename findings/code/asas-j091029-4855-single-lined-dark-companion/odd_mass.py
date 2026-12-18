import numpy as np, io, contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open("odd_fit.py").read())
v=[r for r in rv if r[5]]; t=np.array([r[0] for r in v]); V=np.array([r[1] for r in v]); e=np.hypot([r[2] for r in v],12)
def fit(t,V,e,n=1):
    X=np.column_stack([np.ones_like(t)]+[h(2*np.pi*k*f*(t-T0)) for k in range(1,n+1) for h in(np.cos,np.sin)]); w=1/e
    for _ in range(15): c=np.linalg.lstsq(X*w[:,None],V*w,rcond=None)[0]; r=(V-X@c)/e; w=1/e*np.where(np.abs(r)<2,1,np.sqrt(2/np.maximum(np.abs(r),1e-9)))
    return c,V-X@c
c,r=fit(t,V,e); rng=np.random.default_rng(0); bs=[]
for _ in range(1000): q=rng.integers(0,len(t),len(t)); cc=fit(t[q],V[q],e[q])[0]; bs.append((np.hypot(cc[1],cc[2]),cc[0],np.arctan2(cc[1],-cc[2])/2/np.pi))
bs=np.array(bs); K=np.hypot(c[1],c[2]); Pd=1/f; fm=1.03615e-7*K**3*Pd
print("K %.0f +- %.0f km/s, gamma %.0f +- %.0f (wide companion -29.5), phase of descending node offset %.3f +- %.3f, rms %.0f km/s"%(K,bs[:,0].std(),c[0],bs[:,1].std(),np.arctan2(c[1],-c[2])/2/np.pi,bs[:,2].std(),r.std()))
fb=1.03615e-7*bs[:,0]**3*Pd; print("mass function %.2f (%.2f-%.2f) Msun = hard minimum mass of unseen star"%(fm,*np.percentile(fb,[16,84])))
def m2(m1,inc,fm=fm):
    a,b=1e-3,50
    for _ in range(80):
        m=(a+b)/2; a,b=(m,b) if (m*np.sin(np.radians(inc)))**3/(m1+m)**2<fm else (a,m)
    return a
def RL(q): return .49*q**(2/3)/(.6*q**(2/3)+np.log(1+q**(1/3)))   # q=M1/M2
print("Roche lobe vs star: luminosity gives R = 0.5-0.65 Rsun"); print(" M1   i   M2   a(Rsun) R_L1  vsini if R=R_L1 | MS dwarf of mass M2 would have MG about")
for m1 in(.15,.2,.3,.5,.7):
    for inc in(90,75,60):
        M=m2(m1,inc); a=4.2083*((m1+M)*Pd**2)**(1/3); rl=RL(m1/M)*a; print("%.2f %3d %5.2f  %5.2f  %5.2f   %4.0f"%(m1,inc,M,a,rl,50.6*rl/Pd*np.sin(np.radians(inc))))
