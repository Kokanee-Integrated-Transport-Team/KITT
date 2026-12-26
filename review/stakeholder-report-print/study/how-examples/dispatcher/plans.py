"""Why each new plan of the worked example was made, how many movements were tried and when it expects the delivery. Writes plans.json."""
import sys, os, time; H='C:/Users/Matthew/Ron/out-2026-12-24/how-examples/dispatcher'; sys.path.insert(0,H); os.chdir(H)
from lib import *
MIX,SEED='<<><',102
track,signals,of=sim.planned('bd'); N=['BEER-01','BEER-02','FREIGHT-01','PASS-01']
cars=sim.cars(track,dict(zip(N,(c=='>' for c in MIX))),SEED,signals=None,tested=N[:2],lines={'FREIGHT-01':'whole'})
r=sim.Railway(track,signals,of,cars,tp.Settings(dwell=30),gate=AnyFreeWay(track,signals))
for _ in range(700): LOG['all']=[]; r.step()
r.order(1,'D'); t0=r.now; pa=r.last.planned_at; old=r.last.trigger; out=[]
nm=['orders','turning','trains','mode','blocked','faults','late','refused','rest','roaming','cans','reversing']
while r.now<t0+405:
    LOG['all']=[]; T=time.time(); t=r.now; r.step(); ms=1000*(time.time()-T)
    if r.last.planned_at!=pa:
        x=LOG['all'][-1]; d=[s.done for s in x['best'].at if s.done] if x.get('best') is not None else []
        out.append(dict(t=t-t0,why=[(n,str(a),str(b)) for n,a,b in zip(nm,old,r.last.trigger) if a!=b],tried=[y.get('tried') for y in LOG['all']],done=(d[0]+t-t0) if d else None,ms=round(ms),notices=r.last.notices)); pa=r.last.planned_at; old=r.last.trigger
mv=r.planner.movements; cnt={}
for n in N[:3]:
    L=sim.FULL[n][2]; cnt[n]=sum(len(mv.moves(L,s,f)) for s in track.stand for f in (True,False) if track.fits(s,L))
json.dump(dict(plans=out,moves=cnt),open('plans.json','w'))
for o in out: print(o['t'],o['tried'],o['done'] and round(o['done'],1),o['ms'],o['why'])
print(cnt)
