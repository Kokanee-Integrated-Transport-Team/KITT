import json,sys,io
B='C:/Users/Matthew/Ron/out-2026-12-24/layout-study/'; sys.path[:0]=[B,B+'dev']
import variants; from probe import probe
h=variants.patched(io.open(sys.argv[1],encoding='utf-8',newline='').read())
js=io.open(B+'m3.js',encoding='utf-8').read()
# time counters
pre="const TM={},wrap=(o,k,n)=>{const f=o[k];o[k]=function(...a){const t=performance.now(),r=f.apply(this,a);TM[n]=(TM[n]||0)+performance.now()-t;TM[n+'#']=(TM[n+'#']||0)+1;return r}};for(const k of ['go','clear','ahead','safeSet','setPhase','calm','graph','spot','show','mark'])if(kittTest[k])wrap(kittTest,k,k);"
js=js.replace("document.body.innerHTML='<pre id=R>'+JSON.stringify(out)","document.body.innerHTML='<pre id='+'R>'+(JSON.stringify(window.TM)+'\\n'+JSON.stringify(window.TX||{})+'\\n'+JSON.stringify(out.map(r=>[r.id,r.ms,r.pms,r.T,r.pn])))")
for a,n in [('function step(t,dt){','step'),('function traffic(){','traffic'),('function allow','')]: pass
def tim(name,sig):
    global h
    i=h.index('function %s('%name); assert h.count('function %s('%name)==1
    j=h.index('){',i); args=h[i+len('function %s('%name):j]; call=','.join(x.split('=')[0] for x in args.split(','))
    h=h[:i]+"function %s(%s){const t9=performance.now(),r9=%s9(%s);window.TX=window.TX||{};TX['%s']=(TX['%s']||0)+performance.now()-t9;TX['%s#']=(TX['%s#']||0)+1;return r9}\nfunction %s9(%s){"%(name,args,name,call,name,name,name,name,name,args)+h[j+2:]
for n in ('traffic','fixed','yields','creston','ctRes','safeSet','goalsOf','dispatch','adopt','ahead0','stop','resting','toGo'): 
    try: tim(n,'')
    except (AssertionError,ValueError) as e: print('skip',n)
J=[{"id":m,"phase":3,"load":"A","act":"bd","to":"bd"[k%2],"seed":7+k,"dirs":dict(zip(('b1','b2','fr','pa'),m))} for k,m in enumerate(['>>>>','<<<<','><><','<<>>'])]
i=h.index('<body'); drv='<script>window.KITT_VAR=%s;window.T00=Date.now();window.LIMIT=60000;window.WARM=[1500,300];window.JOBS=%s;window.requestAnimationFrame=()=>0;</script>'%(json.dumps({'gone':[],'add':json.loads(sys.argv[2])}),json.dumps(J))
js=pre.replace("const TM={}","const TM=window.TM={}")+js; print(probe(h[:i]+drv+h[i:],js,95)[:3500])
