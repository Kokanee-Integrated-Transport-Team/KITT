"""result_check.py: the checker's own count, paired by start. Runs: r_one30 (30 s stops, new seeds), r_late30 (lift gives its notice 3 s late), r_four30 (four orders at once)"""
import json,os,collections as C,statistics as s
for f in ('one30','late30','four30'):
    if not os.path.exists('r_%s.jsonl'%f): continue
    G=C.defaultdict(dict)
    for l in open('r_%s.jsonl'%f): r=json.loads(l); b,v=r['case'].split('#'); G[b,r['seed']][v[-1]]=r
    V=sorted({v for g in G.values() for v in g}); G={k:g for k,g in G.items() if len(g)==len(V)}; print('==',f,len(G),'starts; same start:',all(len({g[v]['at0'] for v in V})==1 and len({json.dumps(g[v]['h0']) for v in V})==1 for g in G.values()))
    for v in V:
        d=[b['total']-a['total'] for g in G.values() for a,b in zip(g['0']['beers'],g[v]['beers'])]; m=C.Counter()
        for g in G.values(): m.update(g[v].get('mon',{}))
        x=[z[7]-z[5] for g in G.values() for z in g[v]['vis'] if z[2] and z[7]]
        print(' arms',v,'beers',len(d),'undelivered',sum(not b.get('done') for g in G.values() for b in g[v]['beers']),'added mean %+.2f max %+d, same second %d of %d'%(s.mean(d),max(d),sum(q==0 for q in d),len(d)),'| stop to first movement middle %.1f max %.1f'%(s.median(x),max(x)),'| monitor',dict(m),'red',sum(g[v]['red'] for g in G.values()),'touch',sum(g[v]['touch'] for g in G.values()),'dead',sum(bool(g[v]['dead']) for g in G.values()))
