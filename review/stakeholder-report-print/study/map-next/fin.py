"""fin.py: compact lines of all final sets (f*), one line per row; also written to final_tables.txt"""
import os,json,sys
import ana
O=[]
def p(s): print(s); O.append(s)
SET=['f21','f22','f2t','f2h','f2a','f2a4','f2c','f31','f31n','f32','f34','f3t','f3h','f3a','f3a4','f3c','f3c4','fm','fp1','fe1','fe2','fe3','fe4','fe5','fe6']
for s in SET:
    if not os.path.exists('n_%s.jsonl'%s): continue
    g=ana.load(s)
    if s=='f31n':
        for rn,R in ana.load('f31')['one'].items(): g['one'].setdefault(rn,R)
        g['one']={k:g['one'][k] for k in ('plan','plan never rests','new','new never rests') if k in g['one']}
    for k,G in g.items():
        com=set.intersection(*[set(R) for R in G.values()]); p('== %s %s (%d starts)'%(s,k,len(com)))
        for n,R0 in G.items():
            R=[R0[x] for x in sorted(com)]
            if not R: continue
            H=k=='hour'; T=sum(r.get('T1',r['T']) for r in R); TT=T if H else sum(r['T'] for r in R); B=[b for r in R for b in r['B']]
            rate=lambda q,t:3600*sum(r.get(q,{}).get(t,0) for r in R)/TT
            bad=[sum(r['red'] for r in R),sum(r['touch'] for r in R),sum(r.get('own',0) for r in R),sum(bool(r['dead']) for r in R),sum(not b.get('total') for b in B)+sum(r.get('missing',0) for r in R)]
            tail='laps %.1f/%.1f around %.1f/%.1f m/h %.0f/%.0f two+two %.0f%% plan %.0f/%.0f ms bad %s stand %d'%(rate('laps','fr'),rate('laps','pa'),rate('ard','fr'),rate('ard','pa'),rate('dist','fr'),rate('dist','pa'),100*sum(r.get('two',0) for r in R)/T,sum(r.get('pms',0) for r in R)/max(1,sum(r.get('pn',0) for r in R)),max(r.get('pmax',0) for r in R),bad,max(max(r.get('maxst',{}).get(t,0) for t in('fr','pa')) for r in R))
            if B:
                D=sorted(b['total']/60 for b in B if b.get('total')); ok=sum(not ana.held(b) for b in B); w=[ana.wait(b) for b in B]
                ci=ana.wil(ok,len(B)) if all(len(r['B'])==1 for r in R) else ana.boot(R,lambda X:100*sum(not ana.held(b) for r in X for b in r['B'])/max(1,sum(len(r['B']) for r in X)))
                tos=sorted({b['to'] for b in B}); u=' '.join('%s %.0f'%(t,100*sum(not ana.held(b) for b in B if b['to']==t)/sum(b['to']==t for b in B)) for t in tos)
                p('%-26s %4d beers | %.1f %% (%.0f-%.0f) [%s] | <=60 s %.1f %% longest %d s mean %.1f | %.1f / %.1f / %.1f / %.1f min | %s'%(n,len(B),100*ok/len(B),*ci,u,100*sum(x<=60 for x in w)/len(w),max(w),sum(w)/len(w),D[len(D)//2],sum(D)/len(D),D[int(.9*len(D))],D[-1],tail))
            else: p('%-26s %4d hours | %s'%(n,round(T/3600),tail))
        a0=list(G)[0]
        for n in list(G)[1:]:
            P=[(G[n][x]['B'],G[a0][x]['B']) for x in sorted(com) if G[n][x]['B'] and G[a0][x]['B']]
            if not P: continue
            f=lambda X,h:sum(h(b) for q in X for b in q[0])/sum(len(q[0]) for q in X)-sum(h(b) for q in X for b in q[1])/sum(len(q[1]) for q in X)
            p('      %s minus %s: '%(n,a0)+' | '.join('%s %+.1f (%+.1f to %+.1f)'%(t,m*f(P,h),*[m*v for v in ana.boot(P,lambda X:f(X,h),600)]) for t,h,m in(('points',lambda b:not ana.held(b),100),('delivery s',lambda b:b.get('total',3600),1),('wait s',ana.wait,1))))
open('final_tables.txt','w',encoding='utf-8').write('\n'.join(O))
