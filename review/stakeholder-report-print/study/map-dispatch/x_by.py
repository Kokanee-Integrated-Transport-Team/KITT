import json,sys,collections as C
from st2 import pct
import re
k=eval(sys.argv[2]) if len(sys.argv)>2 else (lambda r:r['case'])
g=C.OrderedDict()
for l in open(sys.argv[1]):
    r=json.loads(l); g.setdefault(k(r),[]).append(r)
for n,R in g.items():
    B=[b for r in R for b in r['beers']];T=[b['total']/60 for b in B if b.get('done')];N=max(1,len(B));P=[r['ps'] for r in R if 'ps' in r]
    e=[abs(b['pred'][0][1]-b['total'])/b['total']*100 for b in B if b.get('pred') and b.get('done')]
    print('%-22s beers %3d und %d min %.1f/%.1f/%.1f  0s %d%% <=60 %d%% max %d s | red %d touch %d dead %d | first forecast off median %.0f%% p90 %.0f%% | plan %.1f max %d none %d rej %d'%(n,len(B),len(B)-len(T),pct(T,.5),pct(T,.9),max(T or [0]),100*sum(b['slong']<3 for b in B)/N,100*sum(b['slong']<=60 for b in B)/N,max([b['slong'] for b in B] or [0]),sum(r['red'] for r in R),sum(r['touch'] for r in R),sum(bool(r['dead']) for r in R),pct(e,.5) if e else -1,pct(e,.9) if e else -1,sum(p['ms'] for p in P)/max(1,sum(p['n'] for p in P)),max([p['max'] for p in P] or [0]),sum(p['none'] for p in P),sum(p['rej'] for p in P)))
