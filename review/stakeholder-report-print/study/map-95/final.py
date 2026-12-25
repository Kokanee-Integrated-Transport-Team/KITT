import json,math,collections as C
from st2 import pct
def rd(f,tag=None):
    R=[json.loads(l) for l in open(f)]; return [r for r in R if tag is None or r['case'].split('#')[-1]==tag]
def w(k,n):
    p=k/n;z=1.96;d=1+z*z/n;c=(p+z*z/2/n)/d;h=z*math.sqrt(p*(1-p)/n+z*z/4/n/n)/d;return '%.0f to %.0f'%(100*(c-h),100*(c+h))
def row(n,R):
    B=[b for r in R for b in r['beers']];T=[b['total']/60 for b in B if b.get('done')];h=sum(r['T'] for r in R)/3600;N=len(B)
    z=sum(b['slong']<3 for b in B);nm=sum(b['by'].get('fr',0)+b['by'].get('pa',0)<3 for b in B);f=lambda k,i:sum(r[k].get(i,0) for r in R)/h
    q=lambda to:(lambda X:'%s %d%% %.1f/%.1f/%.1f'%(to.upper(),round(100*sum(b['slong']<3 for b in X)/max(1,len(X))),*(pct([b['total']/60 for b in X],p) for p in(.5,.9,1))) if X else '')([b for b in B if b['to']==to and b.get('done')])
    P=[r['ps'] for r in R if r.get('ps')]
    print('%-14s n %3d und %d | 0s %.1f%% (%s) by name %.1f%% | <=60 %.1f%% | max %d | %.1f/%.1f/%.1f | %s | %s | laps %.1f/%.1f m/h %.0f/%.0f beers m/h %.0f/%.0f | two+two %.0f%% opp %.0f%% | red %d touch %d dead %d | plan ms %.0f max %.0f | stand min %.0f'%(n,N,N-len(T),100*z/N,w(z,N),100*nm/N,100*sum(b['slong']<=60 for b in B)/N,max(b['slong'] for b in B),pct(T,.5),pct(T,.9),max(T),q('b'),q('d'),f('laps','fr'),f('laps','pa'),f('dist','fr'),f('dist','pa'),f('dist','b1'),f('dist','b2'),100*sum(r['two'] for r in R)/3600/h,100*sum(r['opp'] for r in R)/3600/h,sum(r['red'] for r in R),sum(r['touch'] for r in R),sum(bool(r['dead']) for r in R),sum(p['ms'] for p in P)/max(1,sum(p['n'] for p in P)),max([p['max'] for p in P] or [0]),max(max(r['maxst'].get('fr',0),r['maxst'].get('pa',0)) for r in R)/60))
print('ONE');[row(n,rd('r_f1%s.jsonl'%f,t)) for n,f,t in(('live','live',None),('first','first',None),('STD','std','std'),('std no can','std','no can waiting'),('std full laps','std','full laps'),('blocks','blocks',None),('track','track',None),('track no can','trackn',None))]
print('FOUR');[row(f,rd('r_f4%s.jsonl'%f)) for f in('live','first','std','blocks','track','trackn')]
print('MODES');[row(f+' '+m,rd('r_fm%s.jsonl'%f,f+' '+m)) for f in('first','std','blocks','track') for m in('auto','fixed')]
import subprocess
