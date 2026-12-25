import sys
sys.path[:0]=['C:/Users/Matthew/Ron/KITT-dispatcher']
from tests.unit import traffic_sim as ts
from services.pi_services import traffic_planner as tp
tr,si,of=ts.planned('bd'); L=[v[2] for v in ts.FULL.values()]
M=ts.planner(tr,si,tp.Settings()).movements
P=('ARRS','NM','NS','SM'); D=[True]*4
for rk in ((2,1,0,3),(3,0,1,2),(2,0,1,3),(1,0,2,3)):
    S=M.states(L,D,rk); print(rk,len(S),P in S,[(i,q) for i,q in M._ahead[(tuple(L),tuple(D),rk)].get(P,[])])
for i,(s,w) in enumerate(zip(P,(None,)*4)):
    for m in M._hops(L[i],s,True): print(i,s,m.to,m.way,M.rules.on_way((s,True),m.way))
