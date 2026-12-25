import sys,io,json,re
sys.path[:0]=['C:/Users/Matthew/Ron/out-2026-12-24/layout-study','C:/Users/Matthew/Ron/out-2026-12-24/layout-study/dev']
import variants,mkrunlist as m
from probe import probe
from concurrent.futures import ThreadPoolExecutor
pg=sys.argv[1]; h=variants.patched(io.open(pg,encoding='utf-8',newline='').read())
C=[dict(ph=p,load=l,un=u) for p in (1,2,3) for l in m.LOAD[p] for u in m.subsets(m.UN[p])]
js=io.open('C:/Users/Matthew/Ron/out-2026-12-24/layout-study/check/geo.js',encoding='utf-8').read()
def go(l):
    i=h.index('<script>'); q=h[:i]+'<script>window.KITT_VAR=%s;window.CASES=%s</script>'%(json.dumps(dict(gone=l['gone'],add=l['add'])),json.dumps(C))+h[i:]
    return l['id'],probe(q,js)
S=[l for l in m.LAY if not len(sys.argv)>2 or l['id'] in sys.argv[2].split(',')]
with ThreadPoolExecutor(4) as e:
    for i,r in e.map(go,S): print('==',i); print(r if i in('base','base plus S2','all sidings out plus S2') or 'ERR' in r else r.split('\n')[0])
