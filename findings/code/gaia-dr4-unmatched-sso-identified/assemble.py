import json, math, re, csv, collections
def radec(m):
    h,mi,s=m[1].split(':'); ra=15*(float(h)+float(mi)/60+float(s)/3600)
    g=re.match(r"([+-]?)(\d+) (\d+)'([\d.]+)", m[2]); de=(float(g[2])+float(g[3])/60+float(g[4])/3600)*(-1 if g[1]=='-' else 1)
    return ra,de
def off(m,x):
    ra,de=radec(m); return ((ra-float(x['ra']))*math.cos(math.radians(de))*3600,(de-float(x['dec']))*3600)
def mg(m):
    try: return float(re.sub('[A-Za-z]','',m[6]))
    except: return None
def comoving(j):
    """best known object present at both ends: (drift arcsec/day, name, offset arcsec, dmag)"""
    if [x['status'] for x in j]!=['ok','ok']: return 'error'
    span=float(j[1]['epoch'])-float(j[0]['epoch']); s=[{m[0]:m for m in x['matches']} for x in j]; c=[]
    for k in s[0]:
        if k in s[1]:
            a=off(s[0][k],j[0]); b=off(s[1][k],j[1]); m=mg(s[0][k])
            c.append((math.hypot(a[0]-b[0],a[1]-b[1])/span,k,math.hypot(*a),abs(m-float(j[0]['g'])) if m else 9))
    c=[x for x in c if x[0]<8 and x[3]<1.3]
    return min(c) if c else None
B=collections.OrderedDict()
for r in csv.DictReader(open('unmatched_bundles.csv')): B.setdefault(r['number_mp'],[]).append(r)
ident={}; status={}
for fn in ('multi.jsonl','wide.jsonl'):
    for l in open(fn,encoding='utf-8'):
        d=json.loads(l); c=comoving(d['jpl'])
        if c=='error': status.setdefault(d['bundle'],'error'); continue
        if c: ident[d['bundle']]=(c[1],round(c[2],1),round(c[0],1)); status[d['bundle']]='known'
        elif status.get(d['bundle'])!='known': status[d['bundle']]='none'
orb={json.loads(l)['bundle']:json.loads(l).get('orbit') for l in open('multi.jsonl',encoding='utf-8')}
# SkyBoT close matches for all bundles
for l in open('bundles_first.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r['best'] and r['best'][0]['sep']<10 and r['bundle'] not in ident:
        b=r['best'][0]
        try: ok=abs(float(b['mv'])-float(r['g']))<1.3
        except: ok=False
        if ok: ident[r['bundle']]=((b['num']+' ' if b['num']!='-' else '')+b['name'],b['sep'],None); status[r['bundle']]='known'
# links
par={}
def find(x):
    par.setdefault(x,x)
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
links=[json.loads(l) for l in open('link.jsonl') if json.loads(l)['rms_arcsec']<0.15]
for r in links: par[find(r['a'])]=find(r['b'])
G=collections.defaultdict(list)
for k in B:
    if len(B[k])>=4 or k in par: G[find(k)].append(k)
objs=[]
for g,ks in G.items():
    ids={ident[k][0] for k in ks if k in ident}
    ep=[float(r['epoch']) for k in ks for r in B[k]]
    objs.append(dict(bundles=ks, n=sum(len(B[k]) for k in ks), arc=round(max(ep)-min(ep),2), ids=sorted(ids),
        st=('known' if ids else ('error' if any(status.get(k)=='error' for k in ks) and not any(status.get(k)=='none' for k in ks) else 'none')),
        dec=round(float(B[ks[0]][0]['dec']),1), ep=round(min(ep),1), g=B[ks[0]][0]['approx_g_mag']))
json.dump(objs,open('objects.json','w'),indent=1)
c=collections.Counter(o['st'] for o in objs); print('objects',len(objs),c, 'links',len(links))
print('conflicting ids:',[o for o in objs if len(o['ids'])>1])
print('\nKNOWN'); 
for o in sorted([o for o in objs if o['st']=='known'],key=lambda o:-o['n']): print(' ',o['ids'][0],'| det',o['n'],'| bundles',len(o['bundles']),'| arc',o['arc'],'|',[ident[k][1:] for k in o['bundles'] if k in ident][0])
print('\nNONE')
for o in sorted([o for o in objs if o['st']!='known'],key=lambda o:-o['arc']): print(' ',o['st'],o['bundles'],'det',o['n'],'arc',o['arc'],'dec',o['dec'],'epoch',o['ep'],'G',o['g'])
