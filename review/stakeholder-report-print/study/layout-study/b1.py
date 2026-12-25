from ana3 import *
print(S3,CO,A2)
F2=S[2]; F3=S[3]; A3=arrs(3); A2_=arrs(2); AA=[a for a in A3 if a[0]=='A']; AA2=[a for a in A2_ if a[0]=='A']
P2=['base','no WB','no WQ+WB','base plus S2','base plus TB','base plus CO','no WB plus S2','no WQ+WB plus S2','no WB plus TB','no WB plus CO','no WQ+WB plus TB','no WQ+WB plus CO','NT']
show([row(i,2,[('A','b')],F2) for i in P2],'P2 plan A/b'); show([row(i,2,[('A','bc')],F2) for i in P2],'P2 A/bc'); show([row(i,2,A2_,F2) for i in P2],'P2 all'); show([row(i,2,AA2,F2) for i in P2],'P2 all A')
P3=['base','no WB','no WB+SS','base plus S2','base plus TB','base plus TS','base plus TB+TS','base plus S2+TB','base plus S2+CO','NT']
show([row(i,3,[('A','bd')],F3) for i in P3],'P3 plan')
FU=['base ~full','no WB ~full','base plus S2 ~full','base plus TB ~full','base plus CO ~full','base plus TS ~full','base plus S2+TB ~full','base plus S2+CO ~full','no WB plus S2+TB ~full','NT ~full']
show([row(i,3,[('A','bd')],F3,'base ~full') for i in FU],'P3 plan, never rest, against base never rest')
show([row(i,3,[('A','bd')],F3,'base') for i in ('base ~full','NT ~full')],'against base std')
