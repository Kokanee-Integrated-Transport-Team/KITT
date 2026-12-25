import json
def rd(f): return {(r['case'],r['seed']):r for r in map(json.loads,open(f))}
B='C:/Users/Matthew/Ron/out-2026-12-24/layout-study/'
a=rd(B+'tools/eq_a.jsonl'); n=rd(B+'check/eq_new.jsonl')
def f(r): return (json.dumps([{k:v for k,v in b.items() if k!='pred'} for b in r['beers']]),json.dumps(r['dist']),json.dumps(r['laps']))
print(len(a),len(n),'same as untouched',sum(f(n[k])==f(a[k]) for k in n if k in a))
for k in n:
    if k in a and f(n[k])!=f(a[k]): print(k,a[k]['beers'][0]['total'],n[k]['beers'][0]['total'],a[k]['dist'],n[k]['dist'])
