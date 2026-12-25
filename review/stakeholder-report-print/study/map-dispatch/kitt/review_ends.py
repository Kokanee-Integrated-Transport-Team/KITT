import sys
sys.path.insert(0,'C:/Users/Matthew/Ron/KITT-dispatcher')
from concurrent.futures import ProcessPoolExecutor
def one(a):
    e,mix,seed=a
    from tests.unit import traffic_sim as ts
    from services.pi_services import traffic_planner as tp
    tr,si,of=ts.planned('bd')
    c=ts.cars(tr,dict(zip(ts.FULL,[x=='>' for x in mix])),seed,signals=si,errors={n:(1+e if k%2 else 1-e) for k,n in enumerate(ts.FULL)})
    R=ts.Railway(tr,si,of,c,tp.Settings(beam=4,depth=6),seed,end_stops=False).run(500)
    return e,R.unsafe[:1],R.now
if __name__=='__main__':
    J=[(e,m,s) for e in (0,.05,.1,.3) for m in ('><><','>>><','<<>>','>>>>') for s in (1,2)]
    with ProcessPoolExecutor(10) as ex: X=list(ex.map(one,J))
    for e in (0,.05,.1,.3):
        U=[x for x in X if x[0]==e and x[1]]; print('speed error',e,'runs that ended unsafe',len(U),'of 8',U[:2])
