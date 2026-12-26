"""tab2.py <results.jsonl> [text]: one line per set-up and demand, minutes"""
import json,sys,statistics as S
from collections import OrderedDict
def q(v,p): v=sorted(v); return v[min(len(v)-1,max(0,-(-len(v)*p//100)-1))]
def load(*P): return [json.loads(l) for p in P for l in open(p,encoding='utf-8')]
def summ(R):
    ok=[r for r in R if not r['dead'] and not r['undel']]; b=[x for r in ok for x in r['b']]; o=dict(runs=len(R),bad=len(R)-len(ok),red=sum(r['red'] for r in R),touch=sum(r['touch'] for r in R),own=sum(r['own'] for r in R))
    if not b: return o
    t=[x[1]/60 for x in b]; F=[min(x[10] for x in r['b'])/60 for r in ok]; E=[max(x[10] for x in r['b'])/60 for r in ok]
    o.update(med=S.median(t),mean=S.mean(t),p90=q(t,90),first=S.mean(F),last=S.mean(E),lastmax=max(E),lastse=(S.stdev(E)/len(E)**.5 if len(E)>1 else 0))
    for i,k in ((2,'wtrain'),(4,'stand'),(5,'load'),(6,'unload'),(7,'lift'),(8,'drive')): o[k]=S.mean(x[i] for x in b)/60
    if 'perH' in ok[0]: o['perH']=S.mean(r['perH'] for r in ok)
    h=sum(r['T'] for r in ok)/3600
    if h: o['laps']=sum(r['t'].get(k,{}).get('full',0) for r in ok for k in ('fr','pa'))/h
    o['ltrip']=S.mean(x for r in ok for x in r['trips']) if any(r['trips'] for r in ok) else 0
    return o
def groups(R):
    G=OrderedDict()
    for r in R: a=r['id'].split('|'); G.setdefault((a[0],a[1],a[2]),[]).append(r)
    return G
if __name__=='__main__':
    R=[r for r in load(sys.argv[1]) if len(sys.argv)<3 or sys.argv[2] in r['id']]
    print('set-up|demand|to: runs bad | typical slowest10% | first last(+-se, max) | wait train, stand, load, unload, lift, drive | cans/trip laps/h perH | red touch own')
    for k,g in sorted(groups(R).items(),key=lambda x:(x[0][1:],x[0][0])):
        s=summ(g)
        if 'med' not in s: print('|'.join(k),s); continue
        print('%-40s: %d %d | %.1f %.1f | %.1f %.1f (%.1f %.1f) | %.1f %.1f %.1f %.1f %.1f %.1f | %.1f %.1f %s | %d %d %d'%('|'.join(k),s['runs'],s['bad'],s['med'],s['p90'],s['first'],s['last'],s['lastse'],s['lastmax'],s['wtrain'],s['stand'],s['load'],s['unload'],s['lift'],s['drive'],s['ltrip'],s.get('laps',0),'%.1f'%s['perH'] if 'perH' in s else '-',s['red'],s['touch'],s['own']))
