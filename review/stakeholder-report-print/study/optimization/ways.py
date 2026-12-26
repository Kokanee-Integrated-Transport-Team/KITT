"""ways.py: set routes, random routes, dispatcher: one line per phase, layout, way and demand (runs/kw.jsonl). Orders not delivered are counted, and count as 'at least' their age in the mean of the steady evenings"""
import json,statistics as S,math,collections
from tab import q
G=collections.OrderedDict()
for l in open('runs/kw.jsonl',encoding='utf-8'):
    r=json.loads(l); a=r['id'].split('|'); G.setdefault((a[0],a[1]),[]).append(r)
def summ(R):
    b=[x for r in R for x in r['b']]; t=[x[1]/60 for x in b]; o=dict(runs=len(R),beers=len(b),undel=sum(r['undel'] for r in R),locked=sum(r['dead'][:3]=='all' for r in R),norun=sum(r['dead'][:2]=='no' for r in R),bad=sum(r['red']+r['touch']+r['own'] for r in R))
    m=[S.mean([x[1]/60 for x in r['b']]) for r in R if r['b']]
    if t: o.update(mid=S.median(t),mean=S.mean(t),p90=q(t,90),worst=max(t),ci=1.96*S.stdev(m)/math.sqrt(len(m)),free=100*sum(x[2]<3 for x in b)/len(b),hold=max(x[3] for x in b))
    P=[r['perH'] for r in R if 'perH' in r]; o['perH']=S.mean(P) if P else None
    H=sum(r['T'] for r in R)/3600; o['H']=H
    for k in('fr','pa','b1','b2'):
        x=[r['t'][k] for r in R if k in r['t']]
        if x: 
            o[k]=dict(m=sum(a['m'] for a in x)/H,stand=100*sum(a['st'] for a in x)/3600/H)
            if 'full' in x[0]: o[k].update(full=sum(a['full'] for a in x)/H,mx=max(a['mx'] for a in x)/60)
    return o
Z={k:summ(R) for k,R in G.items()}
if __name__=='__main__':
    for d in('one','b4','r10','r20','idle'):
        for (n,e),o in sorted(Z.items()):
            if e!=d: continue
            f=lambda k:'%.1f laps %.0f m %.1f km st %.0f%% mx %.0f min'%(o[k]['full'],o[k]['m'],o[k]['m']*.087,o[k]['stand'],o[k]['mx']) if k in o else '-'
            print(f"{d:4s} {n:20s} r{o['runs']} b{o['beers']} u{o['undel']} L{o['locked']} N{o['norun']} bad{o['bad']} |",'%.1f/%.1f(±%.0fs)/%.1f/%.1f nh%.0f hold %.0f s'%(o['mid'],o['mean'],60*o['ci'],o['p90'],o['worst'],o['free'],o['hold']) if o['beers'] else '',f"| {o['perH'] and round(o['perH'],1)} | FR {f('fr')} | PA {f('pa')}")
