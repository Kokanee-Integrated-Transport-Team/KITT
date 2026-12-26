"""ana.py: results of the confirmation (runs/k*.jsonl). Only new seeds. 95 % ranges over starts.
python ana.py tab <lists> <phase> <act>   |   python ana.py pair <lists> <design A> <design B>  (B minus A on the same starts)"""
import sys; A_=sys.argv[1:]; sys.argv=['x']
from paired import *
def S1(fs):
    return {k.strip():v for k,v in load(fs).items()}
def ci(v): return 1.96*S.stdev(v)/math.sqrt(len(v)) if len(v)>1 else float('nan')
def per(R):   # {start: (one, four)} in seconds
    return {tuple(r['id'].split('|')[1:3]):tuple(60*x for x in val(r)[:2]) for r in R if val(r)}
def key(k,q): m,s=q; return (m[0] if k[:2]=='P1' else m[:4],s)
def P(G,k): return {key(k,q):v for q,v in per(G[k]).items()}
def d(G,a,b):
    x,y=P(G,a),P(G,b); q=[(y[s][0]-x[s][0],y[s][1]-x[s][1]) for s in x if s in y]
    return dict(n=len(q),one=(S.mean(t[0] for t in q),ci([t[0] for t in q])),four=(S.mean(t[1] for t in q),ci([t[1] for t in q])))
DRAWN={1:'P1 1T A>B -0 +0 page can:no same',2:'P2 2T A>%s -0 +0 page can:no',3:'P3 2T A>%s -0 +0 rest can:D'}
def drawn(p,act): return DRAWN[p] if p==1 else DRAWN[p]%act.upper()
def row(G,k,p,act):
    s=stat(G[k]); x=P(G,k); o=[v[0] for v in x.values()]; f=[v[1] for v in x.values()]; dr=drawn(p,act); c=price(BY[k]); e=d(G,dr,k) if dr in G else None
    return dict(design=k,price=c,dprice=c[1]-price(BY[dr])[1],one=(S.mean(o)/60,ci(o)/60),four=(S.mean(f)/60,ci(f)/60),last=s['last'],worst=s['worst'],w1=max(b[1] for r in G[k] for b in r['b'][:2])/60,free=s['free'],change=e,laps=s['laps'],km=s['km'],undel=s['undel'],norun=s['norun'],bad=s['bad'],runs=s['runs'],beers=s['beers'])
def show(z):
    e=z['change']; t='' if not e else f"{e['one'][0]:+5.0f}±{e['one'][1]:3.0f} {e['four'][0]:+5.0f}±{e['four'][1]:3.0f} n{e['n']}"
    print(f"{z['design'][3:]:40s} ${z['price'][1]:6d} {z['dprice']:+6d} | {z['one'][0]:.2f}±{60*z['one'][1]:.0f}s {z['four'][0]:.2f}±{60*z['four'][1]:.0f}s last {z['last']:.1f} worst1 {z['w1']:.1f} worst {z['worst']:.1f} nh {z['free']:.0f}% | {t} | laps {z['laps'][0]:.1f}/{z['laps'][1]:.1f} km {z['km'][0]:.1f}/{z['km'][1]:.1f} | u{z['undel']} nr{z['norun']} bad{z['bad']} r{z['runs']}")
if __name__=='__main__' and A_:
    G=S1(A_[1])
    if A_[0]=='tab':
        p=int(A_[2])
        for act in A_[3:]:
            print('--',p,act)
            for k in sorted((k for k in G if BY[k]['phase']==p and BY[k]['act']==act),key=lambda k:price(BY[k])[1]): show(row(G,k,p,act))
    else:
        for a,b in zip(A_[2::2],A_[3::2]): e=d(G,a,b); print(f"{a}  ->  {b}: one {e['one'][0]:+.0f}±{e['one'][1]:.0f}  four {e['four'][0]:+.0f}±{e['four'][1]:.0f}  n{e['n']}")
