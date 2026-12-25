import json,sys,collections as C
from st2 import row
g=C.defaultdict(list)
for f in sys.argv[1:]:
    for l in open(f,encoding='utf-8'):
        r=json.loads(l); g[(str(r['case'].split('#')[1:]),len(r['beers']))].append(r)
for k in sorted(g): print(row(' '.join(map(str,k)),g[k]))
