import numpy as np, vot
P=vot.read("odd/EPOCH_PHOTOMETRY.out"); R=vot.read("odd/EPOCH_PARAMETERS_RVS_SINGLE.out")
g=np.array([(r["g_obs_time"],r["g_mag"],r["bp_mag"] or np.nan,r["rp_mag"] or np.nan) for r in P if r["g_mag"]],float)
def ls(t,y,w,fs,n):
    out=[]
    for f in fs:
        A=np.column_stack([np.ones_like(t)]+[h(2*np.pi*k*f*t) for k in range(1,n+1) for h in(np.cos,np.sin)]); c,*_=np.linalg.lstsq(A*w[:,None],y*w,rcond=None); out.append((((y-A@c)*w)**2).sum())
    return np.array(out)
t,y=g[:,0],g[:,1]; fs=np.arange(2.94,2.97,2e-6); c2=ls(t,y,np.ones_like(y),fs,4); f=fs[c2.argmin()]; print("photometric orbital period %.7f d (%.3f h), n=%d, residual rms %.4f mag"%(1/f,24/f,len(y),np.sqrt(c2.min()/len(y))))
T0grid=np.linspace(0,1/f,400,endpoint=False)
A=lambda t:np.column_stack([np.ones_like(t)]+[h(2*np.pi*k*f*t) for k in range(1,5) for h in(np.cos,np.sin)])
cf=np.linalg.lstsq(A(t),y,rcond=None)[0]; m=A(T0grid)@cf; T0=T0grid[m.argmax()]
def coef(v): q=np.isfinite(v); return np.linalg.lstsq(A(t[q]),v[q],rcond=None)[0]
gg=np.linspace(0,1,21)[:-1]; print("phase  G     BP-RP  (phase 0 = deepest minimum)")
cb,cr=coef(g[:,2]),coef(g[:,3])
for p in gg: tt=np.array([T0+p/f]); print("%.2f %.3f %.3f"%(p,(A(tt)@cf)[0],(A(tt)@(cb-cr))[0]))
rv=[(r["obs_time_rv"],r["radial_velocity"],r["radial_velocity_error"],r["vbroad"] or np.nan,r["expected_sig_to_noise"] or np.nan,r["rv_validity_flag"],r["rv_assumed_sb2"],r["emission_lines"]) for r in R if r["radial_velocity"] is not None]
rv=sorted(rv,key=lambda r:((r[0]-T0)*f)%1); print("\nRV n",len(rv),"\nphase   RV    err  vbroad  S/N valid sb2 emis")
for r in rv: print("%.3f %7.1f %5.1f %6.1f %5.1f %s %s %s"%(((r[0]-T0)*f)%1,*r[1:]))
