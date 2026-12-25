"""raw.json (from export.py) -> tests/data/planned-full-size/track.json and cases.json"""
import json
W='C:/Users/Matthew/Ron/KITT-dispatcher/tests/data/planned-full-size/'
R=json.load(open('C:/Users/Matthew/Ron/out-2026-12-24/map-dispatch/kitt/raw.json'))
tr={}
for r in R.values(): tr.update(r['track'])
keys=sorted(tr,key=len); names={k:n for k,n in zip(keys,['bd','bcdn','all'])}; T=tr[keys[-1]]; x=next(iter(R.values()))['extra']
C="""N1.B TW.trunk|TW.straight TN.straight|TW.diverging TL.diverging|TL.straight TN.diverging|N2.B TL.trunk|WW.A TN.trunk|WW.B FW.trunk|WT.A FW.straight|WQ.A FW.diverging|WT.B FE.straight|WQ.B FE.diverging|WE.A FE.trunk|WE.B TE.trunk|E1.A TE.straight|N2.A TE.diverging|E1.B K1.trunk|CM.A K1.straight|CR.A K1.diverging|CM.B K2.straight|CR.B K2.diverging|K2.trunk K3.trunk|NW.A K3.straight|NL.A K3.diverging|NW.B K4.straight|NL.B K4.diverging|S1.A K4.trunk|S1.B TS.trunk|ARRS.A TS.straight|TS.diverging CS.trunk|WC.A CS.straight|WB.A CS.diverging|WC.B CN.straight|WB.B CN.diverging|CN.trunk WY1.trunk|WY1.straight WY3.diverging|WY1.diverging WY2.diverging|WY2.straight WY3.straight|WY3.trunk N1.A|WY2.trunk P2.trunk|ARRS.B P3.trunk|SM.A P3.straight|SS.A P3.diverging|SM.B P4.straight|SS.B P4.diverging|UT.A P4.trunk|UT.B P1.trunk|NM.A P1.straight|NS.A P1.diverging|NM.B P2.straight|NS.B P2.diverging"""
line=lambda o: json.dumps(o,separators=(', ',': '))
top={'note':'PLANNED TEST DATA, NOT A BUILT TRACK. Exported from the KITT map page (Phase 3) for the traffic planner tests. Never load it as a layout.',
 'planned':'planned full-size layout from the map page, not built','units_per_m':36.1,'speed':T['speed'],'fast':T['fast'],'short_only':{'N2':30},'len':T['len'],'ends':T['ends'],'chunks':T['chunks'],'curve':{k:[round(v,4) for v in c] for k,c in T['curve'].items()},
 'loading':[['WT',x['SA']],['CR',round(x['CR'],4)]],'unloading':{k.upper():[s,round(x['UX'][k],4)] for k,s in dict(b='WE',c='WC',n='NL',d='SM').items()},
 'lines':x['lines']['never'],'line_cost':x['lines']['avoid'],'cost':{'WT':20,'NL':9,'CR':9,'WB':99,'NS':12,'SS':12},'cost_long':{'SM':14,'SS':0},
 'connections':[p.split() for p in C.split('|')],'turnouts_of':{'WY':['WY1','WY2','WY3']},
 'configs':{names[k]:{'stand':tr[k]['stand'],'links':tr[k]['links']} for k in keys}}
with open(W+'track.json','w',encoding='utf-8',newline='\n') as f:
    f.write('{\n'+',\n'.join('%s: %s'%(json.dumps(k),line(v) if k not in('chunks','configs','curve') else '{\n'+',\n'.join('  %s: %s'%(json.dumps(a),line(b)) for a,b in v.items())+'\n}') for k,v in top.items())+'\n}\n')
cs=[dict(name=f'{n} {i}',config=names[c['stand']],input=c['input'],plan=c['plan']) for n,r in R.items() for i,c in enumerate(r['cases'])]
with open(W+'cases.json','w',encoding='utf-8',newline='\n') as f:
    f.write('{"note": "PLANNED TEST DATA. Inputs of the map page planner and the plans it gave, for tests/unit/test_traffic_planner.py.",\n"cases": [\n'+',\n'.join(line(c) for c in cs)+'\n]}\n')
