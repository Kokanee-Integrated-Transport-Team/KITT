import sys; sys.path.insert(0,'C:/Users/Matthew/Ron/out-2026-12-24/how-examples/dispatcher')
from lib import *
import time
track,signals,of=sim.planned('bd'); mv=tp.Movements(track)
c=json.load(open(sim.DATA/'cases.json'))['cases']; ok=0; n=0; ts=[]
for x in c:
    if x['config']!='bd' or n>=12: continue
    n+=1; g=tp.SearchInput.from_dict(x['input']); t=time.time(); p=tp.Search(mv).plan(g); ts.append(time.time()-t)
    q=x['plan']; a=[(m.train,m.to,round(m.start,2)) for m in p.moves] if p else None; b=[(m['train'],m['to'],round(m['start'],2)) for m in q['seq']] if q else None
    ok+= a==b
    print(x['name'],LOG['last']['tried'],len(LOG['last']['depth']),round(ts[-1],2),a==b)
print(ok,n)
