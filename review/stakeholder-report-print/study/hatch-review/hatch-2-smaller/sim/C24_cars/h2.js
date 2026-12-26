// h2.js: one run with beer trains of 1 to 6 cars. Same start, same step and same checks as h.js; the orders are followed by the events of the core (EV), because one train may carry several.
import {boot} from './dom.js';
const M=36.1;
export function run(S,J,env){
 const phase=S.phase,cars=S.cars||1,beers=Math.min(S.beers||(phase===1?1:2),phase===1?1:phase===2?2:3),pars={...(S.pars||{})};
 {let a=J.seed*48271%2147483646+1;Math.random=()=>{a=a*16807%2147483647;return a/2147483647}}
 const o=boot(env.core,env.geom,{KITT_VAR:{gone:S.siteC?[...(S.gone||[]),'NL']:S.gone||[],add:S.add||[]},KITT_BEER3:beers>2,SH:env.SH,OPT:{mode:'',beers,queue:400,cars,lifts:S.lifts||'map',siteA:S.siteA||'',siteC:S.siteC||0,preCR:/Creston|both/.test(S.load||'A'),...(S.opt||{})}}),K=o.K,$=i=>o.document.getElementById(i);
 const DT=34,Q=.34,r={id:J.id,red:0,touch:0,own:0,dead:'',log:[]};let seed=1;const R=n=>{seed=(seed*1103515245+12345)%2147483648;return(seed>>8)%n},U=()=>(R(1<<20)+.5)/(1<<20);
 K.setRun(false);$('speed').value=10;$('speed').dispatchEvent(new Event('input'));Object.assign(K.PAR,pars);
 const on=()=>K.trains.filter(t=>t.on),LG=t=>t.id==='fr'||t.id==='pa',last=t=>t.path[t.path.length-1],BE=t=>t.id[0]==='b';
 const pic=()=>on().map(t=>t.id+(t.rev?'r':'')+(last(t)[1]?'>':'<')+t.path.map(e=>e[0]).join('/')+'@'+Math.round(t.h)+'~'+t.q.map(e=>e[0]).join('/')+(t.wait>0?' w'+Math.round(t.wait/1000):'')+(t.job?' j'+t.job.st+t.job.lp+'-'+t.job.to+(t.job.items?' i'+t.job.items.length+' c'+(t.cars||[]).map(x=>x?x.to||'*':'.').join(''):''):'')).join(' | ');
 const near=()=>{const p=on().map(t=>{const H=K.headAt(t),a=[];for(let d=1;d<t.L;d+=4)a.push(K.spot(t,H-d));return a});for(let a=0;a<p.length;a++)for(let b=0;b<a;b++)for(const u of p[a])for(const v of p[b]){const x=u[0]-v[0],y=u[1]-v[1];if(x*x+y*y<25)return 1}return 0};
 const block=t=>{const own=K.own();if(K.mix()&&!t.q.length)return'plan';for(const c of K.ahead(t,1e9))if(!c.body){for(const x of c.r)if(own[x]&&own[x]!==t.id)return own[x];if(K.mix())for(const q of on())if(q!==t)for(const k of K.ahead(q,1e9))if(k.n<c.n&&k.r.some(x=>c.r.includes(x)&&own[x]!==t.id))return q.id}return'start'};
 const root=t=>{let x=t;for(let k=0;k<5;k++){const b=block(x),y=K.trains.find(q=>q.id===b);if(!y)return x===t?b:x.id+':'+b;if(LG(y))return y.id;if(y._m>0||y.wait>0)return y.id;x=y}return x.id};
 // ---- start: as h.js
 K.setSeed(J.seed);seed=J.seed*7919+1;for(let i=0;i<5;i++)R(9);K.calm();const D=J.mix;
 if(phase===3){K.setPhase(3);for(let k=0;k<30000&&!(K.mix()&&!K.want());k++)for(const t of on())K.go(t,DT);K.trains.forEach(t=>{if(!t.on&&!(BE(t)&&+t.id[1]>beers))for(let i=0;i<5000&&!t.on;i++){K.power(t,true);for(const x of on())K.go(x,DT)}})}else if(phase===2)K.setPhase(2,1);else K.setPhase(1,1);
 K.setRun(false);const extra=()=>K.trains.forEach(t=>{if(BE(t)&&+t.id[1]>beers&&t.on)K.power(t,false)});extra();K.calm();const L=S.load||'A',act=S.act||(phase===3?'bd':'b');
 Object.assign(K.act,{a:L!=='Creston',a2:/Creston|both/.test(L),b:act.includes('b'),c:act.includes('c'),d:act.includes('d'),n:act.includes('n')});K.graph();K.setAuto(true);K.noTurn(true);
 if(phase<3){K.setWay(D[0]==='<'?-1:1);extra();K.trains.forEach(t=>{if(!t.on&&t.id!=='pa'&&t.id!=='b3'&&(phase>1||t.id!=='b2')&&!(t.id==='b2'&&beers<2))K.power(t,true)});K.setRun(false)}
 if(phase===3){const own=K.own(),T=on(),ord=['b1','b2','fr','pa','b3'],F=T.map(t=>D[ord.indexOf(t.id)]!=='<');T.forEach((t,i)=>{t.dir=F[i];t.turn=0;t.q=[];t.sp=0;t.stall=0;t.pkd=0;t.rev=false;t.crOn=0;t.go=0;t.off=null;t.est=undefined});const set=[...K.safeSet(T,F)];r.safe=set.length;if(!set.length){r.dead='no safe places';return r}let ok=false;
  for(let k=0;k<600&&!ok;k++){const P=set[R(set.length)].split(',');for(const x in own)delete own[x];ok=true;T.forEach((t,i)=>{if(!ok)return;t.st=P[i];t.path=[[P[i],F[i],0]];t.h=K.room(t);const cs=K.ahead(t,1e9).filter(c=>c.body);if(!cs.every(c=>K.free(c,t)))ok=false;else cs.forEach(c=>c.r.forEach(x=>own[x]=t.id))})}if(!ok){r.dead='no free placing';return r}K.mark()}
 K.resetAt();r.trains=on().length;
 // ---- step with the checks of h.js; and what every train does with its time
 const SG={};for(const s of K.sigs)SG[s.s+s.f]=SG[s.s+s.f]||s;let quiet=0,ns=0,T=0,meas=0;const tr={},tk=t=>tr[t.id]||(tr[t.id]={d:0,st:0,ld:0,un:0,lw:0,dr:0,idle:0,full:0,w:0,vo:0,vk:0}),by={};
 const step=()=>{let any=false;for(const t of [...on()].sort(K.first1)){const e=last(t),g=SG[e[0]+e[1]],h0=t.h,chk=g&&h0<=g.o&&g.o-h0<4,v=chk?K.clear(g)[0]:1,rv=t.rev,m=K.go(t,DT);t._m=m;const e2=last(t),x=tk(t);if(K.GONE[e2[0]]){r.red++;r.log.push('GONE '+pic())}if(m>0||t.wait>0)any=true;
   if(meas){if(m>0)x.d+=m;if(t.job){if(t.wait>0||m>0&&(t.job.st===1||t.job.st===3)){if(t.lw>0&&t.wait>0){t.lw-=Q;x.lw+=Q}else if(t.job.st===1)x.ld+=Q;else x.un+=Q}else if(m>0)x.dr+=Q;else{x.st+=Q;const w=root(t);by[w]=(by[w]||0)+Q}}else x.idle+=Q}
   if(LG(t)&&e2!==e&&t.rev===rv){const z=e2[0];if(z==='UT')x.vo=1;else if(/^S[12]$/.test(z))x.vk=1;else if(z==='WX'){if(meas){x.w++;if((phase<3||x.vo)&&(phase<2||x.vk))x.full++}x.vo=x.vk=0}}
   if(chk&&t.rev===rv&&(e2!==e||t.h>g.o)&&!v){r.red++;if(r.log.length<4)r.log.push('RED '+t.id+' '+g.s+(g.f?'>':'<')+' | '+pic())}}
  if(ns%10===5){const own=K.own();for(const t of on())if(K.ahead(t,0).some(c=>c.body&&c.r.some(x=>own[x]&&own[x]!==t.id))){r.own++;if(r.log.length<6)r.log.push('OWN '+t.id+' '+pic())}}if(++ns%10===0&&near()){r.touch++;if(r.log.length<6)r.log.push('TOUCH '+pic())}quiet=any?0:quiet+Q;T+=Q;if(env.dbg&&meas)env.dbg(K.T0()/1000,pic,K)};
 const W=J.warm||(phase===3?[700,900]:[300,420]),warm=W[0]+R(W[1]);for(let x=0;x<warm;x+=Q)step();
 // ---- orders and their events
 meas=1;const T1=K.T0()/1000,A=T,O={},open=new Set;let nE=K.EV.length,nDone=0;const trips=[];const cur={};
 const snap=t=>{const x=tk(t);return[x.st,x.ld,x.un,x.lw,x.dr]};
 const order=to=>{$('or-'+to).click();K.setRun(false);if(!open.size)quiet=0;read()},dest=()=>J.to||act[R(act.length)];
 const read=()=>{for(;nE<K.EV.length;nE++){const [k,n,t,b,x]=K.EV[nE],q=O[n],tt=K.trains.find(z=>z.id===b);if(k==='order'){O[n]={n,to:x,t0:t};open.add(n)}else if(!q&&k!=='go')continue;else if(k==='take'){q.ta=t;q.by=b;q.s0=snap(tt)}else if(k==='back'){q.ta=undefined}else if(k==='load')q.tl=t;else if(k==='loaded')q.te=t;else if(k==='unload')q.tu=t;else if(k==='done'){q.td=t;q.s1=snap(tt);open.delete(n);nDone++}else if(k==='go')trips.push(x)}};
 const X=J.demand,CAP=X.cap||3*3600,stuck=()=>{if(open.size&&quiet>900||quiet>2400){r.dead='all still: '+pic();return true}for(const n of open)if(K.T0()/1000-O[n].t0>CAP){r.late=1;r.dead=r.dead||'late: '+pic();return true}return false};
 const wait=s=>{const a=T;while(T-a<s){step();read();if(stuck())return false}return true},clear=()=>{while(open.size){step();read();if(stuck())return false}return true};let wEnd=0,cnt=0;const gap=()=>{const g=X.gap||[480,600];return g[0]+R(g[1])};
 if(X.kind==='burst'){for(let i=0;i<(X.rep||1);i++){const m=X.mixed?Array.from({length:X.n},(_,k)=>act[k%act.length]):null;if(m)for(let k=m.length-1;k>0;k--){const z=R(k+1);[m[k],m[z]]=[m[z],m[k]]}for(let k=0;k<X.n;k++)order(m?m[k]:dest());if(!clear())break;if(i<(X.rep||1)-1&&!wait(gap()))break}}
 else if(X.kind==='rate'){const end=T+X.hours*3600;let nx=T+-Math.log(U())*3600/X.perH;while(T<end){while(nx<=T){order(dest());nx+=-Math.log(U())*3600/X.perH}step();read();if(stuck())break}cnt=nDone;wEnd=T-A;if(!r.dead)clear()}
 r.T=Math.round(wEnd||T-A);if(X.kind==='rate')r.perH=+(cnt/r.T*3600).toFixed(2);
 // b = [place, order to delivered, wait until a train takes it, taken until its own can is being loaded, loading to leaving the lift .. , standing, loading, unloading, waiting for a lift, driving (all while on that train), train, delivered at]
 r.b=Object.values(O).filter(b=>b.td!==undefined).map(b=>[b.to,+(b.td-b.t0).toFixed(1),+(b.ta-b.t0).toFixed(1),+((b.tl||b.ta)-b.t0).toFixed(1),...b.s1.map((v,i)=>+(v-b.s0[i]).toFixed(1)),b.by,+(b.td-T1).toFixed(1),+(b.tu-T1).toFixed(1)]);r.undel=open.size;r.trips=trips;r.by={};for(const k in by)if(by[k]>=1)r.by[k]=Math.round(by[k]);
 r.t={};for(const k in tr){const x=tr[k];r.t[k]={m:+(x.d/M).toFixed(1),st:Math.round(x.st),ld:Math.round(x.ld),un:Math.round(x.un),lw:Math.round(x.lw),dr:Math.round(x.dr),idle:Math.round(x.idle),full:x.full,w:x.w}}
 r.ps=[K.PS.n,K.PS.none,K.PS.rej,K.PS.flips||0,(K.PS.back||0)+(K.PS.stuck||0)];if(!r.log.length)delete r.log;return r}
