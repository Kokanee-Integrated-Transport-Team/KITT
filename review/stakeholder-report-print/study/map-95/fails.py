"""fails.py <file> <variant>: every beer that stood: case, seed, place, wait, state at the order"""
import json,sys
for l in open(sys.argv[1]):
    r=json.loads(l)
    if sys.argv[2]!=r['case'].split('#')[-1]: continue
    for b in r['beers']:
        if b['slong']>=3: print(r['case'][3:8],r['seed'],b['to'],b.get('train'),'slong',b['slong'],b['by'],'tot',b.get('total'),'hist',b.get('hist'),'\n    0:',r['at0'][:330] if b['t0']==0 else '','\n    >',b.get('at','')[:300],'\n    pk',r['ps'].get('pk'),'pred',b.get('pred',[])[:40:4])
