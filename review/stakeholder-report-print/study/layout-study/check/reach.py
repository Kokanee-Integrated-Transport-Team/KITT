import sys,io,json
B='C:/Users/Matthew/Ron/out-2026-12-24/layout-study/'
sys.path[:0]=[B,B+'dev']
import variants,mkrunlist as m
from probe import probe
from concurrent.futures import ThreadPoolExecutor
h=variants.patched(io.open(B+sys.argv[1],encoding='utf-8',newline='').read()); js=io.open(B+'check/'+(sys.argv[4] if len(sys.argv)>4 else 'reach.js')+'',encoding='utf-8').read()
def go(l):
    i=h.index('<script>'); return l['id'],probe(h[:i]+'<script>window.KITT_VAR=%s;window.LOADS=%s</script>'%(json.dumps(dict(gone=l['gone'],add=l['add'])),json.dumps(sys.argv[3].split('/')))+h[i:],js,90)
S=[l for l in m.LAY if l['id'] in sys.argv[2].split(',')]
with ThreadPoolExecutor(4) as e:
    for i,r in e.map(go,S): print('==',i); print('\n'.join(x for x in r.split('\n') if not x.endswith(" all")))
