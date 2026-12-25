import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from recount import *
# Phase 2: kitchen passes on the same 16 beers (seeds 1 to 8); how stable
for l in('base','no WB','no WB plus TB','no WB plus CO','base plus S2'):
    o,m=runs(l,2,[('A','b')],['laps','p2b','p2'],range(1,9)); q=stat(o); print(l,m,'K %.1f W %.1f m %.0f'%(q['K_fr'],q['WE_fr'],q['m_fr']))
# never rest, all 45: base, base+S2+TB (seed 1)
A3=[(l,a) for l in('A','Creston','both') for a in [''.join(x for i,x in enumerate('bcdn') if n>>i&1) for n in range(1,16)]]
sh('P3 all, never rest, seed 1',3,A3,[(x,['nr','nr2','nr3','endA']) for x in('base','base plus S2+TB')],('base',['nr','nr2']),[1])
sh('P3 plan rest, fair subset seed 1',3,[('A','bd')],[(x,['laps','main']) for x in('base','no WB','no WQ','no NS','no SS')],('base',['main']),[1])
sh('P3 plan rest vs never rest within S2',3,[('A','bd')],[('base plus S2',['nr'])],('base',['main']))
