import numpy as np, io, contextlib, memguard
memguard.start(3.0,1.0)
src=open("odd_mass.py").read()
with contextlib.redirect_stdout(io.StringIO()): exec(src)
S=[s for s in vot.read("odd/EPOCH_SPECTRUM_RVS.out") if not s["is_contaminated"] and len(s["flux"])==961]
lam=np.linspace(846,870,961); C0=299792.458; L=np.array([850.035,854.444,866.452])
ts=np.array([s["obs_time_rv"] for s in S]); F=np.array([s["flux"] for s in S],float); E=np.array([s["flux_error"] for s in S],float)
print("finite fraction",np.isfinite(F).mean(),"median flux",np.nanmedian(F),"median err",np.nanmedian(E))
ok=np.isfinite(F)&np.isfinite(E)&(E>0); W=np.where(ok,1/np.where(ok,E,1)**2,0); F=np.where(ok,F,1.0)
W[:, (lam<847)|(lam>869)]=0
# own velocities with a broadened Ca triplet template, to confirm the wavelength frame
vg=np.arange(-500,501,5.)
def tmpl(v,s=100): return -sum(a*np.exp(-.5*((lam-l*(1+v/C0))/(l*s/C0))**2) for a,l in zip((.6,1,.9),L))
own=[]
for k in range(len(S)):
    b=[]
    for v in vg:
        m=tmpl(v); w=W[k]; mm=(w*m).sum()/w.sum(); ff=(w*F[k]).sum()/w.sum(); b.append((w*(m-mm)*(F[k]-ff)).sum()/np.sqrt((w*(m-mm)**2).sum()))
    own.append(vg[np.argmax(b)])
own=np.array(own); X=np.column_stack([np.ones_like(ts),np.cos(2*np.pi*f*(ts-T0)),np.sin(2*np.pi*f*(ts-T0))]); orb=X@c
for nm,y in (("barycentric frame",orb),("already shifted to rest",0*orb)): print(nm,"median |own-model|",np.median(np.abs(own-y)))
shift_needed=np.median(np.abs(own-orb))<np.median(np.abs(own)); g0=c[0]; v1=orb if shift_needed else 0*orb
ph=((ts-T0)*f)%1; u1=orb-g0
def sh(y,v): return np.interp(lam*(1+v/C0),lam,y)          # observed -> rest frame
def ush(y,v): return np.interp(lam/(1+v/C0),lam,y)
base=0 if shift_needed else -orb
def stack(D,V): 
    n=np.zeros(961); d=np.zeros(961)
    for k in range(len(S)): w=sh(W[k],V[k]); n+=w*sh(D[k],V[k]); d+=w
    return n/np.maximum(d,1e-9)
def twocomp(D,K2,it=25):
    va=u1+g0+base; vb=-u1*K2/K+g0+base; A=stack(D,va); B=np.zeros(961)
    for _ in range(it):
        A=stack(np.array([D[k]-ush(B,vb[k]) for k in range(len(S))]),va)
        B=stack(np.array([D[k]-ush(A,va[k]) for k in range(len(S))]),vb); B-=np.median(B)
    chi=sum((W[k]*(D[k]-ush(A,va[k])-ush(B,vb[k]))**2).sum() for k in range(len(S)))
    t=tmpl(0,80); q=(lam>848)&(lam<868); tt=t[q]-t[q].mean(); ta=((A[q]-A[q].mean())*tt).sum()/(tt**2).sum(); tb=((B[q]-B[q].mean())*tt).sum()/(tt**2).sum()
    return chi,tb/ta,A,B
one=stack(F,u1+g0+base); c1=sum((W[k]*(F[k]-ush(one,(u1+g0+base)[k] if np.ndim(base) else (u1+g0)[k]))**2).sum() for k in range(len(S)))
print("one-star model chi2 %.0f for %d points"%(c1,(W>0).sum())); Ks=(40,60,80,100,120,150,180,215)
print("K2:",Ks); print("second-star line strength relative to first (real data):",[round(twocomp(F,q)[1],3) for q in Ks])
rng=np.random.default_rng(5); A1=one
for K2,M in((60,.7),(100,.9),(150,.9)):
    for lt in(0,.1,.2,.4):
        vb=-u1*K2/K+g0+base; va=u1+g0+base; G=[]
        for k in range(len(S)):
            m=(1-lt)*ush(A1,va[k])+lt*ush(A1,vb[k]); G.append(m+rng.normal(size=961)*np.where(W[k]>0,1/np.sqrt(np.maximum(W[k],1e-12)),0))
        print("injected second star K2=%d light %.0f%%: recovered"%(K2,100*lt),[round(twocomp(np.array(G),q)[1],3) for q in (60,100,150)])
