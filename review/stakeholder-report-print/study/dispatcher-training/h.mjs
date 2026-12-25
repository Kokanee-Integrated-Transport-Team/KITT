// h.mjs: runs one case with one dispatcher setting and measures it. Checks as in the layout study (red signals, touching trains, shared track); the simulator is core.js (made by patch.mjs)
import fs from 'fs';import core from './core.js';import {boot} from './simcopy/sim/dom.js';import {make,LAYOUT,rng} from './cases.mjs';
const geom=JSON.parse(fs.readFileSync(new URL('./simcopy/sim/geom.json',import.meta.url),'utf8')),DT=34,Q=.34,INST={};
function sim(layout,phase,alone){const key=[layout,phase,alone?1:0].join();if(INST[key])return INST[key];const o=boot(core,geom,{KITT_VAR:LAYOUT[layout]}),K=o.K,$=i=>o.document.getElementById(i);K.setRun(false);$('speed').value=10;$('speed').dispatchEvent({type:'input'});
 const on=()=>K.trains.filter(t=>t.on),PAR0={...K.PAR};K.setSeed(1);K.calm();
 if(phase===3){K.setPhase(3);for(let k=0;k<30000&&!(K.mix()&&!K.want());k++)for(const t of on())K.go(t,DT);K.trains.forEach(t=>{if(!t.on)for(let i=0;i<5000&&!t.on;i++){K.power(t,true);for(const x of on())K.go(x,DT)}});if(alone)for(const t of K.trains)if(t.L>30&&t.on)K.power(t,false)}else{K.setPhase(2,1);if(alone)for(const t of K.trains)if(t.L>30&&t.on)K.power(t,false)}K.setRun(false);
 const SG={};for(const s of K.sigs)SG[s.s+s.f]=SG[s.s+s.f]||s;return INST[key]={o,K,$,on,SG,PAR0}}
// opt: {par:{settings}, alone:1 = beer trains only, GIVE, LEAF = hooks, log:1}
export function run(id,opt={}){const C=typeof id==='string'?make(id):id,I=sim(C.layout,C.phase,opt.alone),{K,$,on,SG,o}=I,a0=performance.now(),r={id:C.id,red:0,touch:0,own:0,dead:''},log=[];
 for(const k in K.PAR)K.PAR[k]=I.PAR0[k];Object.assign(K.PAR,opt.par||{});o.window.GIVE=opt.GIVE||null;o.window.LEAF=opt.LEAF||null;K.setSeed(C.place%1e9+1);const R=rng(C.place),last=t=>t.path[t.path.length-1],LG=t=>t&&t.L>30,T0=()=>K.T0()/1000;K.calm();
 Object.assign(K.act,{a:true,a2:false,b:C.act.includes('b'),c:C.act.includes('c'),d:C.act.includes('d'),n:C.act.includes('n')});K.graph();K.setAuto(opt.auto!==false);K.noTurn(true);
 const S=()=>on().map(t=>t.id+(last(t)[1]?'>':'<')+t.path.map(e=>e[0]).join('/')+'~'+t.q.map(e=>e[0]).join('/')+(t.job?' j'+t.job.st+t.job.lp+'-'+t.job.to:'')).join(' | ');
 if(C.phase<3){K.setWay(C.mix==='<'?-1:1);K.trains.forEach(t=>{if(!t.on&&t.id!=='pa'&&t.id!=='b3'&&!(opt.alone&&LG(t)))K.power(t,true)})}
 else{const own=K.own(),T=on(),D=T.map(t=>C.mix[['b1','b2','fr','pa'].indexOf(t.id)]!=='<');T.forEach((t,i)=>{t.dir=D[i];t.turn=0;t.q=[];t.sp=0;t.stall=0;t.pkd=0;t.rev=false;t.crOn=0;t.go=0;t.off=null;t.est=undefined});const set=[...K.safeSet(T,D)];let ok=false;
  for(let k=0;k<600&&!ok&&set.length;k++){const P=set[Math.floor(R()*set.length)].split(',');for(const x in own)delete own[x];ok=true;T.forEach((t,i)=>{if(!ok)return;t.st=P[i];t.path=[[P[i],D[i],0]];t.h=K.room(t);const cs=K.ahead(t,1e9).filter(c=>c.body);if(!cs.every(c=>K.free(c,t)))ok=false;else cs.forEach(c=>c.r.forEach(x=>own[x]=t.id))})}if(!ok){r.dead='no placing';return r}K.mark()}
 K.setRun(false);K.resetAt();Object.assign(K.PS,{n:0,ms:0,max:0,none:0,rej:0,back:0,stuck:0,wide:0,flips:0});
 let quiet=0,ns=0;const seen={},lap={},full={},ut={},dist={},st={},mx={};
 const near=()=>{const p=on().map(t=>{const H=K.headAt(t),a=[];for(let d=1;d<t.L;d+=4)a.push(K.spot(t,H-d));return a});for(let a=0;a<p.length;a++)for(let b=0;b<a;b++)for(const u of p[a])for(const v of p[b])if(Math.hypot(u[0]-v[0],u[1]-v[1])<5)return 1;return 0};
 const block=t=>{const own=K.own();if(K.mix()&&!t.q.length)return'plan';for(const c of K.ahead(t,1e9))if(!c.body){for(const x of c.r)if(own[x]&&own[x]!==t.id)return own[x];if(K.mix())for(const q of on())if(q!==t)for(const k of K.ahead(q,1e9))if(k.n<c.n&&k.r.some(x=>c.r.includes(x)&&own[x]!==t.id))return q.id}return'start'};
 const root=t=>{let x=t;for(let k=0;k<5;k++){const b=block(x),y=K.trains.find(q=>q.id===b);if(!y)return x===t?b:x.id+':'+b;if(LG(y))return y.id;if(y._m>0||y.wait>0)return y.id;x=y}return x.id};
 const step=()=>{let any=false;for(const t of [...on()].sort(K.first1)){const e=last(t),g=SG[e[0]+e[1]],h0=t.h,chk=g&&h0<=g.o&&g.o-h0<4,v=chk?K.clear(g)[0]:1,rv=t.rev,m=K.go(t,DT);t._m=m;if(K.GONE[last(t)[0]]){r.red++;log.push('GONE '+S())}if(m>0||t.wait>0)any=true;dist[t.id]=(dist[t.id]||0)+m;const e2=last(t);
    if(LG(t)&&e2!==e&&t.rev===rv){const z=e2[0],q=seen[t.id]||(seen[t.id]={});if(z==='WE'){q.W=1;if(C.phase===2){lap[t.id]=(lap[t.id]||0)+1;q.U=1}}if(z==='UT'){lap[t.id]=(lap[t.id]||0)+1;q.U=1}if(q.W&&q.U){full[t.id]=(full[t.id]||0)+1;q.W=q.U=0}}
    if(m>0||t.wait>0||t.pkd)st[t.id]=0;else{st[t.id]=(st[t.id]||0)+Q;if(st[t.id]>(mx[t.id]||0))mx[t.id]=st[t.id]}
    if(chk&&t.rev===rv&&(e2!==e||t.h>g.o)&&!v){r.red++;if(log.length<4)log.push('RED '+t.id+' '+g.s+(g.f?'>':'<')+' | '+S())}}
   if(ns%10===5){const own=K.own();for(const t of on())if(K.ahead(t,0).some(c=>c.body&&c.r.some(x=>own[x]&&own[x]!==t.id))){r.own++;if(log.length<6)log.push('OWN '+t.id+' '+S())}}if(++ns%10===0&&near()){r.touch++;if(log.length<6)log.push('TOUCH '+S())}quiet=any?0:quiet+Q};
 for(let x=0;x<C.warm;x+=Q)step();for(const k in dist)dist[k]=0;for(const k in lap)lap[k]=0;for(const k in full)full[k]=0;for(const k in mx)mx[k]=0;quiet=0;
 const t0=T0(),B=[],Od=C.orders.map((x,i)=>({...x,i})),cap=C.win+9000;let left=Od.length;if(opt.trace)opt.trace(K,'start');
 for(;;){const now=T0()-t0;while(Od.length&&Od[0].t<=now&&K.waitList().length<5){const x=Od.shift(),ids=new Set(B.map(b=>b.n));$('or-'+x.to).click();K.setRun(false);const j=[...K.waitList(),...on().map(t=>t.job).filter(Boolean)].find(j=>!ids.has(j.n));if(!j){r.dead='order lost '+S();break}B.push({n:j.n,i:x.i,to:x.to,t:x.t,any:0,held:0,la:0,lh:0,na:0,nh:0,by:{}})}if(r.dead)break;
  step();const nw=T0()-t0;
  if(left){const J=new Map;for(const t of on())if(t.job)J.set(t.job.n,t);for(const b of B){if(b.T!==undefined)continue;const t=J.get(b.n);if(!t){if(b.train&&!K.waitList().some(j=>j.n===b.n)){b.T=Math.round(nw-b.t);left--}else{b.na+=Q;b.any+=Q;b.la=Math.max(b.la,b.na);b.by.queue=(b.by.queue||0)+Q}continue}
    if(!b.train){b.train=t.id;b.got=Math.round(nw-b.t)}if(t.job.st>=2&&b.load===undefined)b.load=Math.round(nw-b.t);
    if(t.wait>0||t._m>0){b.na=b.nh=0}else{b.any+=Q;b.na+=Q;b.la=Math.max(b.la,b.na);const w=root(t);b.by[w]=(b.by[w]||0)+Q;if(/^(fr|pa|plan)/.test(w)){b.held+=Q;b.nh+=Q;b.lh=Math.max(b.lh,b.nh)}else b.nh=0}}}
  if(!left&&nw>=C.win)break;if(nw>cap){r.late=left;break}if(left&&quiet>400){r.dead='all still '+S();break}}
 const W=T0()-t0,h=3600/W;r.W=Math.round(W);r.b=B.sort((a,b)=>a.i-b.i).map(b=>[b.to,b.t,b.T===undefined?-1:b.T,Math.round(b.lh),Math.round(b.held),Math.round(b.la),Math.round(b.any),b.got||0,Object.entries(b.by).filter(e=>e[1]>=3).map(e=>e[0]+Math.round(e[1])).join(' ')]);r.miss=left;
 r.lap={};r.full={};r.km={};for(const t of on()){r.km[t.id]=+(dist[t.id]/36.1*87/1000*h).toFixed(2);if(LG(t)){r.lap[t.id]=lap[t.id]||0;r.full[t.id]=full[t.id]||0}}r.stand=Math.round(Math.max(0,...on().filter(LG).map(t=>mx[t.id]||0)));
 r.pn=K.PS.n;r.pms=Math.round(K.PS.ms);r.pmax=Math.round(K.PS.max);r.rej=K.PS.rej;r.none=K.PS.none;r.fb=(K.PS.back||0)+(K.PS.stuck||0);if(log.length)r.log=log.slice(0,6);r.ms=Math.round(performance.now()-a0);return r}
// b = [place, ordered at, order to delivery (s), longest hold, all holds, longest stand for any reason, all standing, train given after, who]
