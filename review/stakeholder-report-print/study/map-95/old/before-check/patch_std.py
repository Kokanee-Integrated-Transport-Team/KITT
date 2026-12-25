"""patch.py: builds index.html from base.html, core.js and page.js. Every replacement must hit exactly once."""
import io
D='C:/Users/Matthew/Ron/out-2026-12-24/map-95/'; rd=lambda f: io.open(D+f,encoding='utf-8',newline='').read()
h=rd('base.html'); N='\r\n' if '\r\n' in h else '\n'
def sub(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:90]); h=h.replace(a,b)
sub('<script>'+N+'{'+N,'<script>'+N+rd('core.js').replace('\r\n','\n').replace('\n',N)+'</script>'+N+'<script>'+N+'{'+N)
# ahead: which entry a stretch belongs to; longer look-ahead
sub("out.push({a,b,r:c.r,t:c.t,e:c.e,","out.push({a,b,r:c.r,t:c.t,e:c.e,i,"); sub("out.length>90)return out","out.length>500)return out")
# the planner in front of the old control
sub("function berth(t){",rd('page.js').replace('\r\n','\n').replace('\n',N)+"function berth(t){")
sub("if(mix)control()}","if(mix)traffic()}")
# claims: not before the planned departure, not beyond a lift stop before the dwell is nearly over
sub("const may=c=>c.r.every(r=>own[r]===t.id||!own[r]&&!(first[r]<c.n));","const Q=t.path.concat(t.q),z=t.path.length-1;let Z=1e9;if(t.wait>0){if(t.wait>9000)Z=z}else for(let k=z;k<Q.length;k++){const p=halt(t,Q[k]);if(p>=0&&(k>z||t.h<=p+.05)){Z=k;break}}const RB=PAR.rb?H+PAR.rb*((t.sp||0)+UPS(t)*400)**2/(2*DNS(t))+PAR.rbo:H+1.25*(TOP*MPH)**2/(2*DNS(t))+30;for(let k=z+1;k<Q.length;k++)if(Q[k][3]>T0){Z=Math.min(Z,k-1);break}const may=c=>c.r.every(r=>own[r]===t.id||!own[r]&&!(first[r]<c.n));")
sub("const g=cs.slice(i,j+1);if(!g.every(may))break;","const g=cs.slice(i,j+1);if(g[0].a>RB&&!g.every(c=>own1(c,t))||g.some(c=>c.i>Z&&!own1(c,t))||!g.every(may))break;")
sub("function step(t,dt){","const own1=(c,t)=>c.r.every(r=>own[r]===t.id);function step(t,dt){")
# an idle beer train stops at loading only when its plan ends there
sub("const w=idle(t);return w&&s===w?q(s,LX(w)):-1","const w=idle(t);return w&&s===w&&!(mix&&t.q.length&&t.q[t.q.length-1]!==E)?q(s,LX(w)):-1")
sub("jam=t=>trains.some(","jam=t=>!mix&&trains.some(")
sub("UPS=t=>(t.job?2:t.L>150?.25:.5)*MPH/1000,DNS=t=>(t.job?2:t.L>150?.7:1)*MPH/1000","accOf=t=>t.job?2:t.L>60&&mix&&PAR.la&&(PAR.laa||orders())?PAR.la:t.L>150?.25:.5,decOf=t=>t.job?2:t.L>60&&mix&&PAR.lb&&(PAR.laa||orders())?PAR.lb:t.L>150?.7:1,UPS=t=>accOf(t)*MPH/1000,DNS=t=>decOf(t)*MPH/1000")
# Phases 1 and 2: hold rule, both directions
sub("else for(let i=0;i<cs.length;i++){const c=cs[i];if(c.body){","else{const yl=yields(t);for(let i=0;i<cs.length;i++){const c=cs[i];if(c.body){")
sub("if(!g.every(c=>free(c,t))||g.some(c=>c.r.includes('TW'))&&t.path[t.path.length-1][0]==='N1'&&ring(t)>1)break;g.forEach(c=>c.r.forEach(r=>{own[r]=t.id;keep.add(r)}));lim=g[g.length-1].b;i=j}","if(!g.every(c=>free(c,t))||yl&&!g.every(c=>own1(c,t))||full(t,g)||!g.every(c=>own1(c,t))&&firstRight(t,g,cs))break;g.forEach(c=>c.r.forEach(r=>{own[r]=t.id;keep.add(r)}));lim=g[g.length-1].b;i=j}}")
sub("own.TW===q.id&&q.path.some(e=>e[0]==='N1'))","own.TW===q.id&&q.path.some(e=>e[0]==='N1')||own.TE===q.id&&q.path.some(e=>e[0]==='E1'))")
sub("if(e!=='WA')t.byp=","if(e!=='WA'&&e!=='WX')t.byp="); sub("if(e!=='WLOW')t.byc=","if(e!=='WLOW'&&e!=='WJ')t.byc=")
sub("t.st='';t.dir=true;t.turn=0;t.stall=0;","t.st='';t.dir=mix||way>0;t.turn=0;t.stall=0;t.dev=0;")
sub("t.path=[[w,true]];t.h=LX(w)+t.L/2;","t.path=[[w,t.dir!==false]];t.h=(t.dir!==false?LX(w):len[w]-LX(w))+t.L/2;")
sub("const ok=t.dir!==false&&!t.turn&&t.path.every(e=>e[1]&&","const ok=(t.dir!==false)===way>0&&!t.turn&&t.path.every(e=>e[1]===way>0&&")
sub("if(back&&trains.every(t=>t.dir!==false&&!t.turn))return;","if(back&&!n2&&trains.every(t=>t.dir!==false&&!t.turn))return;"); sub("function setPhase(n){","function setPhase(n,n2){")
sub("if(t.crOn&&t.dir!==false)","if(t.crOn&&t.dir!==false&&way>0)")
# the passenger train starts the other way round when the dispatcher picks the routes
sub("function berth(t){const T=[...crew(),t];t.dir=true;","function berth(t){return t.id==='pa'&&auto&&!t.rt&&berth1(t,false)||berth1(t,true)}function berth1(t,F){const T=[...crew(),t];t.dir=F;")
sub("t.path=[[s,true]];t.q=[];t.h=room(t);","t.path=[[s,F]];t.q=[];t.h=room(t);")
# a new train may not stand in a way that is already planned
sub("t.st=s;return true}}t.path=[];t.st='';return false}","t.st=s;if(joined(t))return true;drop(t);t.st='';t.q=[]}}t.path=[];t.st='';return false}")
sub("if(mix)t.st=w;t.pkd=1;return true}","if(mix)t.st=w;if(!joined(t)){drop(t);t.st='';t.path=[];return false}t.pkd=1;return true}")
# a train that comes out of the Windermere Turn joins the plan of the others the same way
sub("if(!safeSet(T,T.map(x=>x.dir)).has(T.map(x=>x.st).join())){t.st='';t.crOn=1;return 0}}","if(T0-(t.jT||-1e9)<5000||!safeSet(T,T.map(x=>x.dir)).has(T.map(x=>x.st).join())||(t.jT=T0,!joined(t))){t.st='';t.crOn=1;return 0}}")
# Phase 2: three trains on the wellness loop can lock each other in; the beer train that stands there longest leaves by the kitchen
sub("stay=phase===1||(J?","stay=phase===1||!(t.esc&&!plain)&&(J?")
sub("if(!mix){const e=t.path[t.path.length-1][0];","if(!mix){const e=t.path[t.path.length-1][0],o=e==='WE'&&t.dir!==false?'TE':e==='WW'&&t.dir===false?'TN':'';if(!o)t.esc=0;else if(phase===2&&t.stall>25000&&own[o]!==t.id&&(ring(t)>1||t.L>100)&&!(t.job&&t.job.st===3))t.esc=1;")
# a route that is not offered for a long train in Phases 2 and 3 does not come along from Phase 1
sub("trains.forEach(t=>{if(n===1&&t.loop!=='w'||","trains.forEach(t=>{if(n>1&&!beer(t)&&t.loop==='w'){t.loop='kitchen';t.rt=0}if(n===1&&t.loop!=='w'||")
sub("&&!trains.some(o=>o!==t&&o.on&&o.job)){t.crOn=1;","&&!trains.some(o=>o!==t&&o.on&&o.job)&&crStart(t)){t.crOn=1;")
sub("if(cur.job||!cur.on)return;setTour(false);","if(cur.job||!cur.on)return;setTour(false);trains.forEach(t=>{if(t!==cur)t.cr=false});")
# phase change: a rolling train keeps the track it needs to stop in, so that it never passes a signal that has just turned red
sub("body=need.map(c=>c.filter(x=>x.body).flatMap(x=>x.r))","body=need.map((c,k)=>c.filter(x=>x.body||near1(x,R[k])).flatMap(x=>x.r))")
sub("drop(t);ahead(t,1e9).filter(c=>c.body).forEach(","const kp=ahead(t,1e9).filter(c=>c.body||near1(c,t));drop(t);kp.forEach(")
sub("drop(t);ahead(t,5).filter(c=>c.body).forEach(","const kp=ahead(t,110).filter(c=>c.body||near1(c,t));drop(t);kp.forEach(")
# a turnout the train stands on, or can no longer stop before, keeps its position whatever is pressed
sub("function nxt([s,f],t,plain){","function nxt(E,t,plain){const [s,f]=E;if(!plain&&!mix&&t.lk&&t.lk[0]===E)return[t.lk[1],f];")
sub("function step(t,dt){const q=dt*spd*(tour?3:1);","function step(t,dt){const q=dt*spd*(tour?3:1);if(!mix&&!t.crOn)latch(t);")
sub("!seen[s+q.length]){","!seen[s+q.length]&&!(q.length&&t.lk&&t.lk[0]===t.path[t.path.length-1]&&q[0][0]!==t.lk[1])){")
sub("if(!ok){off(t);move.push(t)}else if(was){t.q=[];","if(!ok||was&&!latch(t,n)){off(t);move.push(t)}else if(was){t.q=[];")
sub("if(!cur.on)cur=trains.find(t=>t.on)||trains[0];show()}","if(!cur.on)cur=trains.find(t=>t.on)||trains[0];give();show()}")
# a third beer train, for Phase 3 only; off by default, on with ?beer3=1 in the address
sub("const setL=t=>t.L=","const B3=!!window.KITT_BEER3||/[?&]beer3=1/.test(location.search);if(B3)trains.push(mkT('b3','BEER-03','#3F6FA8',[[.241,'sd'],[.2,'flat']],'w',[]));"+N+"const setL=t=>t.L=")
sub("const beer=t=>t.id==='b1'||t.id==='b2',","const beer=t=>t.id[0]==='b',")
sub("B=trains.slice(0,2).filter(t=>t.on&&!t.job)","B=trains.filter(t=>beer(t)&&t.on&&!t.job)")
sub("b2:()=>sd(0)+cp(69.5)+flat(71)+can,","b2:()=>sd(0)+cp(69.5)+flat(71)+can,b3:()=>sd(0)+cp(69.5)+flat(71)+can,")
sub("$('r-b2').hidden=phase===1;","$('r-b2').hidden=phase===1;if(B3)$('r-b3').hidden=phase!==3;")
sub("if(on&&phase===1&&t.id==='b2')return;","if(on&&(phase===1&&t.id==='b2'||phase!==3&&t.id==='b3'))return;")
sub("if(n===1&&b2.on)power(b2,false);","if(n===1&&b2.on)power(b2,false);const b3=B3&&trains[4];if(b3&&n!==3&&b3.on)power(b3,false);")
sub("o=trains.slice(0,2).find(t=>t!==cur&&t.on)","o=trains.find(t=>beer(t)&&t!==cur&&t.on)")
sub("const B=trains.slice(0,phase===1?1:2),k=cur;","const B=trains.filter(t=>beer(t)&&(t.id==='b1'||t.id==='b2'&&phase>1||phase===3)),k=cur;")
# orders that were waiting without a beer train go to the one that is put on the track
sub("if(on){t.on=put(t);if(t.on)cur=t}","if(on){t.on=put(t);if(t.on){cur=t;give()}}")
# switch, direction and the plan line
sub('<div><h3>Trains</h3>','<div><h3>Trains</h3><div class="route" style="margin-bottom:10px"><div class="seg" id="dmode" role="group" aria-label="Who picks the routes"><button type="button" id="dm-a" aria-pressed="true">Dispatcher picks routes</button><button type="button" id="dm-f" aria-pressed="false">Fixed routes</button></div><button type="button" id="way">Run all trains counter-clockwise</button></div><p id="disp" class="say" aria-live="polite" style="margin:0 0 10px"></p>')
sub('<small id="f-${t.id}"></small>','<small class="dp" id="d-${t.id}"></small><small id="f-${t.id}"></small>')
sub("function clocks(){keepFar();","let dsT='';function plans(){for(const t of trains){const s=sayOf(t),e=$('d-'+t.id);if(e.textContent!==s)e.textContent=s}const c=chg[chg.length-1],m=fixMsg||(auto?c&&T0-c.at<600000?c.m:'The dispatcher picks the routes, passing places and turns. Beer trains go first.':'Every train keeps its route and direction. The dispatcher only plans when and where trains pass.');if(m!==dsT)$('disp').textContent=dsT=m}function clocks(){keepFar();plans();")
sub("$('turn').addEventListener('click',","const setAuto=v=>{auto=v;dirty=1;fixT=-1e9;fixMsg='';turnT=T0;if(!v)trains.forEach(t=>{if(t.turn===1&&!t.asked){t.turn=0}});$('dm-a').setAttribute('aria-pressed',v);$('dm-f').setAttribute('aria-pressed',!v);chg=[];show()};$('dm-a').addEventListener('click',()=>setAuto(true));$('dm-f').addEventListener('click',()=>setAuto(false));const setWay=v=>{way=v;$('way').textContent=v>0?'Run all trains counter-clockwise':'Run all trains clockwise';if(phase<3){setPhase(phase,1);say(`All trains now run ${v>0?'clockwise':'counter-clockwise'}. On the real layout they are turned by hand for this in Phases 1 and 2.`)}};$('way').addEventListener('click',()=>setWay(-way));"+"$('turn').addEventListener('click',")
sub("const u=VL[s][Math.min(VL[s].length-1,Math.round(f?y:n-y))]*cap;","const u=vl(s,f?y:n-y)*cap;")
sub("t.cr=false;t.turn=1;t.tr=T0;","t.cr=false;t.turn=1;t.asked=1;t.tr=T0;")
sub("function show(){","function show(){$('way').hidden=phase===3;")
sub("halt=(t,[s,f])=>{const j=t.job,","halt=(t,E)=>{const [s,f]=E,j=t.job,")
sub("const L=t.cr?['WT']:LPS();return L.find(","const L=t.cr?['WT']:LPS();if(mix&&homeT)return t===homeT?L.find(w=>t.path.some(e=>e[0]===w))||L[0]:'';return L.find(")
sub(":'Going to its waiting place':",":mix?'Running laps until the next order':'Going to its waiting place':")
# from Phase 2 to 3 also when the trains run counter-clockwise
sub("out.push({to:s,q:q.map(x=>[x[0],true])})","out.push({to:s,q:q.map(x=>[x[0],x[1]])})")
sub("if(!safeSet(T,T.map(()=>true)).has([...pick.map(p=>p.to),pp].join()))continue;","if(!safeSet(T,T.map(t=>t===pa||t.path[t.path.length-1][1])).has([...pick.map(p=>p.to),pp].join()))continue;")
sub("t.q=best.pick[k].q.map(e=>[e[0],true,GN]);t.st=best.pick[k].to;t.dir=true;","t.q=best.pick[k].q.map(e=>[e[0],e[1],GN]);t.st=best.pick[k].to;t.dir=t.path[t.path.length-1][1];")
sub("(i||t.h<=len[s]-ends[s][3]-9.9)","(i||t.h<=len[s]-ends[s][e[1]?3:1]-9.9)")
# speed: planned speed share, and 30 mph through the wellness room
sub("let x=0,H=headAt(t),cap=(t.job?TOP:20)*MPH,v=cap;for(const [s,f] of L){const n=len[s];","let x=0,H=headAt(t),c0=capOf(t)*(mix?t.vc||1:1)*MPH,hs=t.path[t.path.length-1][0],LF=mix&&t.L>60&&PAR.fv,vl=(s,y)=>{const u=VL[s][Math.min(VL[s].length-1,Math.round(y))];return LF&&PAR.lcv&&isF2.has(s)?Math.max(u,PAR.lcv):u},cp=s=>LF?isF2.has(s)?Math.max(c0,PAR.fv*MPH):c0:mix&&PAR.fast&&!(PAR.flip&&t.rev)&&isF.has(s)?Math.max(c0,TOP*MPH):c0,v=cp(hs);for(const [s,f] of L){const n=len[s],cap=x+n<=H?cp(hs):cp(s);")
# distance is known from the section detectors and the speed that was commanded; t.err is the error of the real train
sub("t.sp=m<D?w:0;t.h+=m;","t.sp=m<D?w:0;if(t.err)m=Math.min(D,m*t.err);if(t.hand>T0)m=0;t.est=Math.min(len[s]-1,(t.est===undefined?t.h:t.est)+(t.err?m/t.err:m));t.h+=m;")
sub("while(t.h>len[s]){t.h-=len[s];e=mix?t.q.shift():nxt(e,t);s=e[0];t.path.push(e);","while(t.h>len[s]){t.h-=len[s];e=mix?t.q.shift():nxt(e,t);s=e[0];t.path.push(e);t.est=t.h;if(s==='WYE'&&t.turn===1)t.turn=2;")
sub("if(t.turn===2&&![...t.path,...t.q]","if(t.turn===2&&!t.path.some(e=>e[0]==='WYE')&&![...t.path,...t.q]")
sub("if(m>0){far[t.id]=","if(m>0){t.run=(t.run||0)+m;far[t.id]=")
sub("t.pkd=0;t.byp=t.byc=false;","t.pkd=0;t.run=Math.max(0,...trains.filter(q=>q!==t&&q.on).map(q=>q.run||0));t.byp=t.byc=false;")
# events that ask for a new plan
sub("if(j){t.job.st=k+1}mark()}","if(j){t.job.st=k+1}dirty=1;mark()}"); sub("function leave(t){t.at=-1;","function leave(t){t.at=-1;dirty=1;")
sub("function mark(){","function mark(){dirty=1;")
sub("function put(t){t.pkd=0;","function put(t){t.pkd=0;t.est=undefined;t.vc=1;t.say=null;")
sub("window.kittTest={","window.kittTest={relay:()=>tok+' '+Math.round((goT-T0)/1000)+' '+trains.filter(t=>t.L>60).map(t=>t.id+(t.thru?'t':'')+berthOf(t)).join(),nxt,ahead,free,room:t=>room(t),want:()=>want,clear,mark,first1,goalOf,halt,idle,PS,PAR,dispatch,fixed,adopt,setAuto,setWay,phase:()=>phase,chg:()=>chg,noTurn:v=>{noTurn=v},sayOf,fix:()=>fixMsg,resetAt:()=>{turnT=T0},")
# cans loaded in advance, and the planner's choice of the train
sub("LX=w=>w==='CR'?len.CR/2:SA,","LX=w=>w==='CR'?len.CR/2:w==='SM'?DX:SA,")
sub("if(mix&&homeT)return t===homeT?","if(mix&&PAR.pre&&t===portT)return'SM';if(mix&&homeT)return t===homeT?")
sub("j.st=0;t.job=j;return j}","j.st=0;t.job=j;if(t.can){j.st=2;t.can=0}else if(t.ld){j.st=1;t.ld=0}return j}")
sub("if(c){if(!c.job)assign(c,{...wait.shift()});return}","if(c){if(!c.job)assign(c,{...wait.shift()});return}if(PAR.pick&&mix){while(wait.length){const b=pickT(wait[0]);if(!b)return;assign(b,{...wait.shift()})}return}")
sub("if(!t.pkd){t.pkd=1;mark()}","if(!t.pkd){t.pkd=1;mark()}if((PAR.pre===1||PAR.pre===2&&!portT)&&mix&&av('d')&&s==='WT'&&!t.can&&!t.ld&&!t.cr){t.ld=1;t.at=0;t.wait=DWELL;dirty=1}")
sub("if(t.job&&t.job.st===1)t.job.st=2;","if(t.ld&&!t.job){t.ld=0;t.can=1}if(t.job&&t.job.st===1)t.job.st=2;")
sub("q.can.style.display=t.job&&t.job.st>1?","q.can.style.display=t.can||t.job&&t.job.st>1?")
sub("t.pkd=0;t.byp=t.byc=false;","t.pkd=0;t.can=t.ld=0;t.byp=t.byc=false;") if h.count("t.pkd=0;t.byp=t.byc=false;")==1 else sub("t.byp=t.byc=false;t.crOn=0;","t.can=t.ld=0;t.byp=t.byc=false;t.crOn=0;")
HTML=h
