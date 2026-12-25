"""batch.py <out.jsonl>: pending runs for 85 s, resumes. One order at 300 s, all 16 direction mixes, B and D; right of way as it is / without it / fixed routes."""
import sys,time,json,os,itertools
sys.path[:0]=['C:/Users/Matthew/Ron/KITT-dispatcher']
from concurrent.futures import ProcessPoolExecutor
OUT=sys.argv[1]
def one(a):
    v,mix,to,seed,T=a
    from tests.unit import traffic_sim as ts
    from services.pi_services import traffic_planner as tp
    tr,si,of=ts.planned('bd')
    class Yes(tp.Permission):
        def __init__(s): s.t=tp.rw.Topology(si)
        def ask(s,n,a,b):
            w=next((r for r in s.t.routes(a[0],tr.leaving(a)) if r.block==b[0]),None); return tp.Answer(bool(w),'',w.needs if w else ())
    S=tp.Settings(mode=tp.FIXED_ROUTES if v=='fixed' else tp.PICKS_ROUTES,beam=8,depth=9)
    c=ts.cars(tr,dict(zip(ts.FULL,[x=='>' for x in mix])),seed,signals=si,lines={'FREIGHT-01':'whole'},may_turn=('BEER-01','BEER-02') if v=='rwturn' else ())
    R=ts.Railway(tr,si,of,c,S,seed,gate=Yes() if v=='free' else None)
    t0=time.time(); pl=[]
    while R.now<300+T and not R.unsafe and time.time()-T1<88:
        if R.now==300: R.order(1,to)
        n=R.last.plans if R.last else 0; q=time.time(); R.step(); q=time.time()-q
        if R.last.plans>n: pl.append(q)
        if R.delivered: break
    if not (R.delivered or R.now>=300+T or R.unsafe): return None
    return dict(v=v,mix=''.join(mix),to=to,seed=seed,min=round(R.delivered[1]/60,2) if R.delivered else None,unsafe=R.unsafe[:1],still=R.longest_still,refused=R.refusals,plans=R.last.plans,fail=R.last.failures,opp=R.opposed/R.now,two=R.two/R.now,mh=[c.run/36.1/R.now*3600 for c in R.cars],longest=[c.longest for c in R.cars],ps=sum(pl)/max(1,len(pl)),pm=max(pl or [0]),turns=R.turns)
T1=time.time()
if __name__=='__main__':
    done={(r['v'],r['mix'],r['to'],r['seed']) for r in map(json.loads,open(OUT))} if os.path.exists(OUT) else set()
    todo=[(v,''.join(m),to,s,1800) for s in map(int,os.environ.get('SEEDS','31,32').split(',')) for to in 'BD' for v in os.environ.get('V','rw,free,fixed').split(',') for m in itertools.product('><',repeat=4)]
    todo=[t for t in todo if t[:4] not in done]
    with ProcessPoolExecutor(16) as ex:
        n=0
        for f in [ex.submit(one,t) for t in todo[:int(sys.argv[2]) if len(sys.argv)>2 else 48]]:
            r=f.result()
            if r: open(OUT,'a').write(json.dumps(r)+'\n'); n+=1
    R=[json.loads(l) for l in open(OUT)]; print(n,'new, left',len(todo)-n,'%.0f s'%(time.time()-T1))
    q=lambda a,p: sorted(a)[min(len(a)-1,int(p*len(a)))]
    for v in ('rw','free','fixed'):
        for to in ('B','D','BD'):
            X=[r for r in R if r['v']==v and r['to'] in to]; A=[r['min'] if r['min'] is not None else 99 for r in X]
            if X: print(v,to,len(X),'min median %.1f p90 %.1f worst %.1f'%(q(A,.5),q(A,.9),max(A)),'undelivered',sum(r['min'] is None for r in X),'unsafe',sum(bool(r['unsafe']) for r in X),'refusals %.1f'%(sum(r['refused'] for r in X)/len(X)),'long m/h %.0f'%(sum(sum(r['mh'][2:])/2 for r in X)/len(X)),'opp %.0f%% two %.0f%%'%(100*sum(r['opp'] for r in X)/len(X),100*sum(r['two'] for r in X)/len(X)),'still %d'%max(r['still'] for r in X),'plan s %.2f max %.1f'%(sum(r['ps'] for r in X)/len(X),max(r['pm'] for r in X)))
