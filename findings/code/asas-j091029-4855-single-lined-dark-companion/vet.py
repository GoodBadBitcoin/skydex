import json, subprocess, csv, numpy as np, twins, memguard, os
memguard.start(3.0,1.0)
d=twins.load(); C=json.load(open("candidates.json")); idx={int(s):k for k,s in enumerate(d["source_id"])}
best={}
for r in C:
    if r["s"]["id"] not in best or r["D"]<best[r["s"]["id"]]["D"]: best[r["s"]["id"]]=r   # keep the more cautious D
cid=[int(s) for s in best]; ci=np.array([idx[s] for s in cid])
rng=np.random.default_rng(2); c=d["bp_rp"]
norm=np.where((d["parallax"]>8)&(d["ruwe"]<1.2)&(c>0.5)&(c<3.2)&(d["phot_g_mean_mag"]<16)&(d["phot_g_mean_mag"]>8))[0]
ctl=rng.choice(norm,8000,replace=False); allidx=np.r_[ci,ctl]
dt=-17.5 # to epoch 2000 for 2MASS
def xm(tab,cols,out,dt,rad):
    if not os.path.exists(out):
        with open(out+".part","w",encoding="utf8") as fo:
            for p in range(0,len(allidx),1500):
                with open("xm/in.tbl","w",newline="\n") as f:
                    f.write("|sid                   |ra          |dec         |\n|char                  |double      |double      |\n")
                    for k in allidx[p:p+1500]:
                        ra=(d["ra"][k]+d["pmra"][k]*dt/3.6e6/np.cos(np.radians(d["dec"][k])))%360; de=d["dec"][k]+d["pmdec"][k]*dt/3.6e6
                        f.write(" %-22s %12.7f %12.7f\n"%("s%d"%d["source_id"][k],ra,de))
                q=("SELECT u.sid, u.ra AS ura, u.dec AS udec, t.ra, t.dec, %s FROM %s t, TAP_UPLOAD.u u WHERE CONTAINS(POINT('ICRS',t.ra,t.dec),CIRCLE('ICRS',u.ra,u.dec,%.6f))=1"%(cols,tab,rad/3600))
                r=subprocess.run(["curl","-s","-m","280","-F","QUERY="+q,"-F","FORMAT=csv","-F","UPLOAD=u,param:tb","-F","tb=@xm/in.tbl","https://irsa.ipac.caltech.edu/TAP/sync"],capture_output=True,text=True,check=True).stdout
                if not r.startswith("sid"): raise SystemExit(r[:600])
                fo.write(r if p==0 else r.split("\n",1)[1])
        os.replace(out+".part",out)
    b={}
    for r in csv.DictReader(open(out)):
        s=int(r["sid"][1:]); r["sep"]=np.hypot((float(r["ra"])-float(r["ura"]))*np.cos(np.radians(float(r["dec"]))),float(r["dec"])-float(r["udec"]))*3600
        if s not in b or r["sep"]<b[s]["sep"]: b[s]=r
    print(tab,"matched",len(b),"candidates matched",sum(s in b for s in cid),flush=True); return b
tm=xm("fp_psc","t.j_m,t.h_m,t.k_m,t.ph_qual,t.cc_flg,t.bl_flg","xm/tmass.csv",-17.5,2)
wi=xm("allwise_p3as_psd","t.w1mpro,t.w2mpro,t.w3mpro,t.w4mpro,t.w3snr,t.w4snr,t.cc_flags,t.ext_flg,t.ph_qual","xm/allwise.csv",-7,3)
json.dump({"cid":cid,"ctl":[int(d["source_id"][k]) for k in ctl]},open("xm/ids.json","w"))

F=lambda x: float(x) if x not in ("","null") else np.nan
def col(b,ids,k): return np.array([F(b[s][k]) if s in b else np.nan for s in ids])
G=d["phot_g_mean_mag"]; ctlid=[int(d["source_id"][k]) for k in ctl]
def ok2(ids): return np.array([s in tm and tm[s]["ph_qual"][0] in "ABC" and tm[s]["ph_qual"][2] in "ABC" for s in ids])
Kn=col(tm,ctlid,"k_m"); Jn=col(tm,ctlid,"j_m"); good=ok2(ctlid)&np.isfinite(Kn)
gr=np.arange(0.5,3.21,0.1)
def med(y): return np.array([np.median(y[good&(np.abs(c[ctl]-g)<0.07)]) for g in gr])
rGK=med(G[ctl]-Kn); rJK=med(Jn-Kn)
eGK=(G[ctl]-Kn)-np.interp(c[ctl],gr,rGK); print("control scatter G-Ks (1.48 MAD)",1.48*np.nanmedian(np.abs(eGK[good])))
Kc,Jc=col(tm,cid,"k_m"),col(tm,cid,"j_m"); g2=ok2(cid)
xGK=(G[ci]-Kc)-np.interp(c[ci],gr,rGK); xJK=(Jc-Kc)-np.interp(c[ci],gr,rJK)
# nearest brighter neighbour inside the sample
P=twins.xyz(d["ra"],d["dec"]); gl=[]
for k in ci:
    s=np.linalg.norm(P-P[k],axis=1)*206264.806; m=(s>0)&(s<60)&(G<G[k]-2); gl.append((s[m].min() if m.any() else 99, ))
gl=np.array(gl)[:,0]
near=gl<10
print("unique candidate stars",len(cid),"| glare suspects",near.sum(),"| left",(~near).sum())
l=~near; print("left with good 2MASS",(l&g2).sum(),"| too red in G-Ks (>0.3)",(l&g2&(xGK>.3)).sum(),"| consistent (|x|<=0.3)",(l&g2&(np.abs(xGK)<=.3)).sum(),"| too blue",(l&g2&(xGK<-.3)).sum())
w1,w3,w3s=col(wi,cid,"w1mpro"),col(wi,cid,"w3mpro"),col(wi,cid,"w3snr")
out=[]
for q in np.argsort([-best[str(s)]["D"] for s in cid]):
    r=best[str(cid[q])]; out.append({**r,"glare":float(gl[q]),"good2m":bool(g2[q]),"xGK":float(xGK[q]),"xJK":float(xJK[q]),"KW1":float(Kc[q]-w1[q]),"W1W3":float(w1[q]-w3[q]),"w3snr":float(w3s[q])})
json.dump(out,open("vetted.json","w"),indent=1)
def show(m,t,n=45):
    print("\n"+t); print("   D  sep glare |            star id     G  col    MG  off  plx  ruwe ipd  AG  [M/H] | xGK   xJK  K-W1 W1-W3 w3snr | comp G col off [M/H]")
    for o in [o for o in out if m(o)][:n]:
        s,p=o["s"],o["c"]; print(f"{o['D']:5.2f} {o['sep']:5.1f} {o['glare']:4.0f} | {s['id']:>19} {s['phot_g_mean_mag']:5.2f} {s['bp_rp']:.2f} {s['MG']:5.2f} {s['off']:5.2f} {s['parallax']:5.1f} {s['ruwe']:5.2f} {s['ipd_frac_multi_peak']:3.0f} {s['ag']:5.2f} {s['mh']:5.2f} | {o['xGK']:5.2f} {o['xJK']:5.2f} {o['KW1']:5.2f} {o['W1W3']:5.2f} {o['w3snr']:5.1f} | {p['phot_g_mean_mag']:5.2f} {p['bp_rp']:.2f} {p['off']:5.2f} {p['mh']:5.2f}")
show(lambda o:o["glare"]>=10 and o["good2m"] and abs(o["xGK"])<=.3,"NO GLARE, COLOURS CONSISTENT WITH GREY DIMMING")
show(lambda o:o["glare"]>=10 and not o["good2m"],"NO GLARE, NO GOOD 2MASS",25)
D=np.array([o["D"] for o in out if o["glare"]>=10 and o["good2m"] and abs(o["xGK"])<=.3]); print("count",len(D),"D>1:",(D>1).sum(),"D>1.5:",(D>1.5).sum())
print("peak GB",memguard.process()[1])
