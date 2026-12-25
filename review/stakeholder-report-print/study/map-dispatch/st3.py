import json,sys,collections as C
from st2 import row
g=C.defaultdict(list)
for f in sys.argv[1:]:
    for l in open(f,encoding='utf-8'):
        r=json.loads(l); g[r['case']].append(r)
for k in sorted(g):
    print(row(k,g[k]))
    for r in g[k]:
        if r['dead'] or r['red'] or r['touch'] or r.get('cut'): print('   !!',r['seed'],r.get('cut'),r['dead'][:250],r['log'][:1])
