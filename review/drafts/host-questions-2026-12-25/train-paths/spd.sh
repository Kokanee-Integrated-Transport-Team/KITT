# spd.sh <name> <TOP>: speeds reached and beer times in Phase 1 to 3
cd /c/Users/Matthew/Ron/out-2026-12-24; T="$TEMP/kitt-maptest"; python -I - "$1" "$2" "$T" <<'PY'
import io,sys
n,top,T=sys.argv[1:]; h=io.open('train-paths/index.html' if n!='old' else 'train-paths-v28.html',encoding='utf-8').read().replace('TOP=30,',f'TOP={top},')
i=h.rindex('</body>'); io.open(f'{T}/sp{n}.html','w',encoding='utf-8').write(h[:i]+"""<script>{const K=kittTest,M=K.MPH,out=[],med=a=>a.sort((x,y)=>x-y)[a.length>>1];document.getElementById('speed').value=10;document.getElementById('speed').dispatchEvent(new Event('input'));
for(const [ph,id] of [[1,'or-b'],[2,'or-b'],[3,'or-b'],[3,'or-d']]){K.setPhase(ph);K.setRun(false);const L=[],B=[],F=[];let mx=0;for(let k=0;k<12;k++){for(let i=0;i<700+(k*577)%900;i++)for(const t of K.trains)if(t.on){K.step(t,33);if(!t.job&&t.sp>0)F.push(t.sp/M)}const m=K.state().made;document.getElementById(id).click();K.setRun(false);let n=0;while(K.state().made===m&&n<9000){for(const t of K.trains)if(t.on){K.step(t,33);if(t.job&&t.sp>0){B.push(t.sp/M);mx=Math.max(mx,t.sp/M)}}n++}L.push(n*.33/60)}
const s=a=>(a.reduce((x,y)=>x+y,0)/a.length).toFixed(0);out.push(`P${ph} ${id}: beer train average ${s(B)} mph, top ${mx.toFixed(0)}; others average ${s(F)}; minutes median ${med(L).toFixed(1)}, from ${L[0].toFixed(1)} to ${L[L.length-1].toFixed(1)}`)}document.body.innerHTML='<pre id=R>'+out.join('\\n')+'</pre>'}</script>"""+h[i:])
PY
timeout 80 "/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" --headless=new --user-data-dir="$T/psp$1" --virtual-time-budget=2000 --dump-dom "file:///$(cygpath -m "$T")/sp$1.html" 2>/dev/null | grep -A5 -oE '(id="R">)?P[123] or-.*' | sed "s/^/$1 $2: /;s/id=\"R\">//"
