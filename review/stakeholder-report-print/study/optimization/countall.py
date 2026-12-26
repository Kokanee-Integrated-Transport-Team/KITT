"""countall.py: counts every simulation run of the project's studies from the result files. python countall.py [json]
Rules: a run counts once, however many files hold a copy of it: two lines are the same run when everything except the computing times is equal. Lines that are not a run of the train simulator (paper ideal, tables, lists) are left out and shown as 'not runs'.
Hours = simulated time as recorded in the line, without the warm-up where the program did not record it (so the true number is higher). Beers = orders delivered."""
import json,os,sys,hashlib,collections,glob,gzip
ROOT='C:/Users/Matthew/Ron/out-2026-12-24/'
GROUP=[('This study: optimization',['optimization']),('Layout study',['layout-study']),('Dispatcher checks',['map-dispatch','map-95','map-95-blocks','map-95-rules','map-95-track']),
 ('First beer time tests',['map-beer']),('New rules for the long trains (map-next)',['map-next']),('Phase 1, trains against each other',['map-p1-opposing']),('Barrier arms and hatch',['arms-design','hatch-review']),('Beer rush, longer beer trains',['beer-rush']),('Dispatcher training',['dispatcher-training']),('Python planner tests (kitt-95)',['kitt-95'])]
SKIP=('ms','pms','sec','maxms','time','n_ms','s','simulator','mhz')   # computing times and labels
def strip(o):
    if isinstance(o,dict): return {k:strip(v) for k,v in o.items() if k not in SKIP and not(k=='ps')}
    if isinstance(o,list): return [strip(x) for x in o]
    return o
def beers(r):
    b=r.get('b')
    if isinstance(b,dict): return 1 if b.get('total') else 0
    if isinstance(b,list): return sum(1 for x in b if not isinstance(x,dict) or x.get('total'))
    if isinstance(r.get('bb'),list): return sum(1 for x in r['bb'] if x.get('total'))
    b=r.get('beers')
    if isinstance(b,list): return sum(1 for x in b if not isinstance(x,dict) or x.get('total'))
    if isinstance(r.get('min'),list): return sum(1 for x in r['min'] if x)
    if isinstance(r.get('min'),(int,float)): return 1
    return 0
def hours(r):
    for k in('T','sim','W'):
        if isinstance(r.get(k),(int,float)): return r[k]/3600
    return 0
def lines(f):
    op=gzip.open if f.endswith('.gz') else open
    with op(f,'rt',encoding='utf-8',errors='replace') as h:
        for l in h:
            try: j=json.loads(l)
            except ValueError: continue
            if isinstance(j,dict) and isinstance(j.get('r'),list) and 'sec' in j: yield from j['r']
            else: yield j
def isrun(f,r): return isinstance(r,dict) and 'r_ideal' not in f and ('red' in r or 'unsafe' in r or 'case' in r)
def files(d): return sorted(x.replace('\\','/') for x in glob.glob(ROOT+d+'/**/*.jsonl',recursive=True))
SEEN=set()
def count(ds):
    t=collections.Counter(); own=0
    for d in ds:
        for f in files(d):
            for r in lines(f):
                if not isrun(f,r): t['not runs']+=1; continue
                h=hashlib.md5(json.dumps(strip(r),sort_keys=True).encode()).digest()
                if h in SEEN: t['copies']+=1; continue
                SEEN.add(h); t['runs']+=1; t['beers']+=beers(r); t['hours']+=hours(r); t['red']+=(r.get('red') or 0); t['touch']+=(r.get('touch') or 0); t['no time']+=hours(r)==0
    return t
if __name__=='__main__':
    A=collections.Counter(); O=[]
    print('%-46s %8s %9s %9s | copies, not runs, runs without a recorded time, red, touch'%('','runs','beers','hours'))
    for n,ds in GROUP:
        t=count(ds); A.update(t); O.append((n,dict(t))); print('%-46s %8d %9d %9.0f | %d %d %d %d %d'%(n,t['runs'],t['beers'],t['hours'],t['copies'],t['not runs'],t['no time'],t['red'],t['touch']))
    print('%-46s %8d %9d %9.0f'%('ALL',A['runs'],A['beers'],A['hours']))
    json.dump(dict(groups=O,all=dict(A)),open(ROOT+'optimization/count.json','w'),indent=1)
