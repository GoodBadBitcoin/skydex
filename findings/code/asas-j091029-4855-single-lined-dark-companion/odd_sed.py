"""Could a normal (main-sequence) star of the required mass hide in the light? Empirical colours only."""
import io, contextlib, numpy as np
with contextlib.redirect_stdout(io.StringIO()): exec(open("vet.py").read())
MG=G+5*np.log10(d["parallax"]/100); R=twins.make_ridge(d,MG); off=MG-np.interp(c,*R)
Hn=col(tm,ctlid,"h_m"); ms=good&(np.abs(off[ctl])<.5)
gr=np.arange(.5,3.21,.1)
def med(y): return np.array([np.median(y[ms&(np.abs(c[ctl]-g)<.07)]) for g in gr])
mg=np.interp(gr,*R); gk=med(G[ctl]-Kn); gj=med(G[ctl]-Jn); gh=med(G[ctl]-Hn)
bpg=med(-2.5*np.log10(d["phot_bp_mean_flux"][ctl]/d["phot_g_mean_flux"][ctl])); rpg=med(-2.5*np.log10(d["phot_rp_mean_flux"][ctl]/d["phot_g_mean_flux"][ctl]))
# observed system (fluxes relative to G): instrumental BP/G, RP/G and 2MASS
S=idx[5326021891021427840]; obs=np.array([-2.5*np.log10(d["phot_bp_mean_flux"][S]/d["phot_g_mean_flux"][S]),-2.5*np.log10(d["phot_rp_mean_flux"][S]/d["phot_g_mean_flux"][S]),12.3395-10.989,12.3395-10.636,12.3395-10.490]); MGs=6.7124
err=np.array([.03,.03,.05,.05,.05])   # includes non-simultaneous photometry of a 0.3 mag variable
def colours(cc): return np.array([np.interp(cc,gr,bpg),np.interp(cc,gr,rpg),np.interp(cc,gr,gj),np.interp(cc,gr,gh),np.interp(cc,gr,gk)])
print("observed  (BP-G, RP-G as flux ratios in mag; G-J, G-H, G-Ks):",np.round(obs,2))
best1=min(((((colours(cc)-obs)/err)**2).sum(),cc) for cc in np.arange(.55,2.0,.01)); print("single star: best colour %.2f chi2 %.1f, model"%(best1[1],best1[0]),np.round(colours(best1[1]),2))
print("\ncompanion = normal dwarf of colour cB (MG, MKs from the ridge); visible star = any colour, any brightness")
print(" cB   MG_B  MKs_B  approx mass | best chi2  light share of B in G / Ks | colour of star A")
for cB,mass in((1.5,.72),(1.7,.66),(1.9,.60),(2.1,.55),(2.3,.47),(2.5,.38),(2.7,.28),(2.9,.20)):
    MGB=np.interp(cB,gr,mg); MKB=MGB-np.interp(cB,gr,gk); fB=10**(-.4*(MGB-MGs)); 
    if fB>=1: print(f"{cB:.1f} {MGB:5.2f} {MKB:5.2f}  {mass:.2f} | brighter than the whole system"); continue
    out=[]
    for cA in np.arange(.5,2.0,.01):
        sg=np.array([-1,-1,1,1,1]); rel=lambda cc: 10**(.4*sg*colours(cc))   # flux in band relative to G flux
        mod=sg*2.5*np.log10((1-fB)*rel(cA)+fB*rel(cB))
        out.append((((mod-obs)/err)**2).sum())
    k=int(np.argmin(out)); cA=np.arange(.5,2.0,.01)[k]; fK=fB*10**(.4*np.interp(cB,gr,gk))/((1-fB)*10**(.4*np.interp(cA,gr,gk))+fB*10**(.4*np.interp(cB,gr,gk)))
    print(f"{cB:.1f} {MGB:5.2f} {MKB:5.2f}  {mass:.2f} | {out[k]:7.1f}   {100*fB:4.0f}% / {100*fK:4.0f}% | {cA:.2f}"+("  (at grid edge)" if k in(0,len(out)-1) else ""))
