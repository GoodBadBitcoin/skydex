import re, base64, struct, numpy as np
SZ={"long":("q",8),"int":("i",4),"short":("h",2),"float":("f",4),"double":("d",8),"boolean":("c",1),"unsignedByte":("B",1),"char":("c",1)}
def read(fn):
    s=open(fn,encoding="utf8").read(); F=[]
    for m in re.finditer(r"<FIELD([^>]*)>",s):
        a=dict(re.findall(r'(\w+)="([^"]*)"',m.group(1))); F.append((a["name"],a["datatype"],a.get("arraysize")))
    b=base64.b64decode(re.search(r"<STREAM[^>]*>(.*?)</STREAM>",s,re.S).group(1)); p=0; rows=[]; nb=(len(F)+7)//8
    while p<len(b):
        mask=b[p:p+nb]; p+=nb; r={}
        for k,(n,t,arr) in enumerate(F):
            f,z=SZ[t]; c=1
            if arr and "*" in arr: c=struct.unpack(">i",b[p:p+4])[0]; p+=4
            elif arr: c=int(arr)
            v=struct.unpack(">%d%s"%(c,f),b[p:p+c*z]); p+=c*z
            null=mask[k//8]>>(7-k%8)&1
            if arr: r[n]=np.array(v) if t!="boolean" else v
            else: r[n]=(None if null else (v[0] in (b"T",b"1",b"t") if t=="boolean" else v[0]))
        rows.append(r)
    return rows
