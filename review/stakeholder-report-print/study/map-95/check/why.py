import json,sys
n=int(sys.argv[2]) if len(sys.argv)>2 else 12;k=0
L=[(r,b) for r in map(json.loads,open(sys.argv[1])) for b in r['beers'] if (b['stand']+b['got']>=3 and b['slong']<3 if len(sys.argv)<4 else b['slong']>=float(sys.argv[3]))]
import collections
print(len(L),collections.Counter(tuple(b['by']) for r,b in L).most_common(12))
for r,b in sorted(L,key=lambda x:-x[1]['stand'])[:n]: print(r['case'][3:8],r['seed'],b['to'],b.get('train'),'t0',b['t0'],'got',b['got'],'stand',b['stand'],'slong',b['slong'],b['by'],'tot',b.get('total'),b.get('hist'),'\n   0:',r['at0'][:260],'\n   >',b.get('at','')[:300])
