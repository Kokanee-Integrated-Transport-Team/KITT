import json,sys,io
B='C:/Users/Matthew/Ron/out-2026-12-24/layout-study/'; sys.path[:0]=[B,B+'dev']
import variants; from probe import probe
h=variants.patched(io.open(sys.argv[1],encoding='utf-8',newline='').read()); J=json.loads(sys.argv[2]); V=json.loads(sys.argv[3])
import re
a='function mark(){dirty=1;'; assert h.count(a)==1
h=h.replace(a,'function mark(){const q=(new Error).stack.split("\\n").slice(2,4).map(x=>x.trim().split(" ")[1]+x.slice(-9)).join(" < ");window.MK=window.MK||{};MK[q]=(MK[q]||0)+1;dirty=1;')
js=io.open(B+'m3.js',encoding='utf-8').read().replace("document.body.innerHTML='<pre id=R>'+JSON.stringify(out)","document.body.innerHTML='<pre id='+'R>'+(JSON.stringify(window.MK)+'\\n'+JSON.stringify(out))")
i=h.index('<body'); drv='<script>window.KITT_VAR=%s;window.T00=Date.now();window.LIMIT=60000;window.CAP=1200;window.JOBS=[%s];window.requestAnimationFrame=()=>0;</script>'%(json.dumps(V),json.dumps(J))
print(probe(h[:i]+drv+h[i:],js,95)[:3500])
