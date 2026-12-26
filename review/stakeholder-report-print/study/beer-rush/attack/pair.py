"""pair.py base.jsonl ideas.jsonl: last beer of each idea against the base, same seeds"""
import json,sys,statistics as S,collections
def rd(p): return [json.loads(l) for l in open(p)]
def last(r): return max(x[10] for x in r['b'])/60 if r.get('b') and not r['dead'] and not r['undel'] else None
B={}; G=collections.OrderedDict(); X=[]
for p in sys.argv[1:]:
    for r in rd(p):
        f=r['id'].split('|'); w=f[0].split(); X.append(r); k=(' '.join(w[:3]),' '.join(w[3:]),f[1],f[2]); G.setdefault(k,{})[r['id'].split('|')[4]]=r
for k in sorted(G):
    g=G[k]; b=G.get((k[0],'dump',k[2],k[3]),{}); v=[last(r) for r in g.values()]; ok=[x for x in v if x is not None]
    d=[last(g[s])-last(b[s]) for s in g if s in b and last(g[s]) and last(b[s])]
    t=[x[1]/60 for r in g.values() for x in r['b']]; fst=S.mean(min(x[10] for x in r['b'])/60 for r in g.values() if r['b'])
    q=sorted(t); se=lambda a:S.stdev(a)/len(a)**.5 if len(a)>1 else 0
    au=[r.get('audit',{}) for r in g.values()]
    print('%-9s %-16s %-8s n%2d stuck %d | last %.1f+-%.1f max %.0f | typ %.1f p90 %.1f first %.1f | against base %s | red %d touch %d own %d audit bad %d'%(k[0],k[1],k[2]+k[3],len(v),len(v)-len(ok),S.mean(ok) if ok else 0,se(ok),max(ok or [0]),S.median(t),q[int(.9*len(q))-1],fst,'%+.1f+-%.1f (%d)'%(S.mean(d),se(d),len(d)) if d else '-',sum(r['red'] for r in g.values()),sum(r['touch'] for r in g.values()),sum(r['own'] for r in g.values()),sum(len(a.get('bad',[])) for a in au)))
