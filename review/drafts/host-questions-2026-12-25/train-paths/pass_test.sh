# pass_test.sh <page> <seeds> : how long PASS-01 stands still in Phase 3, in several settings (times in model minutes)
cd /c/Users/Matthew/Ron/out-2026-12-24; PG=$1; shift; T="$TEMP/kitt-maptest"; mkdir -p "$T"; TAGN=$(basename "$PG" .html)
for s in "$@"; do python -I - "$PG" "$s" "$T" "$TAGN" <<'PY'
import io,sys
pg,s,T,n=sys.argv[1:]; h=io.open(pg,encoding='utf-8').read(); i=h.index('<body'); j=h.rindex('</body>')
pre=f"<script>window.onerror=(m,u,l,c)=>{{document.title='ERR '+m+' '+l+':'+c}};Math.random=(a=>()=>{{a=a*16807%2147483647;return a/2147483647}})({s}*7919+1);try{{localStorage.clear()}}catch(e){{}}</script>"
run="""<script>try{const K=kittTest,out=[],$=i=>document.getElementById(i),st=()=>K.trains.map(t=>t.id+(t.on?'':'(off)')+(t.dir===false?'<':'>')+(t.st||'-')+'@'+t.path.map(e=>e[0]).join('/')+(t.q&&t.q.length?'*':'')+(t.job?'j'+t.job.st+t.job.to:'')+(t.wait>0?'w':'')+(t.pkd?'P':'')).join(' ');
const CS=[['plain',[],0],['light',[],2200],['busy',[],700],['all, light',['c','n','a2'],2200],['all, busy',['c','n','a2'],700]];
for(const [nm,on,every,tog] of CS){$('ph1').click();$('ph3').click();for(const k of ['a2','c','n'])K.setAct(k,on.includes(k));K.setRun(false);$('speed').value=20;$('speed').dispatchEvent(new Event('input'));
 const pa=K.trains[3];const BT=[],J0={};let fmx=0,fst=0,fm=0,stall=0,mx=0,who='',mv=0,dist=0,first=-1,off=0;const N=9000;for(let i=0;i<N;i++){if(every&&i%every===50){const B=[...document.querySelectorAll('.ord button')].filter(b=>!b.hidden);B[(i/50|0)%B.length].click();K.setRun(false)}
  if(tog&&i%1500===700){const t=K.trains[(i/1500|0)%3];K.power(t,!t.on);K.setRun(false)}
  for(const t of K.trains)if(t.on){const j0=t.job,m0=K.state().made,m=K.step(t,33);if(j0&&K.state().made>m0)BT.push((K.T0()-j0.t0)/60000);if(t.id==='fr'){if(m>0){fm++;fst=0}else if(++fst>fmx)fmx=fst}if(t===pa){dist+=m;if(m>0){mv++;stall=0;if(first<0)first=i}else if(++stall>mx){mx=stall;who=st()}}}if(!pa.on)off++}
 out.push(nm+': first '+(first*.011).toFixed(1)+', moving '+Math.round(mv/N*100)+' %, longest '+(mx*.011).toFixed(1)+' min; freight moving '+Math.round(fm/N*100)+' %, longest '+(fmx*.011).toFixed(1)+'; beers '+BT.length+(BT.length?' avg '+(BT.reduce((a,b)=>a+b,0)/BT.length).toFixed(1)+' middle '+BT.sort((a,b)=>a-b)[BT.length>>1].toFixed(1)+' min, worst '+BT[BT.length-1].toFixed(1):'')+(window.LONG?' ['+who+']':'')+(stall>2000?' STUCK AT END '+st():''))}
document.body.innerHTML='<pre id=R>'+out.join('\\n').replace(/</g,'&lt;')+'</pre>'}catch(e){document.body.innerHTML='<pre id=R>EXC '+e.stack+'</pre>'}</script>"""
io.open(f'{T}/pt-{n}-{s}.html','w',encoding='utf-8').write(h[:i]+pre+h[i:j]+run+h[j:])
PY
( timeout 100 "/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" --headless=new --user-data-dir="$T/pt$TAGN$s" --virtual-time-budget=2000 --dump-dom "file:///$(cygpath -m "$T")/pt-$TAGN-$s.html" 2>/dev/null > "$T/pt-$TAGN-$s.out"; python -I - "$T/pt-$TAGN-$s.out" "$s" <<'PY'
import sys,re,html
d=open(sys.argv[1],encoding='utf-8',errors='replace').read(); m=re.search(r'<pre id="?R"?>(.*?)</pre>',d,re.S); t=re.search(r'<title>(.*?)</title>',d)
print('== seed',sys.argv[2]); print(html.unescape(m.group(1)) if m else 'NO RESULT '+(t.group(1) if t else '')+str(len(d)))
PY
) & done; wait
