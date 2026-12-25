// random presses on every control of the page, with checks at every step. SEED, OPT come from x_run.py
const T=K.trains,$=i=>document.getElementById(i),on=()=>T.filter(t=>t.on),DT=OPT.speed>10?340/OPT.speed:34;let sd=SEED*7919+1;const R=n=>{sd=(sd*1103515245+12345)%2147483648;return(sd>>8)%n};for(let i=0;i<5;i++)R(9);
const SP=OPT.speed||10;$('speed').value=SP;$('speed').dispatchEvent(new Event('input'));K.setRun(false);const Q=()=>K.T0();
const r={seed:SEED,red:0,touch:0,thrown:0,own:0,jump:0,dead:'',starve:[],late:[],log:[],n:0,acts:0,beers:0,maxms:0,time:0,stuckBeer:''},H=[];
const S=()=>on().map(t=>t.id+(t.path.length&&t.path[t.path.length-1][1]?'>':'<')+t.path.map(e=>e[0]).join('/')+'~'+t.q.map(e=>e[0]).join('/')+' h'+Math.round(t.h)+(t.turn?'!'+t.turn:'')+(t.crOn?' CR':'')+(t.free?' free':'')+(t.job?' j'+t.job.st+t.job.to:'')).join(' | ')+' P'+K.phase()+(K.mix()?'m':'')+(K.want()?'w':'')+' {'+(document.getElementById('dm-f')&&document.getElementById('dm-f').getAttribute('aria-pressed')==='true'?'FIXED ':'')+T.map(t=>t.loop[0]).join('')+(document.getElementById('disp')||{}).textContent+'}';
const L=m=>{if(r.log.length<8)r.log.push(Math.round(Q()/1000)+' '+m+' || '+S()+' || '+H.slice(-6).join(', '))};
const near=()=>{const p=on().map(t=>{const h=K.headAt(t),a=[];for(let d=1;d<t.L;d+=4)a.push(K.spot(t,h-d));return a});for(let a=0;a<p.length;a++)for(let b=0;b<a;b++)for(const u of p[a])for(const v of p[b])if(Math.hypot(u[0]-v[0],u[1]-v[1])<6)return 1;return 0};
const st={},th={},seen={};let still=0,lt=Q();
let PV0='',PV1='';const step=()=>{PV1=PV0;PV0=S()+' OWN '+JSON.stringify(K.own());let any=0;for(const t of [...T].sort(K.first1)){if(!t.on)continue;const e=t.path[t.path.length-1],g=!t.crOn&&K.sig.find(s=>s.s===e[0]&&s.f===e[1]),h0=t.h,c=g&&h0<=g.o&&g.o-h0<4*SP/10+1,v=c?K.clear(g)[0]:1,cr=t.crOn;const a=performance.now(),m=K.go(t,DT);r.maxms=Math.max(r.maxms,performance.now()-a);if(!t.on)continue;const e2=t.path[t.path.length-1];
  if(c&&!cr&&!t.crOn&&!v&&!(t.path.length===1&&e2[0]===e[0]&&e2[1]!==e[1])&&(e2!==e||t.h>g.o)){r.red++;L('RED '+t.id+' '+g.s)}
  if(m>0||t.wait>0||t.pkd||on().some(t=>t.crOn)){st[t.id]=0;if(m>0||t.wait>0)any=1}else st[t.id]=(st[t.id]||0)+DT*SP;
  if(st[t.id]>1.8e6&&!t._sv){t._sv=1;r.starve.push(t.id+' '+Math.round(Q()/1000));L('STARVE '+t.id)}if(!st[t.id])t._sv=0;
  if((K.mix()||K.nxt)&&!t.crOn){const en=K.ends[e2[0]],al=en[e2[1]?3:1],k=e2[0],nx=K.mix()?t.q[0]?t.q[0][0]+t.q[0][1]:'':K.nxt(e2,t).join('');if(t.h>K.len[k]-al+1){if(th[t.id]&&th[t.id][0]===e2&&th[t.id][1]!==nx&&th[t.id][1]){r.thrown++;L('THROWN '+t.id+' '+th[t.id][1]+'->'+nx)}th[t.id]=[e2,nx]}else th[t.id]=null}else th[t.id]=null}
 r.n++;if(r.n%8===0){if(near()){r.touch++;L('TOUCH')}const o=K.own();for(const t of on())if(!t.crOn)for(const c of K.ahead(t,1))if(c.body&&!c.r.every(x=>o[x]===t.id)){r.own++;L('NOT OWNED '+t.id+' '+c.r+' BEFORE '+PV0+' NOW '+JSON.stringify(o))}}
 if(on().length&&Math.abs(Q()-lt-DT*SP)>.01*(OPT.tour3?1:1)&&!TOUR)r.time++;lt=Q();
 still=any||on().some(t=>t.crOn)&&!T.some(t=>t.job)||!on().some(t=>!t.pkd&&!t.crOn)?0:still+DT*SP;if(still>6e5&&K.fix&&K.fix()&&!r.dead){K.draw();(r.said=r.said||[]).push($('disp').textContent);H.push('SAID dm-a');$('dm-a').click();K.setRun(false);still=0}else if(still>(OPT.dead||6e5)&&!r.dead){r.dead=Math.round(Q()/1000)+' '+S();L('DEAD')}
 if(OPT.w&&still>5e5&&!r.pp){r.pp=1;const q=K.setup();r.log=[];r.log.push(JSON.stringify(q.I.trains));const t=q.I.trains.find(t=>t.id==='fr');r.log.push(JSON.stringify(q.C.moves(t.len,'S1',false).map(m=>[m.to,m.d,m.lv,m.via.join('/')])));r.log.push([...K.safeSet(q.T,q.T.map(t=>t.dir))].join(' '));const R=q.C.plan(q.I);r.log.push(JSON.stringify({c:R.cost,s:R.seq.length,sims:R.sims}));const R2=q.C.plan({...q.I,trains:q.I.trains.map(t=>({...t,avoid:{}}))});r.log.push('noavoid '+JSON.stringify({c:R2.cost,s:R2.seq.map(m=>m.to),sims:R2.sims}))}if(0&&OPT.w&&still>=1.2e5&&r.n%150===0&&r.log.length<20)r.log.push(Math.round(Q()/1000)+' still '+Math.round(still/1000)+' '+S()+' relay '+K.relay()+' none '+K.PS.none+' rej '+K.PS.rej+' lost '+K.PS.lost+' n '+K.PS.n+' bad '+K.PS.bad+' st '+on().map(t=>t.id+Math.round((t.stall||0)/1000)+t.loop));for(const t of on())if(t.job){const n=t.job.n;if(!seen[n]){seen[n]=1;r.beers++}if(Q()-t.job.t0>2.7e6&&!seen['l'+n]){seen['l'+n]=1;r.late.push(n+t.job.to);L('LATE '+n+t.job.to)}}};
let TOUR=false;const vis=b=>b&&!b.hidden&&!b.disabled&&!(b.closest('[hidden]'));
const press=(id,b)=>{if(!vis(b))return;H.push(Math.round(Q()/1000)+id);b.click();K.setRun(false);r.acts++};
const cat=OPT.cat||'order order order order cancel route opt power power phase mode way turn turn ltb act mode2 free deliver tour tour'.split(' ');
const act=()=>{const c=cat[R(cat.length)];if(c==='order'){const o=['b','c','n','d'].filter(k=>vis($('or-'+k)));if(o.length){const k=o[R(o.length)];const nn=R(8)?1:4;for(let i=0;i<nn;i++)press('or-'+k,$('or-'+k))}}
 else if(c==='cancel'){K.draw();const B=[...document.querySelectorAll('#clocks [data-x]')];if(B.length)press('cancel',B[R(B.length)])}
 else if(c==='route'){sel();const B=[...document.querySelectorAll('[data-r]')].filter(vis);if(B.length){const b=B[R(B.length)];press('r-'+b.dataset.r,b)}}
 else if(c==='opt'){sel();const k=['north','south'][R(2)];press('o-'+k,$('o-'+k))}
 else if(c==='power'){const t=T[R(4)];if(vis($('t-'+t.id))&&!$('r-'+t.id).hidden)press('t-'+t.id,$('t-'+t.id))}
 else if(c==='phase'){const n=[1,2,3,3,3][R(5)];press('ph'+n,$('ph'+n))}
 else if(c==='mode'){const k=['dm-a','dm-f'][R(2)];press(k,$(k))}else if(c==='way')press('way',$('way'));
 else if(c==='turn'){sel();press('turn',$('turn'))}else if(c==='act'){const k=['a2','b','c','d','n'][R(5)];press('el-'+k,$('el-'+k))}
 else if(c==='tour'){press('tour',$('tour'));TOUR=$('tour').getAttribute('aria-pressed')==='true'}
 else if(c==='free')sel(),press('free',$('m-'+['free','wait'][R(2)]));else if(c==='deliver')sel(),press('del',$('m-del'));else if(c==='ltb')press('ltb',$('ltb'))};
const sel=()=>{const A=on().filter(t=>!$('r-'+t.id).hidden);if(!A.length)return;const t=A[R(A.length)],b=$('p-'+t.id);if(b.getAttribute('aria-pressed')!=='true'){b.click();H.push('sel '+t.id);K.setRun(false)}};
window.onerror=m=>{r.err=m};if(OPT.start===3){$('ph3').click();K.setRun(false);for(let i=0;i<4000;i++)step();T.forEach(t=>{if(!t.on){$('t-'+t.id).click();K.setRun(false)}})}
const t0=Q();while((Q()-t0)/1000<(OPT.sim||7200)&&Date.now()-window.T00<window.LIMIT){act();const w=(OPT.gap||[5,240]);const n=(w[0]+R(w[1]))*1000/(DT*SP);for(let i=0;i<n;i++)step();if(r.dead)break}
// afterwards: no more presses. All open orders must be delivered
if(OPT.end!==0&&!r.dead){if(TOUR){$('tour').click();K.setRun(false);TOUR=false}const a=Q();if(!T.slice(0,2).some(t=>t.on)){$('t-b1').click();K.setRun(false)}while((K.state().wait||T.some(t=>t.job))&&Q()-a<7.2e6&&Date.now()-window.T00<window.LIMIT+8000)step();r.endS=Math.round((Q()-a)/1000);if(K.state().wait||T.some(t=>t.job)){r.stuckBeer=S()+' wait '+K.state().wait;L('UNDELIVERED')}}
r.sim=Math.round((Q()-t0)/1000);if(K.PS)r.ps=K.PS;return r
