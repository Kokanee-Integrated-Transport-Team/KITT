// the page's own time loop with pretend frames: speeds 1 to 40, slow and dropped frames, presses
const T=K.trains,$=i=>document.getElementById(i),on=()=>T.filter(t=>t.on);let sd=SEED*7919+1;const R=n=>{sd=(sd*1103515245+12345)%2147483648;return(sd>>8)%n};for(let i=0;i<5;i++)R(9);
const r={seed:SEED,touch:0,own:0,frames:0,beers:0,sim:0,log:[],speeds:{},undelivered:0,err:null,dead:'',maxms:0};window.onerror=m=>{r.err=m};
let n=performance.now()+100;const set=v=>{$('speed').value=v;$('speed').dispatchEvent(new Event('input'));r.sp=v};
const S=()=>on().map(t=>t.id+t.path.map(e=>e[0]).join('/')+' h'+Math.round(t.h)).join(' | ')+' P'+K.phase();
const near=()=>{const p=on().map(t=>{const h=K.headAt(t),a=[];for(let d=1;d<t.L;d+=4)a.push(K.spot(t,h-d));return a});for(let a=0;a<p.length;a++)for(let b=0;b<a;b++)for(const u of p[a])for(const v of p[b])if(Math.hypot(u[0]-v[0],u[1]-v[1])<6)return 1;return 0};
const frame=()=>{const d=R(30)?16+R(3):R(4)?40+R(60):300;n+=d;const a=performance.now();_raf(n);r.maxms=Math.max(r.maxms,performance.now()-a);r.frames++;if(r.frames%4===0){if(near()){r.touch++;if(r.log.length<4)r.log.push('TOUCH '+S())}const o=K.own();for(const t of on())if(!t.crOn)for(const c of K.ahead(t,1))if(c.body&&!c.r.every(x=>o[x]===t.id)){r.own++;if(r.log.length<4)r.log.push('OWN '+t.id+' '+c.r+' '+S())}}};
const t0=K.T0();set(OPT.sp||10);if(OPT.start===3){$('ph3').click();for(let i=0;i<3000;i++)frame();T.forEach(t=>{if(!t.on)$('t-'+t.id).click()});for(let i=0;i<500;i++)frame()}
const vis=b=>b&&!b.hidden&&!b.disabled&&!b.closest('[hidden]');let last=K.T0();
['c','n'].forEach(k=>{const b=$('el-'+k);if(b&&b.getAttribute('aria-pressed')!=='true'&&!b.checked)b.click()});
while(Date.now()-window.T00<window.LIMIT-6000&&!r.dead){const c=R(12);if(c<4)set(OPT.sp||[1,2,5,10,20,40][R(6)]);else if(c<9){const o=['b','c','n','d'].filter(k=>vis($('or-'+k)));if(o.length&&K.state().wait<3){$('or-'+o[R(o.length)]).click();r.beers++}}else if(c===9){const m=$(['dm-a','dm-f'][R(2)]);if(vis(m))m.click()}else if(c===10&&OPT.ph){$('ph'+(1+R(3))).click()}else if(vis($('turn'))&&!R(3))$('turn').click();
 const f=300+R(900);for(let i=0;i<f;i++)frame()}
set(40);const a=K.T0();while((K.state().wait||T.some(t=>t.job))&&K.T0()-a<5.4e6&&Date.now()-window.T00<window.LIMIT+6000)frame();r.undelivered=K.state().wait+T.filter(t=>t.job).length;r.tail=Math.round((K.T0()-a)/1000);if(r.undelivered)r.log.push('UND '+S());r.sim=Math.round((K.T0()-t0)/1000);return r
