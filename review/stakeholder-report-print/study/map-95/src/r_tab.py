"""tab.py <results...>: one line per variant: beers, minutes, standing, laps"""
import json,sys,collections as C
from st2 import pct
for f in sys.argv[1:]:
    g=C.OrderedDict()
    for l in open(f): r=json.loads(l); g.setdefault(r['case'].split('#')[-1],[]).append(r)
    for n,R in g.items():
        B=[b for r in R for b in r['beers']];T=[b['total']/60 for b in B if b.get('done')];N=max(1,len(B));h=sum(r['T'] for r in R)/3600
        q=lambda to:(lambda X:'%s %.1f/%.1f 0s %.0f%%'%(to,pct([b['total']/60 for b in X if b.get('done')],.5),pct([b['total']/60 for b in X if b.get('done')],.9),100*sum(b['slong']<3 for b in X)/max(1,len(X))))([b for b in B if b['to']==to])
        L=lambda k:'/'.join('%.1f'%(sum(r['laps'].get(t,0) for r in R)/h) if k=='l' else '%.0f'%(sum(r['dist'].get(t,0) for r in R)/h) for t in('fr','pa'))
        P=[r['ps'] for r in R if 'ps' in r]
        print('%-14s n %3d und %d | min %.1f/%.1f/%.1f | 0s %.1f%% <=60 %.1f%% max %d | %s | %s | laps/h %s m/h %s two+two %.0f%% | bad red %d touch %d dead %d | ms %.0f max %d maxst %d'%(n,len(B),len(B)-len(T),pct(T,.5),pct(T,.9),max(T or [0]),100*sum(b['slong']<3 for b in B)/N,100*sum(b['slong']<=60 for b in B)/N,max([b['slong'] for b in B] or [0]),q('b'),q('d'),L('l'),L('m'),100*sum(r['two'] for r in R)/3600/h,sum(r['red'] for r in R),sum(r['touch'] for r in R),sum(bool(r['dead']) for r in R),sum(p['ms'] for p in P)/max(1,sum(p['n'] for p in P)),max([p['max'] for p in P] or [0]),max([r['maxst'].get(k,0) for r in R for k in('fr','pa')])))
