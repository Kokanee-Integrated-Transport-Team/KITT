# v32: the 1:87 time is small and under the blue clock, with the kilometres travelled; all-time distance per train and in all
import io
p='train-paths/index.html';h=io.open(p,encoding='utf-8').read()
def r(a,c,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:120]); h=h.replace(a,c)
r("let clkS='',clkL='';function clocks(){const A","""// distance: one map unit is 1/M metre on the layout, and 87 times that in real life. The all-time distance is kept in this browser
const km=u=>u/M*87/1000,kmT=u=>{const k=km(u);return (k<10?k.toFixed(2):k<100?k.toFixed(1):Math.round(k).toLocaleString('en-CA'))+' km'},far=(()=>{try{return JSON.parse(localStorage.getItem('kitt-far'))||{}}catch(e){return{}}})();
let farT=0;function keepFar(){const n=Date.now();if(n-farT<2000)return;farT=n;try{localStorage.setItem('kitt-far',JSON.stringify(far))}catch(e){}const s=trains.reduce((a,t)=>a+(far[t.id]||0),0);$('far').textContent=`All trains, all time: ${kmT(s)} at 1:87, ${Math.round(s/M).toLocaleString('en-CA')} m on the layout`;trains.forEach(t=>$('f-'+t.id).textContent='All time '+kmT(far[t.id]||0))}
let clkS='',clkL='';function clocks(){keepFar();const A""")
r("k=A.map(([j])=>mmss(T0-j.t0)+hm87(T0-j.t0)).join()","k=A.map(([j])=>mmss(T0-j.t0)+hm87(T0-j.t0)+kmT(j.d||0)).join()")
r('<b>${n}</b><span class="t"></span><i>1:87</i><span class="t"></span>${B(j)}</div>','<b>${n}</b><span class="tt"><span class="t"></span><span class="u"><i>1:87</i> <em></em></span></span>${B(j)}</div>')
r("const S=$('clocks').querySelectorAll('.t');A.forEach(([j],i)=>{S[2*i].innerHTML=led(mmss(T0-j.t0),'#0000dd');S[2*i+1].innerHTML=led(hm87(T0-j.t0),'#d8121f')})","const S=$('clocks').querySelectorAll('.t'),V=$('clocks').querySelectorAll('.u em');A.forEach(([j],i)=>{S[i].innerHTML=led(mmss(T0-j.t0),'#0000dd');V[i].textContent=hm87(T0-j.t0).replace(':',' h ')+' min, '+kmT(j.d||0)})")
r(".clk .t{display:flex}",".clk .t{display:flex}.clk .tt{display:grid;gap:1px}.clk .u{font-size:9px;line-height:1.1;white-space:nowrap;color:#6c6d6f}.clk .u em{font-style:normal;color:var(--red);font-weight:500}#far{margin:2px 0 0;font-size:13px;color:var(--soft)}")
r("${t.id[0]==='b'?`<small class=\"st\" id=\"s-${t.id}\"></small>`:''}","${t.id[0]==='b'?`<small class=\"st\" id=\"s-${t.id}\"></small>`:''}<small id=\"f-${t.id}\"></small>")
r('<p id="orders" class="say" aria-live="polite" aria-atomic="true"></p>','<p id="orders" class="say" aria-live="polite" aria-atomic="true"></p><p id="far"></p>')
# every metre a train really moves is counted, on its order and for all time
r("function tick(n){","const go=(t,dt)=>{const m=step(t,dt)||0;if(m>0){far[t.id]=(far[t.id]||0)+m;if(t.job)t.job.d=(t.job.d||0)+m}return m};\nfunction tick(n){")
r("if(t.on)step(t,dt/n);draw()","if(t.on)go(t,dt/n);draw()")
r("The red one shows the same trip in 1:87 time, in hours and minutes: one minute on the layout counts as 87.","The small red line shows the same trip at 1:87: the time (one minute on the layout counts as 87) and the distance in real kilometres. The all-time distance is kept in your browser, for each train and for all together.")
r("setAct,cancel,","setAct,cancel,go,far,")
io.open(p,'w',encoding='utf-8',newline='\n').write(h)
