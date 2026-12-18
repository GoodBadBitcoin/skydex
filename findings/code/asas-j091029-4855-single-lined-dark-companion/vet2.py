import io, contextlib, numpy as np
with contextlib.redirect_stdout(io.StringIO()): exec(open("vet.py").read())
# reference: ordinary stars, ridge in MG vs G-Ks and J-Ks vs G-Ks
MG=G+5*np.log10(d["parallax"]/100); R=twins.make_ridge(d,MG); off=MG-np.interp(c,*R)
x=G[ctl]-Kn; gg=np.arange(1.3,5.2,0.1); gd=good&(np.abs(off[ctl])<1)
m2=lambda y: np.array([np.median(y[gd&(np.abs(x-g)<.08)]) for g in gg])
rM=m2(MG[ctl]); rJ=m2(Jn-Kn)
def o2(M,x,j): return M-np.interp(x,gg,rM), j-np.interp(x,gg,rJ)
oc,jc=o2(MG[ctl],x,Jn-Kn); msk=good&(x>1.4)&(x<5)
print("ordinary stars: n",msk.sum(),"offset percentiles 50/95/99/99.9",np.round(np.percentile(oc[msk],[50,95,99,99.9]),2),"| J-K scatter",round(1.48*np.median(np.abs(jc[msk])),3))
for lo in (.7,1,1.3,1.6,2):
    q=msk&(oc>lo); print(f"  ordinary stars fainter than {lo}: {q.sum()}  median J-K shift {np.median(jc[q]) if q.any() else np.nan:.3f}")
xo=G[ci]-Kc; ok,jk=o2(MG[ci],xo,Jc-Kc)
Dk=ok-np.array([best[str(s)]["c"]["off"] for s in cid]); use=g2&(xo>1.3)&(xo<5.1)
wdm=use&(ok<.5)
print("\ncandidates",len(cid),"| testable with 2MASS",use.sum(),"| offset gone (<0.5) with G-Ks:",wdm.sum(),"| 0.5-0.75:",(use&(ok>=.5)&(ok<.75)).sum(),"| still >=0.75:",(use&(ok>=.75)).sum())
k=use&(ok>=.75); print("of those: metal-poor colours (J-K shift < -0.08):",(k&(jk<-.08)).sum()," normal colours:",(k&(np.abs(jk)<=.08)).sum()," red:",(k&(jk>.08)).sum())
print("\n           star id       G   bprp  G-Ks off_old off_new D_new  J-K   plx  ruwe ipd glare sep [M/H] | comp G col off [M/H] | W1-W3 snr")
for q in sorted(np.where(k)[0],key=lambda q:-ok[q])[:45]:
    b=best[str(cid[q])]; s,p=b["s"],b["c"]
    print(f"{cid[q]:>20} {s['phot_g_mean_mag']:5.2f} {s['bp_rp']:5.2f} {xo[q]:5.2f} {s['off']:5.2f} {ok[q]:6.2f} {Dk[q]:6.2f} {jk[q]:6.2f} {s['parallax']:6.1f} {s['ruwe']:5.2f} {s['ipd_frac_multi_peak']:3.0f} {gl[q]:4.0f} {b['sep']:5.1f} {s['mh']:5.2f} | {p['phot_g_mean_mag']:5.2f} {p['bp_rp']:.2f} {p['off']:5.2f} {p['mh']:5.2f} | {w1[q]-w3[q]:5.2f} {w3s[q]:5.1f}")
u=~use; print("\nnot testable with 2MASS:",u.sum(),"of which glare suspects",(u&near).sum())
for q in np.where(u&~near)[0]:
    b=best[str(cid[q])]; s=b["s"]; print(cid[q],"G %.2f col %.2f off %.2f ruwe %.2f ipd %.0f sep %.1f"%(s["phot_g_mean_mag"],s["bp_rp"],s["off"],s["ruwe"],s["ipd_frac_multi_peak"],b["sep"]), "2MASS",(tm[cid[q]]["j_m"],tm[cid[q]]["k_m"],tm[cid[q]]["ph_qual"]) if cid[q] in tm else None)
