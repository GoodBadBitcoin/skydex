import numpy as np
def read(fn):
    b=open(fn,"rb").read(); p=0; out=[]
    while p<len(b):
        h={}; 
        while True:
            blk=b[p:p+2880].decode("ascii","replace"); p+=2880; end=False
            for i in range(0,2880,80):
                c=blk[i:i+80]
                if c.startswith("END"): end=True; break
                if c[8:10]=="= ": h[c[:8].strip()]=c[10:].split(" /")[0].strip().strip("'").strip()
            if end: break
        n=int(h.get("NAXIS",0)); size=0
        if n: size=abs(int(h["BITPIX"]))//8*int(np.prod([int(h["NAXIS%d"%i]) for i in range(1,n+1)]))+int(h.get("PCOUNT",0))
        if h.get("XTENSION","").startswith("BINTABLE"):
            dt=[]
            for i in range(1,int(h["TFIELDS"])+1):
                f=h["TFORM%d"%i]; rep=int(f[:-1] or 1); k={"D":">f8","E":">f4","J":">i4","K":">i8","I":">i2","B":"u1","L":"S1","A":"S%d"%rep}[f[-1]]
                dt.append((h["TTYPE%d"%i],k) if f[-1]=="A" or rep==1 else (h["TTYPE%d"%i],k,(rep,)))
            out.append((h,np.frombuffer(b[p:p+int(h["NAXIS1"])*int(h["NAXIS2"])],dtype=np.dtype(dt))))
        else: out.append((h,None))
        p+=(size+2879)//2880*2880
    return out
