import numpy as np, io, contextlib, roche, vot, memguard
memguard.start(3.0,1.0)
P=0.3383382; K1=216.0
E=vot.read("odd/EPOCH_PHOTOMETRY.out")
def arr(tk,mk): return np.array([(r[tk],r[mk]) for r in E if r[mk] is not None and r[tk] is not None],float)
D={"G":arr("g_obs_time","g_mag"),"BP":arr("bp_obs_time","bp_mag"),"RP":arr("rp_obs_time","rp_mag")}
def design(t,n=4): return np.column_stack([np.ones_like(t)]+[g(2*np.pi*k*t/P) for k in range(1,n+1) for g in(np.cos,np.sin)])
cG=np.linalg.lstsq(design(D["G"][:,0]),D["G"][:,1],rcond=None)[0]; tt=np.linspace(0,P,2000,endpoint=False); T0=tt[(design(tt)@cG).argmax()]
ph=np.linspace(0,1,25)[:-1]; obs={}; sig={}
for b,a in D.items():
    c=np.linalg.lstsq(design(a[:,0]),a[:,1],rcond=None)[0]; res=a[:,1]-design(a[:,0])@c
    obs[b]=design(T0+ph*P)@c; sig[b]=max(res.std()*np.sqrt(9/len(a))*1.5,0.012); print(b,"n",len(a),"scatter about smooth curve %.3f mag -> curve error %.3f"%(res.std(),sig[b]))
tf=np.mean([np.load("odd/tess_fold_%d.npy"%s) for s in(8,35,62,89)],0); tsd=np.std([np.load("odd/tess_fold_%d.npy"%s) for s in(8,35,62,89)],0)
obs["T"]=-2.5*np.log10(np.interp(ph,np.arange(50)/50,tf,period=1)); sig["T"]=0.012; print("TESS epoch-to-epoch scatter of the folded curve: %.3f (spots)"%tsd.mean())
col_obs=obs["BP"]-obs["RP"]; print("observed dips (mag) G: %.3f / %.3f ; colour BP-RP change at phase 0: %+.3f, at 0.5: %+.3f"%(obs["G"][0]-obs["G"].min(),obs["G"][12]-obs["G"].min(),col_obs[0]-np.median(col_obs),col_obs[12]-np.median(col_obs)))
def chi2(model,third_T=True):
    tot=0; parts={}
    for b in("G","BP","RP","T"):
        m=model[b].copy(); best=None
        for l3 in (np.arange(0,.61,.03) if b=="T" else [0.0]):      # TESS: unknown contamination by neighbours
            mm=-2.5*np.log10(m/m.max()+l3); o=obs[b]; d=(o-o.mean())-(mm-mm.mean()); c=((d/sig[b])**2).sum()
            if best is None or c<best[0]: best=(c,l3)
        parts[b]=best; tot+=best[0]
    return tot,parts
def scale(Q,inc):                       # absolute scale from the measured velocity amplitude
    a=K1*P*86400/(2*np.pi*695700)/np.sin(np.radians(inc))*(1+Q)/Q; Mt=a**3/(4.2083**3*P**2); return a,Mt/(1+Q),Mt*Q/(1+Q)
def MGpred(R,T):                        # rough absolute G magnitude of a star of radius R (Rsun), temperature T
    bc=np.interp(T,[3500,4000,4500,5000,5500,6000],[-1.25,-0.72,-0.40,-0.20,-0.09,-0.03]); return 4.74-2.5*np.log10(R*R*(T/5772)**4)-bc
rows=[]
print("\nA) DARK companion")
for T1 in(5000,5400):
  for beta in(0.08,0.15):
    for fill in(0.85,0.95,1.0):
        cache={}
        for Q in(1.5,2,2.5,3,3.5,4,5,6):
            s=roche.Star1(Q,fill,beta)
            for inc in(55,60,65,70,75,80,85,90):
                c,p=chi2(roche.curve(ph,inc,s,T1)); a,M1,M2=scale(Q,inc); rows.append((c,"dark",T1,beta,fill,Q,inc,M1,M2,s.rvol*a,MGpred(s.rvol*a,T1),p["T"][1],0,0))
A=sorted(r for r in rows if r[1]=="dark")
print(" chi2  T1  beta fill  Q  inc   M1   M2   R1  MG_pred(obs 6.71) TESS-3rd-light")
for r in A[:12]: print("%6.1f %d %.2f %.2f %.1f %d  %.2f %.2f %.2f  %.2f  %.2f"%(r[0],*r[2:12]))
print("\nB) RED DWARF companion (radius and temperature of a normal star of mass M2)")
def ms(M): return 0.96*M+0.02, np.interp(M,[.2,.3,.4,.5,.6,.7,.8],[3250,3400,3550,3700,3900,4300,4800])
rowsB=[]
for T1 in(5200,5600,6000):
  for fill in(0.85,0.95,1.0):
    for Q in(1.5,2,2.5,3,3.5,4,5,6):
        s=roche.Star1(Q,fill,0.08)
        for inc in(55,60,65,70,75,80,85,90):
            a,M1,M2=scale(Q,inc)
            if M2>0.85: continue
            R2,T2=ms(M2); c,p=chi2(roche.curve(ph,inc,s,T1,R2=R2/a,T2=T2))
            MGtot=-2.5*np.log10(10**(-.4*MGpred(s.rvol*a,T1))+10**(-.4*MGpred(R2,T2))); rowsB.append((c,"md",T1,0.08,fill,Q,inc,M1,M2,s.rvol*a,MGtot,p["T"][1],R2,T2))
B=sorted(rowsB)
print(" chi2  T1  fill  Q  inc   M1   M2   R1  MG_pred  3rd | R2  T2")
for r in B[:12]: print("%6.1f %d %.2f %.1f %d  %.2f %.2f %.2f  %.2f  %.2f | %.2f %d"%(r[0],r[2],*r[4:12],r[12],r[13]))
print("\npoints fitted:",4*len(ph),"| best dark %.1f, best red-dwarf %.1f"%(A[0][0],B[0][0]))
import json; json.dump({"dark":A[:40],"md":B[:40]},open("odd/lc_fit.json","w"))
def show(r,name):
    s=roche.Star1(r[5],r[4],r[3]); a=scale(r[5],r[6])[0]; m=roche.curve(ph,r[6],s,r[2],R2=r[12]/a if r[12] else 0,T2=r[13]); print("\n"+name+"  phase: observed / model  (G dip, BP-RP change)")
    g=-2.5*np.log10(m["G"]/m["G"].max()); cm=-2.5*np.log10(m["BP"]/m["RP"]); og=obs["G"]-obs["G"].min()
    for k in range(0,24,2): print(" %.2f  G %.3f / %.3f   colour %+.3f / %+.3f"%(ph[k],og[k],g[k],col_obs[k]-np.median(col_obs),cm[k]-np.median(cm)))
show(A[0],"best DARK"); show(B[0],"best RED DWARF")
