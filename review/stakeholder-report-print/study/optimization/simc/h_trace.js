// h.js: one run of one set-up. run(setup, job, env) -> result (plain object).
// setup = {phase:1|2|3, beers:1|2|3, load:'A'|'AA'|'Creston'|'both'|'AA+Creston', act:'bcdn' letters in use, gone:[..], add:[..], show:''|'track'|'next' (map-next: leg TB, around the room while a beer needs it, planner in Phase 2),
//          mode:''|'set'|'random'|'random0', rest:1|0 (long trains rest in turn | never), can:'D'|'no'|'all', loadS:30, unloadS:30, pars:{planner settings}, fix: 1 = cure for the fault in the page's planner (circling beer trains), asPage:1 (cans loaded ahead only at A, as on the page)}
// demand.g = 1: orders, pauses and warm-up come from a counter of their own, so all set-ups with one seed get the same orders
// job   = {mix:'>' or '<' (Phases 1, 2; Phase 1 also '><' and '<>': BEER-01 against FREIGHT-01) | b1 b2 fr pa (b3), e.g. '><<>', seed, demand:{kind:'one',n,gap:[a,b]} | {kind:'burst',n,rep,gap} | {kind:'rate',perH,hours} | {kind:'full',open,hours} | {kind:'sb',n,m} n singles then m at once | {kind:'idle',hours}, to: fixed place or '' = drawn evenly from act}
// signals, touching, track held twice: the same checks as in the layout study's m3.js
import {boot} from './dom.js';
const M=36.1,NEVER={slot:0,pre:2,beamo:40,vw:4};
export function run(S,J,env){
 const phase=S.phase,beers=Math.min(S.beers||(phase===1?1:2),phase===1?1:phase===2?2:3),mode=S.mode||'',pars={...(S.rest===0?NEVER:{}),...(S.can==='no'?{pre:0}:{}),...(mode?{flip:0,pick:0}:{}),...(S.pars||{})};
 {let a=J.seed*48271%2147483646+1;Math.random=()=>{a=a*16807%2147483647;return a/2147483647}}   // the page draws at its start too
 const o=boot(S.show?env[S.show]:env.core,env.geom,{KITT_VAR:{gone:S.gone||[],add:S.add||[]},KITT_BEER3:beers>2,SH:env.SH,OPT:{mode,load:S.loadS||30,unload:S.unloadS||30,beers,aa:/AA/.test(S.load),can:S.can==='all'?'all':'',preCR:!S.asPage&&S.can!=='no'&&/Creston|both/.test(S.load||'A'),queue:200,fix:S.fix||0}}),K=o.K,$=i=>o.document.getElementById(i);
 if(env.sabotage)env.sabotage(K);
 const DT=34,Q=.34,r={id:J.id,red:0,touch:0,own:0,dead:'',log:[]};let seed=1;const R=n=>{seed=(seed*1103515245+12345)%2147483648;return(seed>>8)%n},U=()=>((J.demand.g?G:R)(1<<20)+.5)/(1<<20);
 K.setRun(false);$('speed').value=10;$('speed').dispatchEvent(new Event('input'));Object.assign(K.PAR,pars);
 const on=()=>K.trains.filter(t=>t.on),T0=()=>K.T0()/1000,LG=t=>t.id==='fr'||t.id==='pa',last=t=>t.path[t.path.length-1];
 const pic=()=>on().map(t=>t.id+(last(t)[1]?'>':'<')+t.path.map(e=>e[0]).join('/')+'~'+t.q.map(e=>e[0]).join('/')+(t.job?' j'+t.job.st+t.job.lp+'-'+t.job.to:'')).join(' | ');
 const near=()=>{const p=on().map(t=>{const H=K.headAt(t),a=[];for(let d=1;d<t.L;d+=4)a.push(K.spot(t,H-d));return a});for(let a=0;a<p.length;a++)for(let b=0;b<a;b++)for(const u of p[a])for(const v of p[b]){const x=u[0]-v[0],y=u[1]-v[1];if(x*x+y*y<25)return 1}return 0};
 const block=t=>{const own=K.own();if(t.ctH&&!K.mix())return K.ctBlk(t)[0]||'start';if(K.mix()&&!t.q.length)return'plan';for(const c of K.ahead(t,1e9))if(!c.body){for(const x of c.r)if(own[x]&&own[x]!==t.id)return own[x];if(K.mix())for(const q of on())if(q!==t)for(const k of K.ahead(q,1e9))if(k.n<c.n&&k.r.some(x=>c.r.includes(x)&&own[x]!==t.id))return q.id}return'start'};
 const root=t=>{let x=t;for(let k=0;k<5;k++){const b=block(x),y=K.trains.find(q=>q.id===b);if(!y)return x===t?b:x.id+':'+b;if(LG(y))return y.id;if(y._m>0||y.wait>0)return y.id;x=y}return x.id};
 // ---- start
 K.setSeed(J.seed);seed=J.seed*7919+1;for(let i=0;i<5;i++)R(9);K.calm();const D=J.mix;
 if(phase===3){K.setPhase(3);for(let k=0;k<30000&&!(K.mix()&&!K.want());k++)for(const t of on())K.go(t,DT);K.trains.forEach(t=>{if(!t.on&&!(t.id[0]==='b'&&+t.id[1]>beers))for(let i=0;i<5000&&!t.on;i++){K.power(t,true);for(const x of on())K.go(x,DT)}})}else if(phase===2)K.setPhase(2,1);else K.setPhase(1,1);
 K.setRun(false);const extra=()=>K.trains.forEach(t=>{if(t.id[0]==='b'&&+t.id[1]>beers&&t.on)K.power(t,false)});extra();K.calm();const L=S.load||'A',act=S.act||(phase===3?'bd':'b');
 Object.assign(K.act,{a:L!=='Creston',a2:/Creston|both/.test(L),b:act.includes('b'),c:act.includes('c'),d:act.includes('d'),n:act.includes('n')});K.graph();K.setAuto(mode!=='set');K.noTurn(true);
 if(phase<3){K.setWay(D[0]==='<'?-1:1);extra();K.trains.forEach(t=>{if(!t.on&&t.id!=='pa'&&t.id!=='b3'&&(phase>1||t.id!=='b2')&&!(t.id==='b2'&&beers<2))K.power(t,true)});K.setRun(false);if(phase===1&&D.length>1&&D[0]!==D[1]){K.setOpp(1);K.setRun(false)}}
 const P2=phase===2&&K.P2&&K.P2();if(P2)for(let i=0;i<30000&&!(K.mix()&&!K.want());i++)for(const x of on())K.go(x,DT);
 if(phase===3||P2){const own=K.own(),T=on(),ord=['b1','b2','fr','pa','b3'],F=T.map(t=>D[P2?0:ord.indexOf(t.id)]!=='<');T.forEach((t,i)=>{t.dir=F[i];t.turn=0;t.q=[];t.sp=0;t.stall=0;t.pkd=0;t.rev=false;t.crOn=0;t.go=0;t.off=null;t.est=undefined});const set=[...K.safeSet(T,F)];r.safe=set.length;if(!set.length){r.dead='no safe places';return r}let ok=false;
  for(let k=0;k<600&&!ok;k++){const P=set[R(set.length)].split(',');for(const x in own)delete own[x];ok=true;T.forEach((t,i)=>{if(!ok)return;t.st=P[i];t.path=[[P[i],F[i],0]];t.h=K.room(t);const cs=K.ahead(t,1e9).filter(c=>c.body);if(!cs.every(c=>K.free(c,t)))ok=false;else cs.forEach(c=>c.r.forEach(x=>own[x]=t.id))})}if(!ok){r.dead='no free placing';return r}K.mark()}
 K.resetAt();r.trains=on().length;
 // ---- one step of 0.34 s, with the checks
 const SG={};for(const s of K.sigs)SG[s.s+s.f]=SG[s.s+s.f]||s;let quiet=0,ns=0,T=0,meas=0;const tr={},tk=t=>tr[t.id]||(tr[t.id]={d:0,st:0,mx:0,run:0,w:0,full:0,o:0,k:0,c:0,vo:0,vk:0});
 const step=()=>{let any=false;for(const t of [...on()].sort(K.first1)){const e=last(t),g=SG[e[0]+e[1]],h0=t.h,chk=g&&h0<=g.o&&g.o-h0<4,v=chk?K.clear(g)[0]:1,rv=t.rev,m=K.go(t,DT);t._m=m;const e2=last(t),x=tk(t);if(K.GONE[e2[0]]){r.red++;r.log.push('GONE '+pic())}if(m>0||t.wait>0)any=true;
   if(m>0){if(meas)x.d+=m;x.run=0}else if(!(t.wait>0)){if(meas)x.st+=Q;x.run+=Q;if(meas&&x.run>x.mx&&!t.pkd)x.mx=x.run}
   if(LG(t)&&e2!==e&&t.rev===rv){const z=e2[0];if(z==='UT'){x.vo=1;if(meas)x.o++}else if(/^S[12]$/.test(z)||z==='S3'){x.vk=1;if(meas)x.k++}else if(/^W[CB]$/.test(z)){if(meas)x.c++}else if(z==='WX'){if(meas){x.w++;if((phase<3||x.vo)&&(phase<2||x.vk))x.full++}x.vo=x.vk=0}}
   if(chk&&t.rev===rv&&(e2!==e||t.h>g.o)&&!v){r.red++;if(r.log.length<4)r.log.push('RED '+t.id+' '+g.s+(g.f?'>':'<')+' | '+pic())}}
  if(ns%10===5){const own=K.own();for(const t of on())if(K.ahead(t,0).some(c=>c.body&&c.r.some(x=>own[x]&&own[x]!==t.id))){r.own++;if(r.log.length<6)r.log.push('OWN '+t.id+' '+pic())}}if(++ns%10===0&&near()){r.touch++;if(r.log.length<6)r.log.push('TOUCH '+pic())}quiet=any?0:quiet+Q;T+=Q};
 // kind 'sb': places, pauses and warm-up come from a counter of their own, so every set-up gets the same orders; each place comes once before any comes twice
 let gz=(J.seed*104729+7)%2147483648;const G=n=>{gz=(gz*1103515245+12345)%2147483648;return(gz>>8)%n};for(let i=0;i<5;i++)G(9);let bag=[];const pick=()=>{if(!bag.length){bag=[...(S.act||(phase===3?'bd':'b'))];for(let i=bag.length-1;i>0;i--){const j=G(i+1);[bag[i],bag[j]]=[bag[j],bag[i]]}}return bag.pop()};
 const SB=J.demand.kind==='sb'||!!J.demand.g,W=J.warm||(phase===3?[700,900]:P2?[1500,3600]:[300,420]),warm=W[0]+(SB?G:R)(W[1]);for(let x=0;x<warm;x+=Q)step();
 // ---- orders
 meas=1;for(const t of on())tk(t).run=0;const A=T,O={},open=new Set,prev={};let nDone=0,lastDone=T,by={};
 const order=to=>{$('or-'+to).click();K.setRun(false);const n=K.no();O[n]={n,to,t0:T,s:0,ls:0,l:0,st:0,ta:null,tl:null,x1:0,x2:0};open.add(n)},dest=()=>J.to||act[(J.demand.g?G:R)(act.length)];
 let ltr=-1e9;const track=()=>{if(globalThis.TRACE&&T-A>=TRACE[0]&&T-A<=TRACE[1]&&T-ltr>=TRACE[2]){ltr=T;console.log(Math.round(T-A),on().map(t=>t.id+(last(t)[1]?'>':'<')+(t.rev?'R':'')+t.path.map(e=>e[0]).join('/')+':'+Math.round(t.h)+(t._m>0?'':t.wait>0?'(L)':'(s)')+(t.can?'c':t.ld?'l':'')+'~'+t.q.map(e=>e[0]+(e[1]?'>':'<')).slice(0,9).join('/')+(t.job?' J'+t.job.st+t.job.lp+t.job.to:'')).join(' | '),'wait',K.waiting().length)}for(const t of on()){const p=prev[t.id],n=t.job?t.job.n:0;if(p&&p!==n&&!K.waiting().includes(p)&&!on().some(q=>q!==t&&q.job&&q.job.n===p)){const b=O[p];b.total=+(T-b.t0).toFixed(1);b.by=t.id;open.delete(p);nDone++;lastDone=T}prev[t.id]=n;if(!n)continue;const b=O[n];if(b.ta===null)b.ta=+(T-b.t0).toFixed(1);if(t.job.st>=2&&b.tl===null)b.tl=+(T-b.t0).toFixed(1);
   if(t.wait>0||t._m>0){b.x1=b.x2=0}else{b.st+=Q;b.x1+=Q;b.l=Math.max(b.l,b.x1);const w=root(t);by[w]=(by[w]||0)+Q;if(/^(fr|pa|plan)$/.test(w)||w.startsWith('plan')){b.s+=Q;b.x2+=Q;b.ls=Math.max(b.ls,b.x2)}}}};
 const X=J.demand,CAP=3600,stuck=()=>{if(open.size&&quiet>600||quiet>1700){r.dead='all still: '+pic();return true}for(const n of open)if(T-O[n].t0>(X.limit||(X.kind==='one'?CAP:2*CAP))){r.late=1;return true}return false};
 const wait=s=>{const a=T;while(T-a<s){step();track();if(stuck())return false}return true},clear=()=>{while(open.size){step();track();if(stuck())return false}return true};const gap=()=>{const g=X.gap||[480,600];return g[0]+(J.demand.g?G:R)(g[1])};let wEnd=0,cnt=0;
 if(X.kind==='one'){for(let i=0;i<X.n;i++){order(dest());if(!clear())break;if(!wait(i<X.n-1?gap():60))break}}
 else if(X.kind==='burst'){for(let i=0;i<(X.rep||1);i++){for(let k=0;k<X.n;k++)order(dest());if(!clear())break;if(!wait(i<(X.rep||1)-1?gap():60))break}}
 else if(X.kind==='rate'){const end=T+X.hours*3600;let nx=T+-Math.log(U())*3600/X.perH;while(T<end){while(nx<=T){order(dest());nx+=-Math.log(U())*3600/X.perH}step();track();if(stuck())break}cnt=nDone;wEnd=T-A;const keep=JSON.stringify(tr);if(!r.dead&&!r.late)clear();Object.assign(tr,JSON.parse(keep))}
 else if(X.kind==='full'){const s=T+600,end=s+X.hours*3600;let c0=null;while(T<end){while(open.size<X.open)order(dest());step();track();if(c0===null&&T>=s)c0=nDone;if(stuck())break}cnt=nDone-(c0||0);wEnd=T-A;r.perH=+(cnt/Math.max(1,T-s)*3600).toFixed(2)}
 else if(X.kind==='sb'){let ok=true;for(let i=0;i<X.n&&ok;i++){order(pick());ok=clear()&&wait(480+G(600))}if(ok&&X.m){bag=[];for(let k=0;k<X.m;k++)order(pick());if(clear())wait(60)}}   // n single orders, then m at once (both measured in one run)
 else if(X.kind==='idle'){wait(X.hours*3600)}
 r.T=Math.round(wEnd||T-A);if(X.kind==='rate')r.perH=+(cnt/r.T*3600).toFixed(2);
 // ---- result: b = [place, order to delivered s, stood behind a long train or without a plan s, longest such stop, longest stop of any kind, standing in all, wait for a train s, loaded after s, train]
 r.b=Object.values(O).filter(b=>b.total!==undefined).map(b=>[b.to,b.total,+b.s.toFixed(1),+b.ls.toFixed(1),+b.l.toFixed(1),+b.st.toFixed(1),b.ta,b.tl,b.by]);r.undel=X.kind==='full'?(r.dead||r.late?open.size:0):open.size;if(r.undel)r.open=[...open].map(n=>[O[n].to,Math.round(T-O[n].t0)]);r.by={};for(const k in by)if(by[k]>=1)r.by[k]=Math.round(by[k]);
 r.t={};for(const k in tr){const x=tr[k];r.t[k]=k[0]==='b'?{m:+(x.d/M).toFixed(1),st:Math.round(x.st)}:{m:+(x.d/M).toFixed(1),st:Math.round(x.st),mx:Math.round(x.mx),full:x.full,w:x.w,o:x.o,k:x.k,c:x.c}}
 r.ps=[K.PS.n,K.PS.none,K.PS.rej,(K.PS.back||0)+(K.PS.stuck||0)];if(!r.log.length)delete r.log;return r}
