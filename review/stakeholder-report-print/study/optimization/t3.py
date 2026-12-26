from space import *; import json,random
J=[];S={}
random.seed(5)
for p in (1,2,3):
    D=designs(p)
    for d in random.sample(D,min(len(D),6 if p==1 else 24 if p==2 else 40)):
        n=name(d); S[n]=setup(d); m={1:['>','<'] if d['way']!='opp' else ['><','<>'],2:['>','<'],3:['><><','<>><']}[p]
        for i,x in enumerate(m): J.append(dict(id=f'{n}|{x}|{82001+i}',s=n,mix=x+('>' if d['beers']==3 else ''),seed=82001+i,demand=dict(kind='sb',n=2,m=4),to=''))
json.dump(dict(setups=S,jobs=J),open('runs/t3.json','w')); print(len(J))
