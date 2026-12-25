# run_map_tests.sh <name> <steps> <seeds...> : headless runs of the map page, one Edge per seed
cd /c/Users/Matthew/Ron/out-2026-12-24; N=$1; S=$2; shift 2; T="$TEMP/kitt-maptest"; mkdir -p "$T"
for s in "$@"; do python -I - "$s" "$S" "$T" "$N" <<'PY'
import io,sys
import os
PAGE=os.environ.get('PAGE','train-paths/index.html')
s,S,T,N=sys.argv[1:]
h=io.open('C:/Users/Matthew/Ron/out-2026-12-24/'+PAGE+'',encoding='utf-8').read(); t=io.open('C:/Users/Matthew/Ron/out-2026-12-24/map-test5.js',encoding='utf-8').read()
drv=f"""<script>window.onerror=(m,u,l,c)=>{{document.title='ERR '+m+' '+l+':'+c}};window.SEED={s};Math.random=(a=>()=>{{a=a*16807%2147483647;return a/2147483647}})({s}*7919+1);</script>"""
run=f"""<script>{t}
try{{const o=window.kittRun4(),out=[];const E=(n)=>Array.from({{length:n}},(_,i)=>200+i*Math.floor({S}/(n+2)));o.setSpd(40);
for(const [nm,ph,opt] of {io.open('C:/Users/Matthew/Ron/out-2026-12-24/map-cases.js',encoding='utf-8').read()}){{o.K.setPhase(ph);if(opt.all)o.K.trains.forEach(t=>{{if(!t.on&&(t.id!=='pa'||ph===3))o.K.power(t,true)}});for(const k of ['a2','c','n','d','b'])o.K.setAct(k,!opt.on?k==='b'||k==='d':opt.on.includes(k));if(opt.cr){{const b=document.getElementById('p-b1');if(b.getAttribute('aria-pressed')!=='true')b.click();document.querySelector('[data-r=cr]').click()}}o.K.setRun(false);if(opt.orders)opt.order=E(opt.orders);out.push(nm+': '+o.run({S},opt))}}
document.body.innerHTML='<pre id=R>'+out.join('\\n').replace(/</g,'&lt;')+'</pre>'}}catch(e){{document.body.innerHTML='<pre id=R>EXC '+e.stack+'</pre>'}}</script>"""
i=h.index('<body'); io.open(f'{T}/{N}{s}.html','w',encoding='utf-8').write(h[:i]+drv+h[i:].replace('</body>',run+'</body>'))
PY
( timeout 100 "/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" --headless=new --user-data-dir="$T/p$N$s" --virtual-time-budget=2000 --dump-dom "file:///$(cygpath -m "$T")/$N$s.html" 2>/dev/null > "$T/$N$s.out"; python -I - "$T/$N$s.out" "$s" <<'PY'
import sys,re,html
d=open(sys.argv[1],encoding='utf-8',errors='replace').read(); m=re.search(r'<pre id="?R"?>(.*?)</pre>',d,re.S); t=re.search(r'<title>(.*?)</title>',d)
print('seed',sys.argv[2],html.unescape(m.group(1)) if m else ('NO RESULT '+(t.group(1) if t else '')+' '+str(len(d))))
PY
) & done; wait
