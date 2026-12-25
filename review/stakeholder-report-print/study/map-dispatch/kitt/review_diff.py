import json,sys
sys.path.insert(0,'C:/Users/Matthew/Ron/KITT-dispatcher')
from services.pi_services import traffic_planner as tp
R=json.load(open('C:/Users/Matthew/Ron/out-2026-12-24/map-dispatch/kitt/review_raw.json')); tr={}
for r in R.values(): tr.update(r['track'])
for name,r in R.items():
    for i,c in enumerate(r['cases']):
        raw=dict(tr[c['stand']]); raw['short_only']={'N2':30}; MV=tp.Movements(tp.Track.from_dict(raw))
        I=tp.SearchInput.from_dict(c['input']); P=tp.Search(MV).plan(I); q=c['plan']
        got=[(m.train,m.to,m.forward,round(m.start,2),round(m.end,2),m.by) for m in P.moves]; want=[(m['train'],m['to'],m['forward'],round(m['start'],2),round(m['end'],2),m['by']) for m in q['seq']]
        if any(g[:3]!=w[:3] or g[5]!=w[5] or abs(g[3]-w[3])>.011 or abs(g[4]-w[4])>.011 for g,w in zip(got,want)) or len(got)!=len(want) or abs(P.cost-q['cost'])>.01:
            print(name,i,P.cost,q['cost'],'proof:',tp.prove(MV,I.runners,P.moves,c['input']['other'])); [print(g,w,'' if g==w else '<<') for g,w in zip(got,want)]; print(len(got),len(want))
