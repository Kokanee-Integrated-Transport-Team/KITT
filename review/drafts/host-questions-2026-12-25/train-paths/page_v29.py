# v29: beer deliveries speed up and brake like a light train, a second clock in 1:87 time, a cancel button for every order
import io,sys
p='train-paths/index.html';h=io.open('train-paths-v28.html',encoding='utf-8').read()
def r(a,c,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:120]); h=h.replace(a,c)
r("TOP=30,UPS=t=>(t.L>150?.25:.5)*MPH/1000,DNS=t=>(t.L>150?.7:1)*MPH/1000,","TOP=30,UPS=t=>(t.job?2:t.L>150?.25:.5)*MPH/1000,DNS=t=>(t.job?2:t.L>150?.7:1)*MPH/1000,")
i=h.index("let clkS='';function clocks(){"); j=h.index('\n',i)
h=h[:i]+"""const hm87=q=>{const m=Math.floor(q*87/60000);return String(Math.floor(m/60)%100).padStart(2,'0')+':'+String(m%60).padStart(2,'0')};
let clkS='',clkL='';function clocks(){const A=trains.filter(t=>t.job).map(t=>[t.job,t.nm]),l=A.map(([j,n])=>j.n+n+j.to).join()+'|'+wait.map(j=>j.n+j.to).join(),k=A.map(([j])=>mmss(T0-j.t0)+hm87(T0-j.t0)).join(),B=j=>`<button type="button" data-x="${j.n}" aria-label="Cancel beer ${j.n}">Cancel</button>`;
 if(l!==clkL){clkL=l;clkS='';$('clocks').innerHTML=A.map(([j,n])=>`<div class="clk" title="Beer ${j.n} to ${TAG[j.to]}"><b>${n}</b><span class="t"></span><i>1:87</i><span class="t"></span>${B(j)}</div>`).join('')+wait.map(j=>`<div class="clk pend" title="Beer ${j.n} to ${TAG[j.to]}, waiting"><b>Beer ${j.n}</b>${led('--:--','#a3a4a8')}${B(j)}</div>`).join('')}
 if(k!==clkS){clkS=k;const S=$('clocks').querySelectorAll('.t');A.forEach(([j],i)=>{S[2*i].innerHTML=led(mmss(T0-j.t0),'#0000dd');S[2*i+1].innerHTML=led(hm87(T0-j.t0),'#d8121f')})}}
function cancel(n){const i=wait.findIndex(j=>j.n===n),t=trains.find(t=>t.job&&t.job.n===n);let m=`Beer ${n} is cancelled.`;if(i>=0)wait.splice(i,1);else if(t){if(t.job.st>1)m+=' It was on the train already. How a can gets back to the fridge is not designed yet.';t.job=null;t.at=-1;t.wait=0;t.go=0;give()}else return;show();say(m)}"""+h[j:]
r("ONAMES.forEach(k=>$('or-'+k).addEventListener","$('clocks').addEventListener('click',e=>{const b=e.target.closest('[data-x]');if(b)cancel(+b.dataset.x)});\nONAMES.forEach(k=>$('or-'+k).addEventListener")
i=h.index('.clk{display:flex'); j=h.index('@media(max-width:940px){.clocks',i)
h=h[:i]+".clk{display:flex;align-items:center;gap:5px;border:1px solid #8f9094;border-radius:3px;background:#fff;padding:2px 3px 2px 7px;font-size:11px;line-height:1.2;color:#3f4043}.clk b{font-weight:600}.clk i{font-style:normal;color:#6c6d6f}.clk .t{display:flex}.clk svg{width:42px;height:16px;flex:none}.clk.pend{border:1px dashed #9a9b9f;color:#77787d;background:#fff}.clk button{min-height:24px;padding:1px 7px;font-size:11px;border-radius:2px;margin-left:2px}"+h[j:]
r("bottom:3.5%;width:46%;","bottom:3.5%;width:62%;"); r("top:7%;bottom:auto;width:60%;","top:7%;bottom:auto;width:76%;")
r("The delivery clocks run at the chosen speed too: at 20x they run 20 times as fast.","A beer train on a delivery also starts and brakes four times as fast. The delivery clocks run at the chosen speed too: at 20x they run 20 times as fast. The blue clock shows minutes and seconds on the layout. The red one shows the same trip in 1:87 time, in hours and minutes: one minute on the layout counts as 87.")
r("setRun,show,setPhase,setAct,","setRun,show,setPhase,setAct,cancel,")
io.open(p,'w',encoding='utf-8',newline='\n').write(h)
