"""stats.py <results.jsonl> [group]: tables from the measured runs."""
import json,sys,collections as C
def load(f): 
    seen={}
    for l in open(f,encoding='utf-8'):
        r=json.loads(l); seen[(r['case'],r['seed'])]=r
    return list(seen.values())
def pct(a,p):
    a=sorted(a); 
    if not a: return float('nan')
    k=(len(a)-1)*p; i=int(k); return a[i]+(a[min(i+1,len(a)-1)]-a[i])*(k-i)
def mm(s): return '-' if s!=s else '%.1f'%(s/60)
def summ(R):
    B=[b for r in R for b in r['beers']]; T=[b['total'] for b in B if b.get('done')]; n=len(T) or 1; D=[b for b in B if b.get('done')]
    o=dict(runs=len(R),beers=len(B),med=pct(T,.5),p90=pct(T,.9),worst=max(T or [float('nan')]),und=sum(not b.get('done') for b in B),dead=sum(bool(r['dead']) for r in R),wdead=sum('warmDead' in r for r in R),red=sum(r['red'] for r in R),touch=sum(r['touch'] for r in R))
    for k in ('queue','drive','load','unload','wait'): o[k]=sum(b[k] for b in D)/n
    for f in ('by','root'):
        c=C.Counter()
        for b in D:
            for k,v in b[f].items(): c[k]+=v/n
        o[f]=c
    return o
def line(n,o): return f"| {n} | {o['runs']} | {o['beers']} | {mm(o['med'])} | {mm(o['p90'])} | {mm(o['worst'])} | {o['und']} | {o['dead']} | {o['red']} | {o['touch']} | {mm(o['queue'])} | {mm(o['drive'])} | {mm(o['load']+o['unload'])} | {mm(o['wait'])} |"
HEAD="| Case | Runs | Beers | Median | 90th | Worst | Undelivered | Deadlocks | Red passes | Touches | In queue | Driving | Lifts | Standing |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"
if __name__=='__main__':
    R=load(sys.argv[1]); 
    def key(r): 
        nb,d,ld,o=r['case'].split('_')[0],'_'.join(r['case'].split('_')[1:3]),r['case'].split('_')[3],r['case'].split('_')[4]
        return nb,d,ld,o
    def show(name,f,keep=lambda r:True):
        print('\n##',name); print(HEAD); g=C.defaultdict(list)
        for r in R:
            if keep(r): g[f(r)].append(r)
        for k in sorted(g): print(line(k,summ(g[k])))
    show('overall',lambda r:' '.join((key(r)[0],key(r)[2],'orders',key(r)[3])))
    show('by freight/pass dir',lambda r:' '.join((key(r)[0],'orders',key(r)[3],'fr'+key(r)[1][-2],'pa'+key(r)[1][-1])))
    show('by number of beers CCW',lambda r:' '.join((key(r)[0],'orders',key(r)[3],'ccw beers',str(key(r)[1].split('_')[0].count('<')))))
