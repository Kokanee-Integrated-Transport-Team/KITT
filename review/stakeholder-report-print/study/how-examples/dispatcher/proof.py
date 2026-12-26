import sys; sys.path.insert(0,'C:/Users/Matthew/Ron/out-2026-12-24/how-examples/dispatcher')
from lib import *
import itertools,time
track,signals,of=sim.planned('bd'); mv=tp.Movements(track); N=['BEER-01','BEER-02','FREIGHT-01','PASS-01']
L=[sim.FULL[n][2] for n in N]; out={}
for n,l in zip(N,L): print(n,round(l/36.1,3),[s for s in track.stand if track.fits(s,l)])
tot={}
for mix in itertools.product((True,False),repeat=4):
    t=time.time(); ok=mv.states(L,mix); a=mv._ahead[(tuple(L),mix,())]; 
    stuck=[p for p in a if not a[p]]; e=sum(len(v) for v in a.values())
    some=[p for p in a if p not in ok and a[p]]
    tot[''.join('>' if m else '<' for m in mix)]=(len(a),e,len(ok),len(stuck),len(some),round(time.time()-t,2))
    if mix==(False,False,True,False): keep=(a,ok,some,stuck)
for k,v in tot.items(): print(k,v)
a,ok,some,stuck=keep
# two long trains only: doomed placings, for the picture
for d in ((True,False),(False,True)):
    s2=mv.states(L[2:],d); a2=mv._ahead[(tuple(L[2:]),d,())]
    print('long trains only',d,len(a2),len(s2),[p for p in a2 if p not in s2 and a2[p]][:20],[p for p in a2 if not a2[p]][:20])
# doomed placings in which every beer train stands harmlessly
import random
random.seed(1)
def depth(p):
    # movements until nothing can move or loops for ever: longest escape
    seen={p}; f=[p]; 
    while f:
        q=f.pop()
        for _,x in a[q]:
            if x not in seen: seen.add(x); f.append(x)
    return len(seen)
rows=sorted(((depth(p),p) for p in some))
print(len(rows),rows[:15],rows[-10:])
json.dump(dict(tot=tot),open('proof.json','w'))
