import sys, urllib.request, urllib.parse
for c in sys.argv[1:]:
    u="https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source="+urllib.parse.quote(c,safe="/")+"&-c=137.61935-48.92356&-c.rs=8&-out.all&-out.add=_r&-out.max=4"
    try: L=urllib.request.urlopen(u,timeout=60).read().decode("utf8","replace").split("\n")
    except Exception as e: print(c,"ERR",e); continue
    i=0
    while i<len(L):
        if L[i].startswith("#"):
            if L[i].startswith(("#Name","#Title")): print(L[i][:150])
            i+=1; continue
        if i+2<len(L) and L[i+2].startswith("---"):
            h=L[i].split("\t"); j=i+3
            while j<len(L) and L[j] and not L[j].startswith("#"):
                print("   "+"; ".join(f"{a}={b.strip()}" for a,b in zip(h,L[j].split("\t")) if b.strip())[:1300]); j+=1
            i=j
        else: i+=1
    sys.stdout.flush()
