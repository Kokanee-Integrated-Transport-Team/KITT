import json,sys,io
B='C:/Users/Matthew/Ron/out-2026-12-24/layout-study/'; sys.path[:0]=[B,B+'dev']
import variants; from probe import probe
h=variants.patched(io.open(B+'base_today.html',encoding='utf-8',newline='').read())
js=io.open(B+'m3.js',encoding='utf-8').read().replace("document.body.innerHTML='<pre id=R>'+JSON.stringify(out)","const own=K.own();document.body.innerHTML='<pre id='+'R>'+('' +K.trains.filter(t=>t.on).map(t=>t.id+(t.dir?'>':'<')+' h'+t.h.toFixed(0)+' turn '+t.turn+' '+t.path.map(e=>e.join(':')).join(' ')+' ~ '+t.q.map(e=>e.join(':')).join(' ')+'\\n   ahead '+K.ahead(t,1e9).filter(c=>!c.body).slice(0,12).map(c=>c.r+(c.t?'t':'')+'#'+c.n+'('+[...new Set(c.r.map(r=>own[r]||'-'))]+')').join(' ')).join('\\n')+'\\nmix '+K.mix()+' PS '+JSON.stringify(K.PS)+JSON.stringify(out))")
i=h.index('<body'); J={"id":"x","phase":3,"load":"A","act":"bd","to":"b","seed":7,"dirs":{"b1":"<","b2":"<","fr":"<","pa":"<"},"turn":"fr"}
drv='<script>window.KITT_VAR=%s;window.T00=Date.now();window.LIMIT=60000;window.JOBS=[%s];window.requestAnimationFrame=()=>0;</script>'%(json.dumps({'gone':[],'add':['TB'],'lt':1}),json.dumps(J))
assert 'const own=K.own();document' in js
print(probe(h[:i]+drv+h[i:],js,95)[:6000])
