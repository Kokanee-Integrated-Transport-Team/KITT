import json,sys,collections as C
sys.path.insert(0,'..')
from st2 import pct
def rd(f): return [json.loads(l) for l in open(f)]
def wil(k,n,z=1.96):
    p=k/n;d=1+z*z/n;c=(p+z*z/2/n)/d;h=z*(p*(1-p)/n+z*z/4/n/n)**.5/d;return '%.1f-%.1f'%(100*(c-h),100*(c+h))
def show(n,R):
    B=[b for r in R for b in r['beers']];h=sum(r['T'] for r in R)/3600;D=[b for b in B if b.get('done')];T=[b['total']/60 for b in D];N=max(1,len(B))
    f=lambda k,i:sum(r[k].get(i,0) for r in R)/h
    z=sum(b['slong']<3 for b in B);anyw=sum(b['stand']+b['got']<3 for b in B)
    print('%-16s runs %d beers %d und %d | 0s %.1f%% (%s) <=60 %.1f%% max %d | any stand/unassigned 0: %.1f%% max %d | %.1f/%.1f/%.1f | laps %.2f/%.2f m/h %.0f/%.0f 2+2 %.0f%% opp %.0f%% | red %d touch %d dead %d | maxstand %d min | plan max %d'%(n,len(R),len(B),len(B)-len(D),100*z/N,wil(z,N),100*sum(b['slong']<=60 for b in B)/N,max([b['slong'] for b in B] or [0]),100*anyw/N,max([b['stand']+b['got'] for b in B] or [0]),pct(T,.5),pct(T,.9),max(T or [0]),f('laps','fr'),f('laps','pa'),f('dist','fr'),f('dist','pa'),100*sum(r['two'] for r in R)/3600/h,100*sum(r['opp'] for r in R)/3600/h,sum(r['red'] for r in R),sum(r['touch'] for r in R),sum(bool(r['dead']) for r in R),max(max(r['maxst'].get('fr',0),r['maxst'].get('pa',0)) for r in R)/60,max(r.get('ps',{}).get('max',0) for r in R)))
    for to in sorted({b['to'] for b in B}):
        X=[b for b in B if b['to']==to and b.get('done')];Y=[b['total']/60 for b in X]
        if X: print('     %s n %d 0s %.1f%% (%s) min %.1f/%.1f/%.1f  best %.1f  later than best+1min: %.1f%%'%(to,len(X),100*sum(b['slong']<3 for b in X)/len(X),wil(sum(b['slong']<3 for b in X),len(X)),pct(Y,.5),pct(Y,.9),max(Y),min(Y),100*sum(y>min(Y)+1 for y in Y)/len(X)))
if __name__=='__main__':
    for f in sys.argv[1:]:
        if f[0]=='-':continue
        g=C.OrderedDict()
        for r in rd(f): g.setdefault(r['case'].split('#')[-1] if '-c' not in sys.argv else r['case'],[]).append(r)
        for n,R in g.items(): show(n,R)
        for r in rd(f):
            if r['dead'] or r['red'] or r['touch'] or any(not b.get('done') for b in r['beers']): print('  !!',r['case'],r['seed'],r['dead'][:300],r['log'][:2],[b for b in r['beers'] if not b.get('done')][:1])
