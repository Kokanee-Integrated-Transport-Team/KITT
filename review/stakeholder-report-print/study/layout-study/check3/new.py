import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from recount import *
for n in('p2c','s2full','cres'): EX[n]=rd('check3/r_%s.jsonl'%n)
subs=lambda s:[''.join(x for i,x in enumerate(s) if n>>i&1) for n in range(1,1<<len(s))]
A3=[(l,a) for l in('A','Creston','both') for a in subs('bcdn')]; F=['nr','nr3','endA','nr2','s2full','cres']
sh('P2 A-b, laps on all 48',2,[('A','b')],[(x,['laps','p2c','p2b']) for x in('base','no WB','base plus S2','no WB plus TB','no WB plus CO')],('base',['main']))
sh('P3 plan never rest against drawn never rest',3,[('A','bd')],[(x,F) for x in('base','no WB','base plus S2','no WB plus S2','no WB plus S2+CO','no WB plus S2+TB')],('base',F))
sh('P3 plan never rest against drawn at rest',3,[('A','bd')],[(x,F) for x in('no WB plus S2','no WB plus S2+CO')],('base',['main']))
sh('P3 plan never rest: S2+CO against S2, both no WB',3,[('A','bd')],[(x,F) for x in('no WB plus S2+CO',)],('no WB plus S2',F))
sh('P3 all 45 never rest seed 1',3,A3,[(x,F) for x in('base','no WB plus S2+CO')],('base',F),[1])
sh('P3 30 arrangements with Creston, never rest seed 1',3,[a for a in A3 if a[0]!='A'],[(x,F) for x in('base','no WB plus S2+CO')],('base',F),[1])
print('NT per 45'); sh('NT',3,A3,[('NT',['nt3_own'])],('base',F),[1])
