import sys; sys.path.insert(0,'.')
from lists2 import *; import random
rnd=random.Random(77)
l=L()
def mixes(k,n):
    M=[''.join('<>'[(i>>b)&1] for b in range(k)) for i in range(2**k)]; rnd.shuffle(M); return [M[i%len(M)] for i in range(n)]
# own seeds from 1001 on, all combinations of directions
def add(c,demand,to,m,s0=1001):
    n=name(c); l.setups[n]=c; d=demand['kind']+str(demand.get('n',demand.get('perH')))
    for i,x in enumerate(m):
        l.jobs.append({'id':'|'.join([n,d,to or 'mix',x,str(s0+i)]),'s':n,'mix':x,'seed':s0+i,'demand':dict(demand,mixed=1) if not to else demand,'to':to,'cap':400,**({'warm':[1500,1500]} if demand.get('n')==1 else {})})
m4=mixes(4,32); m5=mixes(5,32)
B={'kind':'burst','n':24}
for c in range(1,7):
    add(cfg(2,c,'dump'),B,'',m4[:16]); add(cfg(3,c,'dump'),B,'',m5[:16 if c<4 else 32])
l.jobs.sort(key=lambda j:j['seed']); l.save('attack/a1.json')
