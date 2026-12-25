import sys
sys.path[:0]=['C:/Users/Matthew/Ron/KITT-dispatcher']
from tests.unit import traffic_sim as ts
from services.pi_services import traffic_planner as tp
tr,si,of=ts.planned('bd')
R=ts.Railway(tr,si,of,ts.cars(tr,dict(zip(ts.FULL,[c=='>' for c in sys.argv[1]])),int(sys.argv[2])),tp.Settings(beam=4,depth=6))
i=int(sys.argv[3])
for k in range(600):
    R.step(); c=R.cars[i]; w=R.last
    if k%40==0 or w.faults: print(k,[(c.name[:6],[s[0]+('>' if s[1] else '<') for s in c.path],round(c.head),round(c.v,1),c.seen[0],round(c.offset),round(c.since),[(x.step[0],int(x.granted),x.rank) for x in w.queue[c.name]][:5],w.advice[c.name].reason[:110]) for c in R.cars])
    if w.faults: print(w.faults); break
