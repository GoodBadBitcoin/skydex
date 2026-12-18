import io, contextlib, numpy as np
with contextlib.redirect_stdout(io.StringIO()): exec(open("vet2.py").read())
# --- A: standout star against real late M dwarfs and real M3 dwarfs
P0=d["parallax"]; late=np.where((P0>25)&(MG>12.5)&(MG<15.5)&(c>3.2)&(c<4.6)&(d["ruwe"]<1.4))[0]
late=np.random.default_rng(3).choice(late,min(1400,len(late)),replace=False)
allidx=late; T=xm("fp_psc","t.j_m,t.h_m,t.k_m,t.ph_qual","xm/late.csv",-17.5,2); ids=[int(d["source_id"][k]) for k in late]
q=np.array([s in T and T[s]["ph_qual"]=="AAA" for s in ids]); J,H,K=[col(T,ids,k) for k in("j_m","h_m","k_m")]; MK=K+5*np.log10(P0[late]/100)
S=4700673415768572672; pl=18.13; mk=12.879+5*np.log10(pl/100); near_=q&(np.abs(MK-mk)<.15)
f=lambda y,m: "%.2f +- %.2f"%(np.median(y[m]),1.48*np.median(np.abs(y[m]-np.median(y[m]))))
RP=lambda k: -2.5*np.log10(d["phot_rp_mean_flux"][k])+2.5*np.log10(d["phot_rp_mean_flux"][idx[S]])+15.8659
print("standout: MK %.2f MG 13.40 bp_rp 2.58 G-RP 1.24 G-Ks 4.23 J-H 0.54 H-K 0.37 J-K 0.91"%mk)
print("real dwarfs with same MK, n",near_.sum(),": MG",f(MG[late],near_),"bp_rp",f(c[late],near_),"G-RP",f(G[late]-RP(late),near_),"G-Ks",f(G[late]-K,near_),"J-H",f(J-H,near_),"H-K",f(H-K,near_),"J-K",f(J-K,near_))
Hn=col(tm,ctlid,"h_m"); m3=good&(np.abs(c[ctl]-2.58)<.06)&(np.abs(off[ctl])<.6)
print("real dwarfs with same bp_rp, n",m3.sum(),": J-H",f(Jn-Hn,m3),"H-K",f(Hn-Kn,m3),"J-K",f(Jn-Kn,m3),"G-RP",f(G[ctl]-RP(ctl),m3))
mg=np.median(MG[late][near_]); print("extra light needed on top of such a dwarf: MG %.2f"%(-2.5*np.log10(10**(-.4*13.3967)-10**(-.4*mg))))
# --- B: speeds and companion chemistry of every survivor with off_new>=0.75
vt=4.74047*np.hypot(d["pmra"],d["pmdec"])/P0; V=vt[ci]; cm=np.array([best[str(s)]["c"]["mh"] for s in cid]); coff=np.array([best[str(s)]["c"]["off"] for s in cid]); cc=np.array([best[str(s)]["c"]["bp_rp"] for s in cid])
blend=np.abs(xGK)>.3; poor=(V>120)|(cm<-.4)|(jk<-.08)
print("\nordinary stars: median speed %.0f, 95th pct %.0f km/s"%(np.median(vt[ctl]),np.percentile(vt[ctl],95)))
print("survivors",k.sum(),"| optical/infrared colours disagree (blend or glare):",(k&blend).sum(),"| else metal-poor or fast:",(k&~blend&poor).sum(),"| neither:",(k&~blend&~poor).sum())
rest=np.where(k&~blend&~poor)[0]; print("\nNEITHER:"); print("   id   G bprp off_old off_new jk V comp: G col off mh | glare sep ruwe xGK")
for i in sorted(rest,key=lambda i:-ok[i]):
    b=best[str(cid[i])]; s,p=b["s"],b["c"]; print(f"{cid[i]:>20} {s['phot_g_mean_mag']:5.2f} {s['bp_rp']:.2f} {s['off']:5.2f} {ok[i]:5.2f} {jk[i]:5.2f} {V[i]:4.0f} | {p['phot_g_mean_mag']:5.2f} {p['bp_rp']:.2f} {p['off']:5.2f} {p['mh']:5.2f} | {gl[i]:3.0f} {b['sep']:5.1f} {s['ruwe']:.2f} {xGK[i]:5.2f}")
