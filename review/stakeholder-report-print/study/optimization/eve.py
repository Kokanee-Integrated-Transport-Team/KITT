"""eve.py <lists> [base design per phase]: evenings of two hours, per set-up and rate. Change = against the base on the same evenings (mean of each evening), 95 % range"""
import json,sys,statistics as S,math,collections
from tab import q
def load(fs):
    G=collections.OrderedDict(); 
    for f in fs.split(','):
        for l in open(f'runs/{f}.jsonl',encoding='utf-8'):
            r=json.loads(l); a=r['id'].split('|'); G.setdefault((a[0],int(a[3][1:])),{}).setdefault((a[1][:4] if a[0][1]=='3' else a[1][0] if a[0][1]=='1' else a[1],a[2]),r)
    return G
def m(r): return S.mean(x[1] for x in r['b']+[[0,7200]]*r['undel'])
def ci(v): return 1.96*S.stdev(v)/math.sqrt(len(v)) if len(v)>1 else 0
def pair(G,a,b,h):
    x,y=G.get((a,h)),G.get((b,h))
    if not x or not y: return None
    D=[m(y[k])-m(x[k]) for k in x if k in y]; return (S.mean(D),ci(D),len(D)) if D else None
def summ(g):
    R=list(g.values()); b=[x[1]/60 for r in R for x in r['b']]; H=sum(r['T'] for r in R)/3600
    return dict(runs=len(R),beers=len(b),orders=sum(len(r['b'])+r['undel'] for r in R)/H,mean=S.mean(b),ci=ci([m(r)/60 for r in R]),mid=S.median(b),p90=q(b,90),worst=max(b),undel=sum(r['undel'] for r in R),perH=S.mean(r['perH'] for r in R),dead=sum(bool(r['dead']) for r in R),bad=sum(r['red']+r['touch']+r['own'] for r in R),
        **{k:(sum(r['t'][k]['full'] for r in R)/H,sum(r['t'][k]['m'] for r in R)/H,sum(r['t'][k]['m'] for r in R)/H*.087,max(r['t'][k]['mx'] for r in R)/60) for k in('fr','pa') if k in R[0]['t']})
if __name__=='__main__':
    G=load(sys.argv[1]); B={'1':'P1 1T A>B -0 +0 page can:no same','2':'P2 2T A>B -0 +0 page can:no','3':sys.argv[2] if len(sys.argv)>2 else 'P3 2T A>BD -0 +0 rest can:D'}
    for (n,h) in sorted(G,key=lambda k:(k[0][:2],k[1],k[0])):
        s=summ(G[n,h]); p=pair(G,B[n[1]],n,h); f=lambda k:'%.1f laps %.0f m %.1f km mx %.0f'%s[k] if k in s else '-'
        print(f"{h:2d}/h {n:40s} mid {s['mid']:.1f} mean {s['mean']:.1f}±{60*s['ci']:.0f}s 90% {s['p90']:.1f} worst {s['worst']:.1f} | del/h {s['perH']:.1f} of {s['orders']:.1f} u{s['undel']} dead{s['dead']} bad{s['bad']} r{s['runs']} b{s['beers']} | "+(f"{p[0]:+.0f}±{p[1]:.0f} n{p[2]}" if p else '')+f" | {f('fr')} | {f('pa')}")
