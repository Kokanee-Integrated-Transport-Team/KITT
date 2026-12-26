# speed of the search of the real control program (Python, copy): movements tried per second of processor time, on the 47 stored cases
import sys,json,time,os,pathlib
D=pathlib.Path(__file__).parent;sys.path.insert(0,str(D))
src=(D/'services/pi_services/traffic_planner.py').read_text(encoding='utf-8')
if 'TRIED' not in src:
    src=src.replace("        if best is None:\n            return None\n        chain:","        global TRIED\n        TRIED += tried\n        if best is None:\n            return None\n        chain:",1)+"\n\nTRIED = 0\n";(D/'services/pi_services/traffic_planner.py').write_text(src,encoding='utf-8')
from services.pi_services import traffic_planner as tp
raw=json.loads((D/'track.json').read_text(encoding='utf-8'));cases=json.loads((D/'cases.json').read_text(encoding='utf-8'))['cases']
raw_track=lambda c:{**raw,**raw['configs'][c]}
M={c:tp.Movements(tp.Track.from_dict(raw_track(c))) for c in {c['config'] for c in cases}}
rows=[]
for rep in range(2):
    for c in cases:
        g=tp.SearchInput.from_dict(c['input']);s=tp.Search(M[c['config']]);tp.TRIED=0;a=time.process_time();s.plan(g);b=time.process_time();s.plan(g);d=time.process_time();rows.append((tp.TRIED/2,b-a,d-b,g.beam))
    t=rows[-len(cases):];print('cases',len(t),'movements tried: mean',round(sum(r[0] for r in t)/len(t)),'most',max(r[0] for r in t),'| per second: fresh search',round(sum(r[0] for r in t)/sum(r[1] for r in t)),', second time (tables kept)',round(sum(r[0] for r in t)/sum(r[2] for r in t)),flush=True)
