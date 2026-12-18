import io, contextlib, numpy as np
src=open("odd_lc.py").read().split('print("\\nA) DARK companion")')[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
def ms(M): return 0.96*M+0.02, np.interp(M,[.2,.3,.4,.5,.6,.7,.8],[3250,3400,3550,3700,3900,4300,4800])
R=[]
for T1 in(5200,5600,6000,6500,7000):
  for fill in(0.7,0.85,0.95,1.0):
    for Q in(2,2.5,3,3.5,4,5,6,8,10):
        s=roche.Star1(Q,fill,0.08 if T1<6300 else 0.25)
        for inc in(60,65,68,71,74,77,80,85,90):
            a,M1,M2=scale(Q,inc)
            if M2>0.9: continue
            R2,T2=ms(M2); m=roche.curve(ph,inc,s,T1,R2=R2/a,T2=T2); c,p=chi2(m)
            R.append((c,T1,fill,Q,inc,M1,M2,s.rvol*a,R2,T2,(m["G"]/m["G"].max())))
R.sort(key=lambda r:r[0]); print("RED DWARF, wider grid. best overall:")
f=lambda r:"%6.1f T1 %d fill %.2f Q %.1f i %d  M1 %.2f M2 %.2f R1 %.2f | R2 %.2f T2 %d"%r[:10]
for r in R[:5]: print(f(r))
ok=[r for r in R if r[6]<=0.62 and r[5]>=0.13]; print("allowed by colours (M2<=0.62) and a physically possible stripped star (M1>=0.13):",len(ok))
for r in ok[:6]: print(f(r))
print("\nby inclination, best red-dwarf chi2 (any masses):"); 
for inc in(60,65,68,71,74,77,80,85,90):
    q=[r for r in R if r[4]==inc]; print(" i=%d: %s"%(inc,f(q[0]) if q else "none (M2 too high)"))
# dark model with the luminosity check
D=[]
for T1 in(4800,5100,5400):
  for beta in(0.08,0.12):
    for fill in(0.8,0.9,0.95,1.0):
        for Q in(1.5,2,2.5,3,3.5,4,5):
            s=roche.Star1(Q,fill,beta)
            for inc in(55,60,65,70,75,80,85,90):
                c,p=chi2(roche.curve(ph,inc,s,T1)); a,M1,M2=scale(Q,inc); D.append((c,T1,beta,fill,Q,inc,M1,M2,s.rvol*a,MGpred(s.rvol*a,T1)))
D.sort(); best=D[0][0]; print("\nDARK: best chi2 %.1f. Models within +9 of the best: %d of %d"%(best,sum(d[0]<best+9 for d in D),len(D)))
g=[d for d in D if d[0]<best+9]; a=np.array([d[1:] for d in g])
for nm,k in(("M1",5),("M2",6),("R1",7),("inclination",4),("fill",2),("MG_pred",8)): print("  %s: %.2f to %.2f"%(nm,a[:,k].min(),a[:,k].max()))
g2=[d for d in g if abs(d[9]-6.71)<0.35]; a=np.array([d[1:] for d in g2]); print(" ...and with predicted brightness within 0.35 mag of observed: %d models"%len(g2))
for nm,k in(("M1",5),("M2",6),("R1",7),("inclination",4),("fill",2)): print("  %s: %.2f to %.2f"%(nm,a[:,k].min(),a[:,k].max()))
