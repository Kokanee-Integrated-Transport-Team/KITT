import json,sys,time
sys.path.insert(0,'C:/Users/Matthew/Ron/KITT-dispatcher')
from services.pi_services import traffic_planner as tp
R=json.load(open('C:/Users/Matthew/Ron/out-2026-12-24/map-dispatch/kitt/review_raw.json'))
tr={}
for r in R.values(): tr.update(r['track'])
MV={}; bad=n=0
for name,r in R.items():
    for c in r['cases']:
        k=c['stand']
        if k not in MV:
            raw=dict(tr[k]); raw['short_only']={'N2':30}; MV[k]=tp.Movements(tp.Track.from_dict(raw))
        I=tp.SearchInput.from_dict(c['input']); a=time.time(); P=tp.Search(MV[k]).plan(I); b=time.time()-a; n+=1
        q=c['plan']; got=[(m.train,m.to,m.forward,[list(s) for s in m.way]) for m in P.moves] if P else None; want=[(m['train'],m['to'],m['forward'],m['way']) for m in q['seq']] if q else None
        ok=got==want and (q is None or abs(P.cost-q['cost'])<.01 and all(abs(x.start-y['start'])<.01 and abs(x.end-y['end'])<.01 and x.by==y['by'] for x,y in zip(P.moves,q['seq'])))
        bad+=not ok
        print(name,'OK' if ok else 'DIFF','%.2f s'%b, P and round(P.cost,3), q and q['cost'], len(got or []))
print(bad,'of',n)
