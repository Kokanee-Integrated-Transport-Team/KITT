import json,sys
from collections import Counter,defaultdict
sys.path.insert(0,'C:/Users/Matthew/Ron/out-2026-12-24/map-beer')
from stats import *
for f in sys.argv[1:]:
    g=defaultdict(list)
    for r in load(f'C:/Users/Matthew/Ron/out-2026-12-24/map-beer/{f}.jsonl'): g[r['case']].append(r)
    for k,Rr in g.items():
        B=[b for r in Rr for b in r['beers'] if b.get('done')]; o=summ(Rr)
        t=[next(x[1] for x in b['hist'] if x[0]==1) for b in B]; c=Counter()
        for b in B:
            for a,s in b['root'].items(): c[a]+=s/len(B)/60
        print(f,k,'med/p90/worst',mm(o['med']),mm(o['p90']),mm(o['worst']),'und',o['und'],'red',o['red'],'touch',o['touch'],'| loading<15s %d%%'%(100*sum(x<15 for x in t)/len(t)),'start %.1f'%(sum(t)/len(t)/60),'drive %.1f'%(o['drive']/60),'stand %.1f'%(o['wait']/60),'%.0f m'%(sum(b['d'] for b in B)/len(B)),'>=18: %d%%'%(100*sum(b['total']>=1080 for b in B)/len(B)))
        print('    ',[(a,round(s,1)) for a,s in c.most_common(9)])
