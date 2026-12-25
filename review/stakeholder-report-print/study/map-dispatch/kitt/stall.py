import sys
sys.path[:0]=['C:/Users/Matthew/Ron/KITT-dispatcher']
from tests.unit import traffic_sim as ts
from services.pi_services import traffic_planner as tp
v,mix,to,seed=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4])
tr,si,of=ts.planned('bd'); S=tp.Settings(mode=tp.FIXED_ROUTES if v=='fixed' else tp.PICKS_ROUTES,beam=8,depth=9)
R=ts.Railway(tr,si,of,ts.cars(tr,dict(zip(ts.FULL,[x=='>' for x in mix])),seed,signals=si,lines={'FREIGHT-01':'whole'}),S,seed)
while R.now<4000 and not R.delivered and R.still<int((sys.argv+["150"])[5] if len(sys.argv)>5 else 150):
    if R.now==300: R.order(1,to)
    R.step()
print(mix,to,'t',R.now,'orders',[(o.stage,o.train) for o in R.orders],'plans',R.last.plans,'fail',R.last.failures,'valid',R.last.valid,'faults',R.last.faults)
for c in R.cars:
    a=R.last.advice[c.name]; print(' ',c.name,[s[0]+('>' if s[1] else '<') for s in c.path],round(c.head),'go' if a.go else 'hold',a.reason[:230],[(x.step[0],int(x.granted),x.rank) for x in R.last.queue[c.name]][:4],R.last.refused.get(c.name))
print('  ',[n[:160] for n in R.notices[-5:]])
