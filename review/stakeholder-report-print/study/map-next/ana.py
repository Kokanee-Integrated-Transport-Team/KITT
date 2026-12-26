"""ana.py <set> [first row for pairs]: tables. Held = the beer train stood 3 s or more behind FREIGHT-01, PASS-01 or a missing plan"""
import json,sys,random,collections,math
def wil(k,n):
    if not n: return (0,0)
    z=1.96;p=k/n;d=1+z*z/n;c=(p+z*z/2/n)/d;h=z*math.sqrt(p*(1-p)/n+z*z/4/n/n)/d; return 100*(c-h),100*(c+h)
def boot(x,f,B=1000):
    random.seed(1); n=len(x); v=sorted(f([x[random.randrange(n)] for _ in range(n)]) for _ in range(B)); return v[int(.025*B)],v[int(.975*B)]
def load(name):
    g=collections.OrderedDict()
    for l in open(('n_%s.jsonl' if __import__('os').path.exists('n_%s.jsonl'%name) else 'r_%s.jsonl')%name,encoding='utf-8'):
        try: r=json.loads(l)
        except ValueError: continue
        i=r['id'].split('|'); r['B']=r.get('bb') or ([r['b']] if 'b' in r else []); g.setdefault(i[1],{}).setdefault(i[0],{})['|'.join(i[2:])]=r
    return g
wait=lambda b:b.get('slong',0); held=lambda b:wait(b)>=3
def row(n,R,k):
    R=[R[x] for x in R]; T=sum(r.get('T1',r['T']) for r in R) or 1; TT=sum(r['T'] for r in R); H=k=='hour'
    ph=lambda q,T:' / '.join('%.1f'%(3600*sum(r.get(q,{}).get(t,0) for r in R)/T) for t in('fr','pa'))
    bad='red %d touch %d own %d dead %d late %d'%(sum(r['red'] for r in R),sum(r['touch'] for r in R),sum(r.get('own',0) for r in R),sum(bool(r['dead']) for r in R),sum(r.get('late',0) for r in R))
    B=[b for r in R for b in r['B']]; und=sum(not b.get('total') for b in B)+sum(r.get('missing',0) for r in R)
    tl=T if H else TT
    base='laps %s around %s | m %s beer m %.0f | 2+2 %.0f%% both ways moving %.0f%% room shut %.1f%% | stand max %d | plan mean %.0f max %.0f ms, pause %.0f | %s und %d'%(ph('laps',tl),ph('ard',tl),ph('dist',tl),3600*sum(r['dist'].get('b1',0)+r['dist'].get('b2',0) for r in R)/tl,100*sum(r.get('two',0) for r in R)/T,100*sum(r.get('twom',0) for r in R)/T,100*sum(r.get('shut',0) for r in R)/T,max([max(r.get('maxst',{}).get(t,0) for t in('fr','pa')) for r in R]),sum(r.get('pms',0) for r in R)/max(1,sum(r.get('pn',0) for r in R)),max(r.get('pmax',0) for r in R),max(r.get('pause',0) for r in R),bad,und)
    if H: O=[d for r in R for d in r.get('occ',[])]; base='EST B not held %.1f%% (closed per pass %.0f s, longest %.0f, passes %d) | '%(100*(1-sum(max(0,d-33) for d in O)/T),sum(max(0,d-33) for d in O)/max(1,len(O)),max(O or [0]),len(O))+base
    if not B: return '%-22s %-5s runs %d | %s'%(n,k,len(R),base)
    D=sorted(b['total']/60 for b in B if b.get('total')); q=lambda p:D[min(len(D)-1,int(p*len(D)))]; ok=sum(not held(b) for b in B)
    ci=wil(ok,len(B)) if all(len(r['B'])==1 for r in R) else boot(R,lambda X:100*sum(not held(b) for r in X for b in r['B'])/max(1,sum(len(r['B']) for r in X)))
    tos=sorted({b['to'] for b in B}); w=' '.join('%s %.0f'%(t,100*sum(not held(b) for b in B if b['to']==t)/sum(b['to']==t for b in B)) for t in tos)
    by={t:sum(b['by'].get(t,0) for b in B if held(b)) for t in('fr','pa','plan')}
    return '%-22s %-5s beers %d | not held %.1f (%.1f-%.1f) [%s] | wait max %d mean %.1f >60s %d by %s | del %.1f / %.1f / %.1f / %.1f\n%29s%s'%(n,k,len(B),100*ok/len(B),*ci,w,max(map(wait,B)),sum(map(wait,B))/len(B),sum(wait(b)>60 for b in B),by,q(.5),sum(D)/max(1,len(D)),q(.9),D[-1],'',base)
def main(name,ref=None):
    g=load(name)
    for k,G in g.items():
        com=set.intersection(*[set(R) for R in G.values()]) if len(G)>1 else set(next(iter(G.values())))
        for n,R in G.items(): print(row(n,{x:R[x] for x in sorted(com)},k))
        if k=='hour' or len(G)<2: continue
        a0=ref or list(G)[0]
        for n in G:
            if n==a0: continue
            P=[(G[n][x]['B'],G[a0][x]['B']) for x in sorted(com) if G[n][x]['B'] and G[a0][x]['B']]
            f=lambda X,h:sum(h(b) for p in X for b in p[0])/sum(len(p[0]) for p in X)-sum(h(b) for p in X for b in p[1])/sum(len(p[1]) for p in X)
            print('   %s minus %s: '%(n,a0)+' | '.join('%s %+.1f (%+.1f to %+.1f)'%(t,m*f(P,h),*[m*v for v in boot(P,lambda X:f(X,h),600)]) for t,h,m in(('not held',lambda b:not held(b),100),('delivery s',lambda b:b.get('total',3600),1),('wait s',wait,1))))
if __name__=='__main__': main(*sys.argv[1:])
