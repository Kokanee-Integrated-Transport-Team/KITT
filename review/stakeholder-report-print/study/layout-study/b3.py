from ana3 import *
F3=S[3]; F2=S[2]; A3=arrs(3); AA=[a for a in A3 if a[0]=='A']; A2_=arrs(2)
show([row(i,2,[('A','b')],F2) for i in ('no WB plus CO','no WB plus TB')],'P2 A/b'); show([row(i,2,[('A','bc')],F2) for i in ('no WB plus CO','no WB plus TB')],'P2 A/bc'); show([row(i,2,A2_,F2) for i in ('no WB plus CO','no WB plus TB')],'P2 all')
show([row(i,3,[('A','bd')],F3) for i in ('no WB plus S2+CO','no WB plus S2+TB')],'P3 plan std')
show([row(i+' ~full',3,[('A','bd')],F3,'base ~full') for i in ('no WB','no WB plus S2+CO','no WB plus S2+TB','base plus S2+TB','NT')],'P3 plan full')
show([row(i+' ~full',3,AA,[1],'base ~full') for i in ('no WB plus S2+CO','no WB plus S2+TB','NT')],'P3 loadA full')
print('laps CI')
for i in ('base','no WB','base plus S2','base plus TB','base plus TS','base plus S2+TB','base plus S2+CO','NT','base ~full','no WB ~full','base plus S2 ~full','base plus TB ~full','base plus CO ~full','base plus TS ~full','base plus S2+TB ~full','base plus S2+CO ~full','no WB plus S2+TB ~full','no WB plus S2+CO ~full','NT ~full'): print(i,lapci(i,[('A','bd')],F3))
print('=== pieces, only where the piece exists'); f=lambda t:'%+.1f (%+.1f..%+.1f)'%t
def piece(i,ph,arr,seeds,ref='base'):
    q=row(i,ph,arr,seeds,ref); print('P%d %-22s arr %2d seeds %2d | dp %+5d | dw %-20s dl %-22s dd %-22s | mx %d worst %.1f m %d/%d'%(ph,i,len(arr),len(seeds),q['dp'],f(q['dw']),f(q['dl']),f(q['dd']),q['mx'],q['worst'],q['m_fr'],q['m_pa']))
for ph,sd,al in ((2,list(range(1,9)),A2_),(3,[1],A3)):
    piece('no CR',ph,[a for a in al if a[0]!='A'],sd); piece('no NL',ph,[a for a in al if 'n' in a[1]],sd)
    piece('no WB',ph,[a for a in al if 'c' in a[1]],F2 if ph==2 else F3); piece('no WB',ph,[a for a in al if 'c' not in a[1]],F2 if ph==2 else F3)
for i in ('no WQ','no NS','no SS','base plus CO'): piece(i,3,A3,[1]); piece(i,3,[('A','bd')],[1])
piece('no WQ',3,[a for a in A3 if a[0]!='Creston'],[1]); piece('no WQ',3,[a for a in A3 if a[0]=='Creston'],[1]); piece('no WQ',2,A2_,list(range(1,9)))
piece('no WQ',2,[('A','b')],list(range(1,9)))
for i in ('no WB plus S2',): piece(i,3,A3,[1]); 
r=lapci('base',[('A','b')],F2,2); print('P2 kitchen laps',{i:lapci(i,[('A','b')],F2,2) for i in ('base','no WB','base plus TB','base plus CO','no WB plus CO')})
