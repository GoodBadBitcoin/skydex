import fitsbt, glob, numpy as np
def load(secs):
    T=[];F=[]
    for s in secs:
        h,t=fitsbt.read("odd/tess/qlp_%04d.fits"%s)[1]; col="DET_FLUX" if "DET_FLUX" in t.dtype.names else "KSPSAP_FLUX"
        tt=t["TIME"].astype(float); ff=t["SAP_FLUX"].astype(float); q=(t["QUALITY"]==0)&np.isfinite(tt)&np.isfinite(ff)
        tt,ff=tt[q],ff[q]
        for o in np.unique(t["ORBITID"][q]):
            m=t["ORBITID"][q]==o; x=tt[m]; y=ff[m]; x0=x.mean()
            # remove slow trend: fit harmonics + cubic polynomial together, divide by the polynomial
            A=np.column_stack([((x-x0)/10)**k for k in range(4)]+[g(2*np.pi*k*(x-x0)/0.338338) for k in range(1,5) for g in(np.cos,np.sin)])
            c=np.linalg.lstsq(A,y,rcond=None)[0]; tr=A[:,:4]@c[:4]; r=y-A@c; k=np.abs(r)<4*1.48*np.median(np.abs(r)); T.append(x[k]+2457000); F.append((y/tr)[k])
    return np.concatenate(T),np.concatenate(F)
if __name__=="__main__":
    t,fl=load([62,63,89,90]); print("points",len(t))
    def chi(P):
        A=np.column_stack([np.ones_like(t)]+[g(2*np.pi*k*t/P) for k in range(1,7) for g in(np.cos,np.sin)]); return ((fl-A@np.linalg.lstsq(A,fl,rcond=None)[0])**2).sum()
    Ps=0.338338+np.arange(-300,301)*2e-7; cs=np.array([chi(P) for P in Ps]); P=Ps[cs.argmin()]; print("TESS period %.7f d"%P, "(Gaia 0.3383380, ASAS-SN 0.33834)")
    for name,secs in(("2019 s8-9 (30 min)",[8,9]),("2021 s35-36 (10 min)",[35,36]),("2023 s62-63 (200 s)",[62,63]),("2025 s89-90 (200 s)",[89,90])):
        t,fl=load(secs); ph=(t/P)%1; nb=50; b=(ph*nb).astype(int); m=np.array([np.median(fl[b==k]) for k in range(nb)]); k0=m.argmin(); 
        m=np.roll(m,-k0)/m.max(); e=np.array([1.48*np.median(np.abs(fl[b==k]-np.median(fl[b==k])))/np.sqrt((b==k).sum()) for k in range(nb)]).mean()
        print("\n"+name,"n",len(t),"bin error %.4f"%e,"| min1 %.3f at 0.00, min2 %.3f at %.2f, max %.3f at %.2f / %.3f at %.2f"%(m[0],m[15:35].min(),(15+m[15:35].argmin())/nb,m[:25].max(),m[:25].argmax()/nb,m[25:].max(),(25+m[25:].argmax())/nb))
        print(" ".join("%.3f"%x for x in m))
        np.save("odd/tess_fold_%d.npy"%secs[0],m)
