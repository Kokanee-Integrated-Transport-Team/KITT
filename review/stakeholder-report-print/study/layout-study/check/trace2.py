import sys,io,json
B='C:/Users/Matthew/Ron/out-2026-12-24/layout-study/'
sys.path[:0]=[B,B+'dev']
import variants
from probe import probe
c=json.loads(sys.argv[2]); h=variants.patched(io.open(B+'base_today.html',encoding='utf-8',newline='').read()); i=h.index('<script>')
print(probe(h[:i]+'<script>window.KITT_VAR=%s;window.CASE=%s</script>'%(sys.argv[1],json.dumps(c))+h[i:],io.open(B+'check/trace2.js',encoding='utf-8').read(),90))
