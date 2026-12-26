"""The same moment and order as worked.py, but with the present rules of right_of_way in force."""
import sys; sys.path.insert(0,'C:/Users/Matthew/Ron/out-2026-12-24/how-examples/dispatcher')
from lib import *
import time
MIX,SEED='<<><',102
track,signals,of=sim.planned('bd'); N=['BEER-01','BEER-02','FREIGHT-01','PASS-01']
cars=sim.cars(track,dict(zip(N,(c=='>' for c in MIX))),SEED,signals=None,tested=N[:2],lines={'FREIGHT-01':'whole'})
r=sim.Railway(track,signals,of,cars,tp.Settings(dwell=30),gate=AnyFreeWay(track,signals))
for _ in range(700): LOG['all']=[]; r.step()
r2=sim.Railway(track,signals,of,r.cars,tp.Settings(dwell=30)); r2.now=r.now; r2.last=r.last; r2.points=r.points
t0=r2.now; r2.order(1,'D'); tr=[]; ev=[]; hold=[]; seen=len(r2.notices); T=time.time()
def rec(): tr.append((r2.now-t0,[(c.path[-1],round(c.head,1),round(c.v,2),c.car_first) for c in r2.cars]))
rec()
while r2.now<t0+470 and time.time()-T<240:
    LOG['all']=[]; r2.step(); rec()
    for x in r2.notices[seen:]: ev.append((r2.now-1-t0,x))
    seen=len(r2.notices)
    hold.append((r2.now-1-t0,{k:(a.go,a.reason) for k,a in r2.last.advice.items()}))
    json.dump(dict(trace=tr,events=ev,hold=hold,delivered=r2.delivered,stood=r2.stood,unsafe=r2.unsafe,refusals=r2.refusals),open('row.json','w'))
print(r2.now-t0,r2.delivered,r2.stood,r2.unsafe,r2.refusals)
for e in ev: print(e)
p={}
for t,h in hold:
    for k,v in h.items():
        if p.get(k)!=v and k!='PASS-01': print(int(t),k,v)
        p[k]=v
