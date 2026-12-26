"""BEER-02 of the worked example again, once exact and once 10 % slower than its speed table: what the detectors show, what the
planner calculates from them, and which track it holds. Writes state.json."""
import sys, os; H='C:/Users/Matthew/Ron/out-2026-12-24/how-examples/dispatcher'; sys.path.insert(0,H); os.chdir(H)
from lib import *
MIX,SEED='<<><',102
track,signals,of=sim.planned('bd'); N=['BEER-01','BEER-02','FREIGHT-01','PASS-01']
def go(err,secs):
    LOG.clear()
    cars=sim.cars(track,dict(zip(N,(c=='>' for c in MIX))),SEED,signals=None,tested=N[:2],lines={'FREIGHT-01':'whole'})
    r=sim.Railway(track,signals,of,cars,tp.Settings(dwell=30),gate=AnyFreeWay(track,signals))
    for _ in range(700): LOG['all']=[]; r.step()
    r.cars[1].error=err; r.order(1,'D'); t0=r.now; rows=[]; box={}
    real=r.planner._release
    def rel(snap,work,faults,out,perm):
        before={n:(tuple(w.path),w.head,w.sure,w.late) for n,w in work.items()}
        a=real(snap,work,faults,out,perm)
        box['w']={n:dict(path=before[n][0],head=before[n][1],sure=before[n][2],late=before[n][3],held=sorted(r.planner._held(w)),queue=[(x.step,x.rank,x.granted) for x in w.queue][:8],go=a[n].go,why=a[n].reason,mph=a[n].mph) for n,w in work.items()}
        return a
    r.planner._release=rel
    while r.now<t0+secs:
        t=r.now-t0; true=[(c.path[-1],c.head,sorted(c.covers),c.seen,c.offset,c.since,c.v) for c in r.cars]
        LOG['all']=[]; r.step(); rows.append(dict(t=t,true=true,w=box['w']))
    r.planner._release=real
    return dict(rows=rows,delivered=r.delivered,unsafe=r.unsafe)
out={'exact':go(1.0,430),'slow':go(.9,460)}
json.dump(out,open('state.json','w')); print({k:(v['delivered'],v['unsafe']) for k,v in out.items()})
