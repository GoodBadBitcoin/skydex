"""Do the Gaia (2014-2020) and TESS (2019-2025) minima fall on one linear ephemeris?"""
import numpy as np, vot, tess, json
P=0.3383382
E=vot.read("odd/EPOCH_PHOTOMETRY.out"); g=np.array([(r["g_obs_time"],r["g_mag"]) for r in E if r["g_mag"] is not None],float)
def tmin(t,y,sign):                     # time of the deeper minimum nearest the mean epoch, 4-harmonic fit
    A=lambda x:np.column_stack([np.ones_like(x)]+[f(2*np.pi*k*x/P) for k in range(1,5) for f in(np.cos,np.sin)])
    c=np.linalg.lstsq(A(t),y,rcond=None)[0]; x=np.linspace(0,P,20000,endpoint=False); m=sign*(A(x)@c); x0=x[m.argmax()]
    return x0+round((t.mean()-x0)/P)*P
tg=tmin(g[:,0],g[:,1],+1)+2455197.5      # Gaia times are barycentric TCB days since J2010.0
out={"gaia_T0_bjd":tg,"gaia_span":[float(g[:,0].min()+2455197.5),float(g[:,0].max()+2455197.5)]}
print("Gaia  T0 = BJD %.4f (TCB)"%tg)
for name,secs in(("2019",[8,9]),("2021",[35,36]),("2023",[62,63]),("2025",[89,90])):
    t,f=tess.load(secs); tt=tmin(t,f,-1); n=round((tt-tg)/P); oc=(tt-tg-n*P); out["tess_"+name]={"T0_bjd":tt,"cycles":n,"O-C_days":oc,"O-C_phase":oc/P}
    print("TESS %s T0 = BJD %.4f, %d cycles later, observed-predicted %+.4f d = %+.3f in phase"%(name,tt,n,oc,oc/P))
json.dump(out,open("odd/ephem.json","w"),indent=1)
