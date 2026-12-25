from ana3 import *
F3=S[3]; A3=arrs(3); AA=[a for a in A3 if a[0]=='A']
P3=['base','no WB','no WB+SS','base plus S2','base plus TB','base plus TS','base plus TB+TS']
show([row(i,3,A3,F3) for i in P3],'P3 all, 5 seeds')
show([row(i,3,AA,[1]) for i in ['base','no WB','base plus S2','base plus S2+TB','base plus S2+CO','NT']],'P3 loading A, seed 1')
show([row(i,3,A3,[1],'base ~full') for i in ['base ~full','base plus S2+TB ~full']],'P3 all, never rest, seed 1')
show([row(i,3,AA,[1],'base ~full') for i in ['base ~full','base plus S2+TB ~full','NT ~full']],'P3 loading A, never rest, seed 1')
for ph,sd in((2,S[2]),(3,F3)):
    print('-- arrangements, base, phase',ph)
    X=[(row('base',ph,[a],sd),a) for a in arrs(ph)]
    for q,a in sorted(X,key=lambda x:x[0]['mean']): print('%-8s %-5s %6d nolong %5.1f nowait %5.1f mw %5.1f mx %4d med %5.2f mean %5.2f p90 %5.2f worst %5.1f m %d/%d'%(a[0],a[1],q['price'],q['no_long'],q['no_wait'],q['mw'],q['mx'],q['med'],q['mean'],q['p90'],q['worst'],q['m_fr'],q['m_pa']))
    print('-- by place'); 
    for lo in LOAD[ph]:
        for to in UN[ph]:
            for act in ([to,to+'n'] if to!='n' else ['n']):
                act=''.join(x for x in UN[ph] if x in act); cs=[c for c in cells(BASE,ph,lo,act) if c[4]==to]
                rs=[R[c+(m,s)] for c in cs for m in MX[ph] for s in sd]; v=[val(r) for r in rs]; d=sorted(x[2] for x in v if x[2])
                print(lo,to,'with n' if 'n' in act else '','nolong %.1f mw %.1f mx %d med %.2f mean %.2f p90 %.2f worst %.1f'%(100*sum(x[0]<3 for x in v)/len(v),sum(x[1] for x in v)/len(v),max(x[1] for x in v),d[len(d)//2]/60,sum(d)/len(d)/60,d[int(.9*len(d))]/60,d[-1]/60))
