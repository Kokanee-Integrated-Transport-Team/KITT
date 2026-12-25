# beer_time.sh <seeds...>: minutes from order to delivery in the live map page
cd /c/Users/Matthew/Ron/out-2026-12-24; T="$TEMP/kitt-maptest"; mkdir -p "$T"
for s in "$@"; do python -I - "$s" "$T" <<'PY'
import io,sys
s,T=sys.argv[1:]; h=io.open('train-paths/index.html',encoding='utf-8').read(); t=io.open('map-test5.js',encoding='utf-8').read()
drv=f"<script>window.onerror=(m,u,l,c)=>{{document.title='ERR '+m+' '+l}};window.SEED={s};Math.random=(a=>()=>{{a=a*16807%2147483647;return a/2147483647}})({s}*7919+1);</script>"
run="<script>"+t+"""
try{const o=window.kittRun4(),K=o.K,out=[];o.setSpd(10);
for(const [nm,ph,all,pl] of [['P1 beer trains only',1,0,''],['P1 with freight',1,1,''],['P2 beer trains only',2,0,''],['P2 with freight',2,1,''],['P3 to B, all trains',3,1,''],['P3 to D, all trains',3,1,'D']]){K.setPhase(ph);
 K.trains.forEach(t=>{const w=t.id[0]==='b'||(all&&(t.id!=='pa'||ph===3));if(w!==!!t.on)K.power(t,w)});K.setRun(false);const L=[];
 for(let k=0;k<5;k++){const w=600+o.R(1800);for(let i=0;i<w;i++)for(const t of K.trains)if(t.on)K.step(t,33);const m0=K.state().made;document.getElementById(pl==='D'?'or-d':'or-b').click();K.setRun(false);let n=0;while(K.state().made===m0&&n<20000){for(const t of K.trains)if(t.on)K.step(t,33);n++}L.push((n*.033*(+document.getElementById('speed').value)/60).toFixed(1))}
 out.push(nm+''+': '+L.join(' '))}
const F=document.getElementById('facts').innerText;out.push(F.replace(/\\s+/g,' '));document.body.innerHTML='<pre id=R>'+out.join('\\n')+'</pre>'}catch(e){document.body.innerHTML='<pre id=R>EXC '+e.stack+'</pre>'}</script>"""
i=h.index('<body'); io.open(f'{T}/bt{s}.html','w',encoding='utf-8').write(h[:i]+drv+h[i:].replace('</body>',run+'</body>'))
PY
( timeout 90 "/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" --headless=new --user-data-dir="$T/pbt$s" --virtual-time-budget=2000 --dump-dom "file:///$(cygpath -m "$T")/bt$s.html" 2>/dev/null > "$T/bt$s.out"; python -I - "$T/bt$s.out" <<'PY'
import sys,re,html
sys.stdout.reconfigure(encoding='utf-8')
d=open(sys.argv[1],encoding='utf-8',errors='replace').read(); m=re.search(r'<pre id="?R"?>(.*?)</pre>',d,re.S); print(html.unescape(m.group(1)) if m else 'NONE '+str(re.search('<title>.*?</title>',d)),'\n')
PY
) & done; wait
