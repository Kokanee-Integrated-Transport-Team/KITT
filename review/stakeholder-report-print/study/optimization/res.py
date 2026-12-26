"""res.py: results of the search. load(files) -> {design name: [runs]}; stat(runs) -> means. In each run the first n orders came one at a time ('one'), the last m at once ('four').
python res.py <file,file> [text] prints a table sorted by service and price"""
import json,sys,statistics as S,math
from space import *; from cost import price
BY={name(d):d for p in(1,2,3) for d in designs(p)}; BY.update({name(d):d for d in refs()})
def load(fs):
    G={}
    for f in fs.split(','):
        for l in open(f if '/' in f else f'runs/{f}.jsonl',encoding='utf-8'):
            try: r=json.loads(l)
            except ValueError: continue
            G.setdefault(r['s'],{}).setdefault(r['id'],r)
    return {k:list(v.values()) for k,v in G.items()}
def val(r,n=2,m=4):
    """one run -> (mean single min, mean of four min, last of four min, not-held share, worst). Orders not delivered count as 60 min"""
    b=r.get('b',[]); 
    if r['dead'][:2]=='no': return None
    t=[x[1]/60 for x in b]; t+= [60.0]*(n+m-len(t)); 
    return S.mean(t[:n]) if n else None,S.mean(t[n:n+m]) if m else None,max(t[n:n+m]) if m else None,sum(x[2]<3 for x in b[:n])/n if n else None,max(t)
def stat(R,n=2,m=4):
    V=[v for v in(val(r,n,m) for r in R) if v]; k=len(V)
    if not k: return None
    c=lambda i:S.mean(v[i] for v in V); se=lambda i:(S.stdev(v[i] for v in V)/math.sqrt(k) if k>1 else 9)
    h=sum(r.get('T',0) for r in R)/3600; laps=[sum(r.get('t',{}).get(x,{}).get('full',0) for r in R)/h if h else 0 for x in('fr','pa')]
    km=[sum(r.get('t',{}).get(x,{}).get('m',0) for r in R)/h*.087 if h else 0 for x in('fr','pa')]
    return dict(runs=len(R),norun=len(R)-k,one=c(0),four=c(1),last=c(2),free=100*c(3),worst=max(v[4] for v in V),se1=se(0),se4=se(1),laps=laps,km=km,undel=sum(r.get('undel',0) for r in R),bad=sum(r['red']+r['touch']+r['own'] for r in R),beers=sum(len(r.get('b',[])) for r in R))
def line(k,s,d): return f"{k:62s} ${price(d)[1]:6d} | one {s['one']:5.2f}±{s['se1']:.2f} four {s['four']:5.2f}±{s['se4']:.2f} last {s['last']:5.1f} | free {s['free']:3.0f}% worst {s['worst']:4.1f} | laps {s['laps'][0]:4.1f}/{s['laps'][1]:3.1f} | runs {s['runs']} undel {s['undel']} norun {s['norun']} bad {s['bad']}"
if __name__=='__main__':
    G=load(sys.argv[1]); t=sys.argv[2] if len(sys.argv)>2 else ''
    for k in sorted((k for k in G if t in k),key=lambda k:(BY[k]['phase'],BY[k]['act'],price(BY[k])[1])): print(line(k,stat(G[k]),BY[k]))
