import io,subprocess,tempfile,re,json,concurrent.futures as cf,statistics as st,sys
O='C:/Users/Matthew/Ron/out-2026-12-24/'; E='C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'
js="""<script>addEventListener('load',()=>{const o=document.createElement('pre');o.id='RES';try{const K=window.kittTest,$=i=>document.getElementById(i);K.setRun(false);$('ph3').click();K.setRun(false);$('speed').value=20;$('speed').dispatchEvent(new Event('input'));
const t0=Date.now(),run={},done=[],r={red:0,pass:0,touch:0};let turned=-1,made=K.state().made,sim=0;
const near=()=>{const p=K.trains.filter(t=>t.on).map(t=>{const H=K.headAt(t),a=[];for(let d=1;d<t.L;d+=4)a.push(K.spot(t,H-d));return a});for(let a=0;a<p.length;a++)for(let b=0;b<a;b++)for(const u of p[a])for(const v of p[b])if(Math.hypot(u[0]-v[0],u[1]-v[1])<6)return 1;return 0};
const pa=K.trains.find(t=>t.id==='pa');let i=0;
for(;i<6500&&performance.now()<48000;i++){if(i===200&&TURN){const b=$('p-pa');if(b.getAttribute('aria-pressed')!=='true')b.click();$('turn').click();K.setRun(false)}
 if(i%40===0){const s=K.state(),n=s.wait+s.jobs.filter(j=>j!==null).length;if(n<2){$(i%80?'or-b':'or-d').click();K.setRun(false)}}
 K.draw();for(const t of K.trains)if(t.on){const e=t.path[t.path.length-1],g=K.sig.find(s=>s.s===e[0]&&s.f===e[1]),h0=t.h;K.step(t,34);if(g&&h0<=g.o&&(t.path[t.path.length-1][0]!==e[0]||t.h>g.o)){r.pass++;if(!g.v)r.red++}
  if(t.job)run[t.job.n]=[i,(run[t.job.n]||[0,i])[1]]}
 if(turned<0&&pa.dir===false&&!pa.turn)turned=i;if(i%50===0)r.touch+=near()}
r.steps=i;r.beers=K.state().made-made;r.turned=turned<0?null:Math.round((turned-200)*.68);const now=K.trains.filter(t=>t.job).map(t=>t.job.n);r.times=Object.entries(run).filter(([n])=>!now.includes(+n)).map(([n,[b,a]])=>Math.round((b-a)*.68));r.open=now.map(n=>Math.round((i-run[n][1])*.68));o.textContent=JSON.stringify(r)}catch(e){o.textContent='ERR '+e.stack}document.body.append(o)})</script>"""
def one(a):
    pg,turn,seed=a; h=io.open(O+pg,encoding='utf-8').read(); d=tempfile.mkdtemp(); f=d+'/p.html'; i=h.index('<body')
    io.open(f,'w',encoding='utf-8').write(h[:i]+f'<script>Math.random=(a=>()=>{{a=a*16807%2147483647;return a/2147483647}})({seed*7919+1})</script>'+h[i:].replace('</body>',js.replace('TURN',str(turn))+'</body>'))
    try: t=subprocess.run([E,'--headless=new','--disable-gpu',f'--user-data-dir={d}/u','--dump-dom','file:///'+f],capture_output=True,timeout=72).stdout.decode('utf-8','replace')
    except subprocess.TimeoutExpired: return a,'timeout'
    m=re.search(r'id="RES">(.*?)</pre>',t,re.S); return a,m[1] if m else 'none'
A=[(p,t,s) for p in ('map-dispatch/base.html','map-dispatch/index.html') for t in (1,) for s in range(1,7)]
R={}
with cf.ThreadPoolExecutor(12) as x:
    for a,v in x.map(one,A):
        print(a,v[:330]); 
        if v[0]=='{': R.setdefault(a[0],[]).append(json.loads(v))
for k,l in R.items():
    t=sorted(x for r in l for x in r['times']+r['open']); print(k,'beers',sum(r['beers'] for r in l),'median',st.median(t)/60,'worst',t[-1]/60,'min; red',sum(r['red'] for r in l),'touch',sum(r['touch'] for r in l),'turned',[r['turned'] for r in l])
