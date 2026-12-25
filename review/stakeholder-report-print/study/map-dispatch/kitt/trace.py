import sys
sys.path[:0]=['C:/Users/Matthew/Ron/KITT-dispatcher']
from tests.unit import traffic_sim as ts
from services.pi_services import traffic_planner as tp
v,mix,to,seed,a,b=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6])
tr,si,of=ts.planned('bd'); S=tp.Settings(mode=tp.FIXED_ROUTES if v=='fixed' else tp.PICKS_ROUTES,beam=8,depth=9)
R=ts.Railway(tr,si,of,ts.cars(tr,dict(zip(ts.FULL,[x=='>' for x in mix])),seed,signals=si,lines={'FREIGHT-01':'whole'}),S,seed)
old=None
while R.now<b and not R.delivered:
    if R.now==300: R.order(1,to)
    R.step()
    st=[(c.name[0]+c.name[-1],c.path[-1][0]+('>' if c.path[-1][1] else '<'),'/'.join(x.step[0]+('+' if x.granted else '')+str(x.rank) for x in R.last.queue[c.name][:7])) for c in R.cars]
    k=[(x[1],'+'.join(y for y in x[2].split('/') if '+' in y)) for x in st],R.last.failures,tuple(sorted(R.last.refused))
    if R.now>=a and k!=old: old=k; print(int(R.now),'p',R.last.plans,'f',R.last.failures,st,{n[0]+n[-1]:(r.section,r.behind) for n,r in R.last.refused.items()})
