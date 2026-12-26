import sys; sys.argv=['x']
from model import *; import json
G=load('p2a,p2b')
R=lambda d:d['rule']+('TB' if 'TB' in d['add'] else '')
bad={k for k,v in G.items() if any(r.get('undel') or r.get('dead') for r in v)}
K=[]
for act in ACT[2]:
    g={k:v for k,v in G.items() if BY[k]['act']==act and BY[k]['beers']==2 and k not in bad and BY[k]['load']!='AA'}
    E=est(g); F=front(E,.15,.3); print(act,len(g),'->',len(F))
    for n in sorted(F,key=lambda n:price(BY[n])[1])[:12]: print('   ',n,price(BY[n])[1],round(E[n]['one'],2),round(E[n]['four'],2))
    K+=F
json.dump(K,open('runs/keep2.json','w'))
