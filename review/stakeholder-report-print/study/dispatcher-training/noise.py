import json,statistics as s,collections,math
def L(f):
    o={}
    for l in open(f):
        r=json.loads(l)
        if 'exc' in r: continue
        o[(r['s'],r['id'])]=r
    return o
b=L('r_base3.jsonl')
c=collections.defaultdict(list)
for (k,i),r in b.items(): c[i.split('|')[2]].append(r)
for k,v in c.items(): print(k,len(v),'ms',round(s.mean(r['ms'] for r in v)),'pn',round(s.mean(r['pn'] for r in v)),'pms',round(s.mean(r['pms'] for r in v)),'pmax',max(r['pmax'] for r in v),'W',round(s.mean(r['W'] for r in v)))
g=L('r_gik.jsonl');k=L('r_rank.jsonl')
def cost(r): 
    T=[3600 if x[2]<0 else x[2] for x in r['b']]; return s.mean(T)
for name,o in(('gik',g),('rank',k)):
    d=collections.defaultdict(list)
    for (n,i),r in o.items():
        q=b.get(('today',i)); 
        if q and r['b']: d[(n,i.split('|')[2])].append((cost(r)-cost(q)))
    for a,v in d.items(): print(name,a,len(v),'mean',round(s.mean(v)),'sd',round(s.pstdev(v)))
