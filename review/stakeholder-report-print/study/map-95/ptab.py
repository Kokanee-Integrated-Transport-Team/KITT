import json,sys,collections as C
from st2 import pct
g=C.OrderedDict()
for f in sys.argv[1:]:
  for l in open(f): r=json.loads(l); g.setdefault(r['case'],[]).append(r)
for k,R in g.items():
    B=[b for r in R for b in r['beers']];T=[b['total']/60 for b in B if b.get('done')];h=sum(r['T'] for r in R)/3600
    print('%-18s'%k,len(B),'und',len(B)-len(T),'%.1f/%.1f/%.1f'%(pct(T,.5),pct(T,.9),max(T)),'0s %.0f%%'%(100*sum(b['slong']<3 for b in B)/len(B)),'<=60 %.0f%%'%(100*sum(b['slong']<=60 for b in B)/len(B)),'max',max(b['slong'] for b in B),'red',sum(r['red'] for r in R),'touch',sum(r['touch'] for r in R),'dead',sum(bool(r['dead']) for r in R),'freight m/h %.0f'%(sum(r['dist'].get('fr',0) for r in R)/h),'maxstand',max(r['maxst'].get('fr',0) for r in R),dict(C.Counter(b['to'] for b in B)))
