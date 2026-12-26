"""beer_cars.py: beer trains with 1 to 6 beer cars, one can each. Applied by build.py after switches.py. Settings in window.OPT:
 cars   beer cars per beer train (1). With 1 the trains, stops and routes are as before (regress.py proves it when lifts:'map')
 lifts  'map' every can 30 s, nothing else counted | 'real' as designed (loading lift must fetch each can, wall lift 96 s between cans) | 'dump' unloading place takes one can after another without waiting | 'both' dump, and a rack of 6 cans beside the track at loading, a can takes fastS
 fastS  seconds for a further can with lifts 'both' (20)
 join   1 orders may join a train until its last can is loaded (1); 0 only until it reaches the lift
 mixTo  which waiting orders go on one trip: 0 (standard) one place per trip; 1 strictly in the order they came; 2 the same place first, then others
 siteA  '' siding at A as drawn | 'S' 0.19 m longer | 'W' through the hatch and round the corner of the lounge
 siteC  1 Creston siding over the place of the Nelson siding (long enough for 6 beer cars)
The safety layer (step: reservations, signals, adopt: proof) is not touched. New are only: where a train stops, for how long, and which orders it carries."""
def add(c):
    def sub(a,b,n=1):
        nonlocal c
        k=c.count(a); assert k==n,('beer_cars: found %d, wanted %d'%(k,n),a[:170]); c=c.replace(a,b)
    # a beer train with 6 cars is 60.3 units long: "long train" now means more than 70 (FREIGHT-01 in Phase 1 has 76.9)
    for a in ('t.L>60','q.L>60','x.L>60','t.len>60'): c=c.replace(a,a[:-2]+'70')
    c=c.replace('t.L>30','t.L>70').replace('t.L<30','t.L<70').replace('t.L<60','t.L<70').replace('T.len>30','T.len>70')
    i=c.index('const KittDispatch'); j=c.index('return{core}})();'); c=c[:i]+c[i:j].replace('L>30','L>70')+c[j:]
    # geometry
    sub("const NS='http://www.w3.org/2000/svg'","""const NC=OPT.cars||1;if(OPT.siteA==='S')Object.assign(P,{WW:'M760.5 262 V167.6 Q760.5 147.5 780.6 147.5 H783',WA:'M783 147.5 H797',WT:'M797 147.5 H868',WQ:'M797 147.5 C807 147.5 806 161.5 816 161.5 H849 C859 161.5 858 147.5 868 147.5'});
if(OPT.siteA==='W')Object.assign(P,{WW:'M760.5 262 V189.6',WA:'M760.5 189.6 V175.6',WT:'M760.5 175.6 V167.6 Q760.5 147.5 780.6 147.5 H868',WQ:'M760.5 175.6 C760.5 169 768.5 171 768.5 164.4 Q768.5 155.5 777.4 155.5 H849 C859 155.5 858 147.5 868 147.5'});
if(OPT.siteC)Object.assign(P,{CM:'M891.4 330 V438',CR:'M891.4 330 C891.4 340 871 343 871 353 V415 C871 425 891.4 428 891.4 438',E2:'M891.4 438 V439',NW:'M891.4 439 V440'});
const NS='http://www.w3.org/2000/svg'""")
    for b in ('b1','b2','b3'): pass
    k=c.count("[[.241,'sd'],[.2,'flat']]"); assert k==3; c=c.replace("[[.241,'sd'],[.2,'flat']]","[[.241,'sd'],...rep(NC,[.2,'flat'])]")
    sub("const rep=(n,v)=>Array.from({length:n},()=>v);\n",""); sub("const mkT=(id,","const rep=(n,v)=>Array.from({length:n},()=>v);\nconst mkT=(id,")
    # ---- the new part
    sub("const assign=(t,j)=>","""// ---- several beer cars. t.cars[i] = the order whose can is on car i (0 = next to the locomotive), 1 = a can without an order. j.items = orders this train has taken and not loaded yet
const EV=[],ev=(k,n,t,x)=>EV.push([k,n,T0/1000,t?t.id:'',x||0]),CW=.2*M*K,LO=.241*M*K,LM=OPT.lifts||'map',FS=OPT.fastS||20,MV1=9.5,CARS=t=>t.cars||(t.cars=Array(NC).fill(null));
// distance from the head of the train back to the place of car i at the lift. As on the map today a train of one car stands with its middle at the lift (0.14 m beside the true place); the same shift is kept for every length; cars in the order in which they pass a point
const offC=(t,i)=>NC===1?t.L/2:(LO+CW)/2+(t.rev?NC-1-i:i)*CW,ordC=t=>t.rev?Array.from({length:NC},(_,k)=>NC-1-k):Array.from({length:NC},(_,k)=>k);
const Xof=(s,f)=>{const x=s==='SM'?DX:s==='WE'?SB:LX(s);return f?x:len[s]-x},endOf=(s,f)=>len[s]-ends[s][f?3:1]-10;
// where the train is against place s: head position counted from the start of s, or null if s is not under the train or before it on this section
const hsOf=(t,s)=>{let x=0;for(const e of t.path){if(e[0]===s)return[headAt(t)-x,e[1]];x+=len[e[0]]}return null};
// the car that stands at the lift while the train waits there: the first one that leaves the tail inside the siding
const sbyCar=(t,s,f)=>{const o=ordC(t),b=ends[s][f?1:3]+1;let q=0,qv=1e9;for(let k=0;k<NC;k++){const h=Xof(s,f)+offC(t,o[k]),v=Math.max(0,b-(h-t.L))+Math.max(0,h-endOf(s,f)-.02);if(v<=0)return k;if(v<qv){qv=v;q=k}}return q};
// empty cars that can still come to the loading place s without going back. k = number of orders still to load (a short load uses cars from the middle, so that the train stays inside the siding)
function empties(t,s,k){const h=hsOf(t,s),o=ordC(t),C=CARS(t);if(h){const X=Xof(s,h[1]);return o.filter(i=>!C[i]&&i!==t.lc&&X+offC(t,i)>=h[0]-.06)}const E=o.filter(i=>!C[i]),m=Math.max(0,Math.min(sbyCar(t,s,t.dir!==false),E.length-(k||1)));return E.slice(m)}
function cansFor(t,to){const s=U[to],h=hsOf(t,s),C=CARS(t),E=ordC(t).filter(i=>C[i]&&C[i]!==1&&C[i].to===to&&i!==t.uc);if(!h)return E;const X=Xof(s,h[1]);return E.filter(i=>X+offC(t,i)>=h[0]-.06)}
// the next stop: section, position of the head counted from the start of the section
function nextStop(t){const j=t.job;let s,i;if(!j){s=idle(t);if(!s)return null;const q=CARS(t).findIndex(x=>x);i=s==='SM'&&q>=0?q:ordC(t)[sbyCar(t,s,(hsOf(t,s)||[0,t.dir!==false])[1])]}else if(j.st===0){s=j.lp;i=empties(t,s,j.items.length)[0]}else if(j.st===2){s=U[j.to];i=cansFor(t,j.to)[0]}else return null;return i===undefined?{s,i:-1}:{s,i,off:offC(t,i)}}
// distance to it along the way the train has (Phase 3) or will take (Phases 1, 2); k = section up to which track is needed to get there
function stopAt(t){const n=nextStop(t);if(!n||n.i<0)return null;const H=headAt(t),E=t.path.concat(mix?t.q:[]);let x=0;for(let k=0;k<E.length||!mix&&k<t.path.length+3;k++){if(k>=E.length)E.push(nxt(E[k-1],t));const e=E[k];if(e[0]===n.s&&(t.job||!mix||!t.q.length||k===E.length-1)){const a=x+Xof(n.s,e[1])+n.off;if(a>=H-.06){let q=k,y=x;while(q<E.length&&a>y+endOf(E[q][0],E[q][1])+.02){y+=len[E[q][0]];q++;if(q>=E.length&&!mix)E.push(nxt(E[q-1],t))}return{d:a-H,k:q,n}}}x+=len[e[0]]}return null}
// ---- the machines. LS, US: when each lift is ready again
const LS={},US={},RACK=OPT.rack||0;
// 'both': a rack of 6 cans beside the track at the loading place, filled by the lift (57 s per can) as long as orders are open; a can from the rack takes FS s
function rackW(t,s,put){const n=T0/1000,O=[...wait,...trains.flatMap(x=>x.job?(x.job.items||(x.job.st<2?[x.job]:[])):[])],q=LS[s]||{c:0,t:-1e9},t0=O.length?Math.min(...O.map(x=>x.t0))/1000:n,idle=n-q.t>110;const c=Math.min(6,Math.max(1,O.length),(idle?1:q.c)+Math.max(0,n-Math.max(q.t,t0))/57),wt=c>=1?0:(1-c)*57;if(put){LS[s]={c:Math.max(0,c-1),t:n+wt};t.lw=wt}return wt+(idle?30:FS)}
// designed rule: the loaded train waits at A, not at B, until the wall lift at B is ready (25 s from A to B)
function holdA(t){if(LM!=='real'||t.hld||!t.job||t.job.lp!=='WT')return false;const to=NC>1?(CARS(t).concat(t.job.items).find(x=>x&&x!==1)||{}).to:t.job.to;if(to!=='b'||NC>1&&t.job.items.length>1&&empties(t,t.job.lp,1).length)return false;const w=(US.b||-1e9)-10-25-T0/1000;if(w<=0)return false;t.hld=1;t.wait=w*1000;t.lw=w;LS.WT&&(LS.WT.e+=w,LS.WT.b=Math.max(LS.WT.b,LS.WT.e+12));return true}
function loadW(t,s,more,put){if(LM==='both')return rackW(t,s,put);if(LM==='map'||LM==='dump0')return 30;const q=LS[s]||{e:-1e9,b:-1e9},n=T0/1000;let w,wt=0;if(n-q.e>110)w=more?37:30;else{wt=Math.max(0,q.b-n);w=wt+(more?50:36.5)}if(put){LS[s]={e:n+w,b:n+w+(more?12:47),f:n+w+4};t.lw=wt}return w}
function unlW(t,to,more,put){if(LM!=='real')return 30;const n=T0/1000,r=US[to]===undefined?-1e9:US[to],wt=Math.max(0,r-n-10);if(put){US[to]=n+wt+20+96.4;t.lw=wt}return wt+30}
// what is still to do, for the planner
const PERL=()=>MV1+(LM==='real'||LM==='dump'?50:LM==='both'?FS:30),PERU=()=>LM==='real'?106.4:30+MV1,loadT=k=>k?30+(k-1)*PERL():0,unlT=k=>k?30+(k-1)*PERU():0;
const ageW=j=>1+Math.min(5,(T0-j.t0)/3e5);
// places still to visit, nearest first in the direction the train runs now
const placesOf=t=>{const C=CARS(t).filter(x=>x&&x!==1).concat(t.job&&t.job.items||[]),P=[...new Set(C.map(x=>x.to))];if(P.length<2)return P;const f=t.path[t.path.length-1];return P.map(p=>[hsOf(t,U[p])&&cansFor(t,p).length?-1:wayTo(t,p),p]).sort((a,b)=>a[0]-b[0]).map(a=>a[1])};
function wayTo(t,to){const c={job:{st:2,lp:LPS()[0],to},opt:new Set,loop:'kitchen'};let e=t.path[t.path.length-1],d=0;for(let i=0;i<30;i++){e=nxt(e,c);if(e[0]===U[to])return d;d+=len[e[0]]}return 1e5}
// the way of a train as goals: each place once, with the whole time it stands there. A place that the head has left already (last cars) counts on the next goal
function legs(t){const j=t.job,G=[];if(!j)return G;let add=0;const e=t.path[t.path.length-1],C=CARS(t),put=(s,off,dw,w,h)=>{const at={true:Math.min(Xof(s,true)+off,endOf(s,true)),false:Math.min(Xof(s,false)+off,endOf(s,false))};if(h&&e[0]===s){const f=e[1];at[f]=Math.max(at[f],Math.min(t.h,endOf(s,f)))}G.push({s,at,dw:dw+add,w});add=0};
 const visit=(s,E,time,w,here)=>{const h=hsOf(t,s);if(here&&h&&e[0]!==s){add+=time;return}if(!E.length){put(s,offC(t,ordC(t)[0]),time,w);return}const f=h?h[1]:true,cap=endOf(s,f),k=E.filter(i=>Xof(s,f)+offC(t,i)<=cap+.05).length,late=h&&e[0]===s&&here?E.length-k:0;if(late&&!k&&t.h>=cap-.3){add+=time;return}put(s,offC(t,E[0]),time*(1-late/E.length),w,here);add+=time*late/E.length};
 if(j.st<2){const k=j.items.length-(j.st===1?1:0);if(k>0){const E=empties(t,j.lp,k).slice(0,k);if(!E.length&&hsOf(t,j.lp)){if(!C.some(x=>x&&x!==1)&&j.st===0)put(j.lp,offC(t,ordC(t)[0]),loadT(k),0)}else visit(j.lp,E,j.st===0&&!C.some(x=>x&&x!==1)?loadT(k):k*PERL(),0,true)}}
 for(const p of placesOf(t)){const s=U[p],on=C.filter(x=>x&&x!==1&&x.to===p),soon=j.items.filter(x=>x.to===p),k=on.length+soon.length-(j.st===3&&j.to===p?1:0);if(!k)continue;const E=on.length?cansFor(t,p):ordC(t).slice(0,k),h=hsOf(t,s);if(j.st===3&&j.to===p&&!E.length)continue;visit(s,E.length?E:[],j.st===3&&j.to===p?k*PERU():unlT(k),[...on,...soon].reduce((a,x)=>a+ageW(x),0)/Math.max(1,OPT.sumW?1:k),!!h&&E.length>0&&j.st>1)}
 if(add>0){const s=LPS()[0];put(s,offC(t,ordC(t)[0]),0,.3)}
 return G}
// cans that cannot be loaded because of the direction the train would leave in: counted by the planner when it compares directions
const shortOf=t=>{const j=t.job;if(!j||j.st>1||!hsOf(t,j.lp))return 0;const w=Math.min(NC,j.items.length-(j.st===1?1:0)+wait.length);return Math.max(0,w-empties(t,j.lp,w).length)};
const midway=t=>{const j=t.job;if(!j)return false;if(j.st===1)return j.items.length>1&&empties(t,j.lp,1).length>0;if(j.st===0)return CARS(t).some(x=>x&&x!==1);const p=j.st===3||hsOf(t,U[j.to]);return !!p&&cansFor(t,j.to).length>0&&(j.st===3||j.un===j.to)};
// orders that wait go on trains that have not finished loading, the one nearest to the lift first
function roomIn(t){const j=t.job;if(!j||j.st>1||!j.items)return 0;const h=hsOf(t,j.lp);if(h&&OPT.join===0&&(j.st===1||CARS(t).some(x=>x)))return 0;const E=empties(t,j.lp,1),n=j.items.length-(j.st===1?1:0),cap=h?E.length:NC-CARS(t).filter(x=>x).length;return Math.max(0,cap-n)}
function fill(){if(NC===1||!wait.length)return;const T=trains.filter(t=>beer(t)&&t.on&&roomIn(t)>0).sort((a,b)=>b.job.st-a.job.st||tripL(a)-tripL(b));for(const t of T){let r=roomIn(t);while(r>0&&wait.length){let i=0;if(OPT.mixTo!==1){i=wait.findIndex(x=>x.to===t.job.to);if(i<0){if(!OPT.mixTo)break;i=0}}const x=wait.splice(i,1)[0];t.job.items.push(x);ev('take',x.n,t);r--;dirty=1}}}
const tripL=t=>{const s=t.job.lp;let e=t.path[t.path.length-1],d=len[e[0]]-t.h;if(hsOf(t,s))return 0;for(let i=0;i<30;i++){e=nxt(e,{job:{st:0,lp:s,to:t.job.to},opt:new Set,loop:'kitchen'});if(e[0]===s)break;d+=len[e[0]]}return d};
function setTo(t){const P=placesOf(t),j=t.job;if(P.length&&!P.includes(j.to)||P.length>1)j.to=P[0];const o=CARS(t).filter(x=>x&&x!==1).concat(j.items);if(o.length){j.t0=Math.min(...o.map(x=>x.t0));j.n=o.reduce((a,x)=>Math.min(a,x.n),1e9)}}
const assign=(t,j)=>{const r=assign0(t,j);if(NC>1&&!j.items){j.items=[{n:j.n,to:j.to,t0:j.t0}];const C=CARS(t);if(j.st===2){const i=C.findIndex(x=>x);C[i<0?0:i]=j.items.pop()}else if(j.st===1&&t.lc===undefined)t.lc=0}return r};
const assign0=(t,j)=>""")
    # goals for the planner
    sub("for(const t of J){const j=t.job,g=[];if(j.st===0)g.push(","for(const t of J){const j=t.job,g=[];if(NC>1){G.set(t,legs(t));continue}if(j.st===0)g.push(")
    sub("const goalOf=t=>{const j=t.job;return","const goalOf=t=>{const j=t.job;if(NC>1&&j&&!(j.st%2)){const g=legs(t)[0];return g?g.s:''}return")
    sub("[goal(t,w,LX(w),(OPT.can","[NC>1?(o=>({s:w,at:{true:Xof(w,true)+o,false:Xof(w,false)+o},dw:0,w:.25}))((nextStop(t)||{}).off||offC(t,0)):goal(t,w,LX(w),(OPT.can")
    sub("if(w)g.push(goal(t,...hp(t,w.to),DWL/1000,.6))","if(w)g.push(NC>1?(z=>({s:z,at:{true:Xof(z,true)+offC(t,ordC(t)[0]),false:Xof(z,false)+offC(t,ordC(t)[0])},dw:loadT(Math.min(NC,wait.length)),w:.6}))(hp(t,w.to)[0]):goal(t,...hp(t,w.to),DWL/1000,.6))")
    sub("past:t.job&&t.h>halt(t,e)+.05&&halt(t,e)>=0?1:0","past:NC>1?(t.job&&[t.job.lp,U[t.job.to]].includes(e[0])&&(g=>g.length&&g[0].s===e[0]&&t.h>g[0].at[e[1]]+.3)(G.get(t)||[])?1:0):t.job&&t.h>halt(t,e)+.05&&halt(t,e)>=0?1:0")
    # turning round at a lift, also when the train stands on more than one section
    sub("&&t.path.length===1&&!(t.sp>0)&&(t.wait>9500||!(t.wait>0))&&(t.wait>0||t.stall>0||t.pkd)&&(t.job||t===homeT||t===portT)","&&(t.path.length===1||NC>1)&&!(NC>1&&midway(t))&&!(t.sp>0)&&(t.wait>9500||!(t.wait>0))&&(t.wait>0||t.stall>0||t.pkd)&&(t.job||t===homeT||t===portT)")
    sub("function flip(t){","""function flipN(t){const o={path:t.path,h:t.h,q:t.q,rev:t.rev,dir:t.dir,st:t.st,est:t.est,to:t.job&&t.job.to,own:Object.keys(own).filter(r=>own[r]===t.id)},tl=headAt(t)-t.L,tot=t.path.reduce((s,e)=>s+len[e[0]],0);drop(t);let p=t.path.map(e=>[e[0],!e[1],0]).reverse(),hd=tot-tl;while(p.length>1&&hd<=tot-len[p[p.length-1][0]]+.01){p.pop()}t.path=p;t.h=hd-p.slice(0,-1).reduce((s,e)=>s+len[e[0]],0);t.est=undefined;t.q=[];t.rev=!t.rev;const e=p[p.length-1];t.dir=e[1];t.st=e[0];const B=ahead(t,1e9).filter(c=>c.body);
 if(t.h>len[e[0]]||!B.every(c=>free(c,t))){unflip(t,o);return null}B.forEach(c=>c.r.forEach(r=>own[r]=t.id));if(t.job&&t.job.st<3&&CARS(t).some(x=>x&&x!==1))setTo(t);return o}
function flip(t){if(NC>1)return flipN(t);""")
    sub("t.st=o.st;t.est=o.est;o.own","t.st=o.st;t.est=o.est;if(NC>1&&t.job&&o.to)t.job.to=o.to;o.own")
    sub("s.T.forEach((t,i)=>{if(goalOf(t)&&!R.first[i])v+=1e5});return v","s.T.forEach((t,i)=>{if(goalOf(t)&&!R.first[i])v+=1e5;if(NC>1&&beer(t))v+=shortOf(t)*(OPT.shortP||90)});return v")
    # which train: the trial must not leave traces
    sub("const s={can:t.can,ld:t.ld};assign(t,{...j});","const s={can:t.can,ld:t.ld,cars:t.cars&&[...t.cars],lc:t.lc};assign(t,{...j});")
    sub("if(PAR.flip&&t.path.length===1&&!(t.sp>0)&&(t.wait>9500","if(PAR.flip&&(t.path.length===1||NC>1)&&!(t.sp>0)&&(t.wait>9500")
    sub("t.job=null;t.can=s.can;t.ld=s.ld;","t.job=null;t.can=s.can;t.ld=s.ld;if(s.cars)t.cars=s.cars;t.lc=s.lc;")
    # orders
    sub("function give(){","function give(){give0();for(const t of trains)if(t.job&&!t.job.tk){t.job.tk=1;ev('take',t.job.n,t,t.job.st)}fill()}\nfunction give0(){")
    sub("wait.push({n:++no,to,t0:T0});give()","wait.push({n:++no,to,t0:T0});ev('order',no,null,to);give()")
    # stop and leave
    sub("function stop(t,k){","""function stopN(t,k){t.hld=0;const j=t.job;if(!j){t.wait=20000;t.at=k;dirty=1;return}const n=nextStop(t);if(k===0){const i=n.i;t.lc=undefined;const more=j.items.length>1&&empties(t,j.lp,1).some(x=>x!==i);t.lc=i;t.wait=loadW(t,j.lp,more,1)*1000;ev('load',j.items[0].n,t,t.lw||0);j.st=1}else{t.uc=undefined;const L=cansFor(t,j.to);t.uc=L[0];j.un=j.to;t.wait=unlW(t,j.to,L.length>1,1)*1000;ev('unload',CARS(t)[t.uc].n,t,t.lw||0);j.st=3}t.at=k;dirty=1;mark()}
function leaveN(t){const j=t.job,C=CARS(t);if(j&&j.st===1&&holdA(t))return;t.at=-1;dirty=1;if(!j){if(t.ld){t.ld=0;t.can=1;C[t.lc||0]=1;t.lc=undefined}mark();return}
 if(j.st===1){const x=j.items.shift();C[t.lc]=x;t.lc=undefined;ev('loaded',x.n,t);if(j.items.length){if(empties(t,j.lp,1).length){j.st=0;mark();return}while(j.items.length){const y=j.items.pop();wait.unshift(y);ev('back',y.n,t)}}j.st=2;j.un='';setTo(t);ev('go',0,t,C.filter(x=>x).length);t.hT=0;t.fT=-1e9;creston(t);if(wait.length)give()}
 else if(j.st===3){const x=C[t.uc];C[t.uc]=null;t.uc=undefined;made++;last1=T0-x.t0;ev('done',x.n,t);if(C.some(x=>x&&x!==1)){j.st=2;if(!cansFor(t,j.to).length){j.un='';setTo(t)}}else{t.job=null;t.can=0;if(wait.length)give();t.hT=0;t.fT=-1e9;creston(t)}}mark()}
function stop(t,k){if(NC>1)return stopN(t,k);if(t.job&&LM!=='map'){t.hld=0;const j=t.job;t.wait=(k===0?loadW(t,j.lp,false,1):unlW(t,j.to,false,1))*1000;ev(k?'unload':'load',j.n,t,t.lw||0);t.at=k;j.st=k+1;dirty=1;mark();return}if(t.job)ev(k?'unload':'load',t.job.n,t);""")
    sub("function leave(t){t.at=-1;","function leave(t){if(NC>1)return leaveN(t);if(t.job&&t.job.st===1){if(holdA(t))return;ev('loaded',t.job.n,t);ev('go',0,t,1)}if(t.job&&t.job.st===3)ev('done',t.job.n,t);t.at=-1;")
    # movement: where the train stops
    sub("let Z=1e9;if(t.wait>0){if(t.wait>9000)Z=z}else for(","let Z=1e9;const S2=NC>1&&beer(t)&&!(t.wait>0)?stopAt(t):null;if(t.wait>0){if(t.wait>9000||NC>1&&beer(t)&&midway(t))Z=z}else if(NC>1&&beer(t)){}else for(")
    sub("if(g[0].a>RB&&!g.every(c=>own1(c,t))||","if(S2&&g[0].a>H+S2.d+10.05&&!g.every(c=>own1(c,t))||g[0].a>RB&&!g.every(c=>own1(c,t))||")
    sub("D=lim-10-H,p=halt(t,e);if(p>=0&&t.h<=p+.05)","D=lim-10-H,p=NC>1&&beer(t)?-1:halt(t,e);const S3=NC>1&&beer(t)?stopAt(t):null;if(NC>1&&beer(t)){if(S3)D=Math.min(D,S3.d)}else if(p>=0&&t.h<=p+.05)")
    sub(" p=halt(t,e);if(p>=0&&!t.job&&Math.abs(t.h-p)<.05)"," const AT=NC>1&&beer(t)?!!S3&&Math.abs(S3.d-m)<.05:0;p=NC>1&&beer(t)?(AT?t.h:-1):halt(t,e);if(p>=0&&!t.job&&Math.abs(t.h-p)<.05)")
    sub("&&!t.can&&!t.ld&&!t.cr){t.ld=1;t.at=0;t.wait=DWL;dirty=1}","&&!t.can&&!t.ld&&!t.cr){t.ld=1;t.at=0;t.wait=DWL;if(NC>1)t.lc=S3.n.i;dirty=1}")
    sub("},halt=(t,E)=>{","},halt=(t,E)=>{if(NC>1&&beer(t)){const S=stopAt(t);if(!S)return -1;const P=t.path.concat(mix?t.q:[]),k=P.indexOf(E);if(k<0||S.k!==k)return -1;return headAt(t)+S.d-P.slice(0,k).reduce((s,e)=>s+len[e[0]],0)}")
    sub("t.h=(t.dir!==false?LX(w):len[w]-LX(w))+t.L/2;","t.h=(t.dir!==false?LX(w):len[w]-LX(w))+(NC>1?offC(t,ordC(t)[sbyCar(t,w,t.dir!==false)]):t.L/2);")
    # Phases 1 and 2: how long a beer train stands, for the train that gives way
    sub("(b.job.st===0&&i>i1?DWL/1000:0)","(b.job.st===0&&i>i1?(NC>1?loadT(b.job.items.length):DWL/1000):0)"); sub("(i===i2?DWU/1000:0)","(i===i2?(NC>1?unlT(NC):DWU/1000):0)")
    sub("window.kittTest={OPT,","window.kittTest={OPT,EV,NC,legs,stopAt,nextStop,CARS,loads:()=>[LS,US],midway,")
    sub("t.can=t.ld=t.rest=","t.cars=null;t.lc=t.uc=undefined;t.can=t.ld=t.rest=")
    sub("t.run=Math.max(0,...trains.filter(q=>q!==t&&q.on).map(q=>q.run||0));t.can=t.ld=0;","t.run=Math.max(0,...trains.filter(q=>q!==t&&q.on).map(q=>q.run||0));t.can=t.ld=0;t.cars=null;t.lc=t.uc=undefined;")
    return c
