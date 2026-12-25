# dwell.sh <name> <load+unload seconds each>: beer times with shorter stops at the lifts
cd /c/Users/Matthew/Ron/out-2026-12-24; T="$TEMP/kitt-maptest"; python -I - "$1" "$2" "$T" <<'PY'
import io,sys
n,s,T=sys.argv[1:]; h=io.open('train-paths/index.html',encoding='utf-8').read(); assert h.count('DWELL=45000')==1; h=h.replace('DWELL=45000',f'DWELL={int(float(s)*1000)}'); i=h.rindex('</body>')
io.open(f'{T}/dw{n}.html','w',encoding='utf-8').write(h[:i]+"""<script>{const K=kittTest,out=[];document.getElementById('speed').value=10;document.getElementById('speed').dispatchEvent(new Event('input'));
for(const [ph,id] of [[1,'or-b'],[2,'or-b'],[3,'or-b'],[3,'or-d']]){K.setPhase(ph);K.setRun(false);const L=[];for(let k=0;k<14;k++){for(let i=0;i<500+(k*577)%900;i++)for(const t of K.trains)if(t.on)K.step(t,33);const m=K.state().made;document.getElementById(id).click();K.setRun(false);let n=0;while(K.state().made===m&&n<9000){for(const t of K.trains)if(t.on)K.step(t,33);n++}L.push(n*.33/60)}L.sort((a,b)=>a-b);
// how many beers in an hour when orders never stop
const m0=K.state().made;let n=0;for(;n<10909;n++){if(n%60===0&&K.state().wait<3){document.getElementById(id).click();K.setRun(false)}for(const t of K.trains)if(t.on)K.step(t,33)}const hr=K.state().made-m0;K.trains.forEach(t=>{});[...document.querySelectorAll('#clocks [data-x]')].forEach(b=>b.click());K.setRun(false);
out.push(`P${ph} ${id}: median ${L[7].toFixed(1)} min, 90% ${L[12].toFixed(1)}; ${hr} beers an hour`)}document.body.innerHTML='<pre id=R>'+out.join('\\n')+'</pre>'}</script>"""+h[i:])
PY
timeout 85 "/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" --headless=new --user-data-dir="$T/pdw$1" --virtual-time-budget=2000 --dump-dom "file:///$(cygpath -m "$T")/dw$1.html" 2>/dev/null | grep -oE '(id="R">)?P[123] or-.*' | sed "s/^/$2 s: /;s/id=\"R\">//;s/<.*//"
