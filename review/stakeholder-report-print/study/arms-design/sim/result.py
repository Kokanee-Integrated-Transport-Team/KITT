"""result.py: all numbers of result.md. Paired beer by beer: same start, same orders, with and without arms"""
import json,os,collections as C,statistics as s
P={'strict':'One order, stop 45 s','short':'One order, stop 20 s / 26 s','held':'One order, BEER-01 held for 2 min','sfour':'Four orders at once','srnd':'Six orders, 2 to 10 min apart','sph':'Phases 1 and 2','one':'One order, arms on all the time'}
def pct(a,p): a=sorted(a);k=(len(a)-1)*p;i=int(k);return a[i]+(a[min(i+1,len(a)-1)]-a[i])*(k-i)
for f,n in P.items():
    if not os.path.exists('r_%s.jsonl'%f): continue
    R=C.defaultdict(dict)
    for l in open('r_%s.jsonl'%f): r=json.loads(l); b,v=r['case'].split('#'); R[b,r['seed']][v[-1]]=r
    V=sorted({v for g in R.values() for v in g}); G=[g for g in R.values() if len(g)==len(V)]
    print('==',n,'| runs',len(G),'| same start',sum(all(g[v]['h0']==g['0']['h0'] and g[v]['at0']==g['0']['at0'] for v in V) for g in G))
    for v in V:
        B=[b for g in G for b in g[v]['beers']]; T=[b['total']/60 for b in B]; D=[(sum(b['total']-a['total'] for a,b in zip(g['0']['beers'],g[v]['beers']))/len(g[v]['beers'])) for g in G]; d=[b['total']-a['total'] for g in G for a,b in zip(g['0']['beers'],g[v]['beers'])]
        W=[x for g in G for x in g[v]['vis'] if x[2] and x[7]]; dw=[x[7]-x[5] for x in W if not x[3]]; base=[x[7]-x[6] for x in W]
        H=[a for g in G for a in g[v]['alog'] if a[2] in('in','out') and a[3]>=0 and a[5] and a[5]>=1]; HI=[a for a in H if a[2]=='in']; N=[a for g in G for a in g[v]['alog'] if a[2] in('in','out') and a[3]<0 and a[5] and a[5]>=1]
        L=C.Counter(a[1][:1]=='b' for g in G for a in g[v]['alog'] if a[2]=='live over 44')
        h=sum(g[v]['T'] for g in G)/3600; laps='/'.join('%.2f'%(sum(g[v]['laps'].get(k,0) for g in G)/h) for k in('fr','pa'))
        ci=1.96*s.stdev(D)/len(D)**.5 if len(D)>1 else 0
        print(' arms',v,'| beers',len(B),'done',sum(bool(b.get('done')) for b in B),'| min %.2f / %.2f / %.1f'%(pct(T,.5),pct(T,.9),max(T)),'| diff mean %+.2f +-%.2f median %+.1f, same second %.0f %%, over 2 s later %d, earlier %d'%(s.mean(d),ci,s.median(d),100*sum(x==0 for x in d)/len(d),sum(x>2 for x in d),sum(x<-2 for x in d)),'| after the lift %.2f s max %.1f, lift stops %d'%(s.mean(base),max(base),len(base)),'| beer trains held %d x %.0f s, of these arriving %d; others %d x %.0f s'%(len(H),sum(a[5] for a in H),len(HI),len(N),sum(a[5] for a in N)),'| live over 44.5: beer %d long %d'%(L[True],L[False]),'| laps',laps,'| red %d touch %d dead %d arm rule %d'%tuple(sum(int(bool(g[v][k])) if k=='dead' else g[v][k] for g in G) for k in('red','touch','dead','armBad')))
