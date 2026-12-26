// patch_tune.mjs: core.js -> core_tune.js, h.mjs -> h_tune.mjs, run.mjs -> run_tune.mjs. Adds two switches of the map-next helper, both 0 = off (as today), and a counter of the planning work. No safety rule is touched.
// swap: an order whose beer is not loaded yet goes to the other, free beer train when that one is better by this many seconds of plan cost (looked at every 8 s). pdn: the delivery time itself counts this many times when trains and ways of leaving are compared
import fs from 'fs';const rd=f=>fs.readFileSync(new URL(f,import.meta.url),'utf8'),wr=(f,c)=>{fs.writeFileSync(new URL(f,import.meta.url),c);console.log(f,c.length)};
let c=rd('./core.js');const r=(a,b,n=1)=>{const k=c.split(a).length-1;if(k!==n)throw Error(k+' times instead of '+n+': '+a);c=c.split(a).join(b)};
r('ord:1,gik:0}','ord:1,gik:0,swap:0,pdn:0}');
r('if(goalOf(t)&&!R.first[i])v+=1e5});return v}','if(goalOf(t)&&!R.first[i])v+=1e5;else if(PAR.pdn&&t.job&&R.done[i])v+=PAR.pdn*R.done[i]});return v}');
r('function pickT(j){const B=','let PV={},swT=-1e9;function swapJob(){swT=T0;for(const t of trains){const j=t.job;if(!j||j.st!==0||!t.on||t.crOn||t.cr||t.turn||!trains.some(q=>q!==t&&beer(q)&&q.on&&!q.job&&!q.crOn&&!q.free&&!q.turn&&q.st))continue;t.job=null;const J={n:j.n,to:j.to,t0:j.t0,d:j.d},b=pickT(J);t.job=j;if(b&&b!==t&&PV[b.id]<PV[t.id]-PAR.swap){t.job=null;assign(b,J);PS.swaps=(PS.swaps||0)+1;mark();return}}}\nfunction pickT(j){PV={};const B=');
r('/* the loaded train at D is far from every other place */if(v<bv)','/* the loaded train at D is far from every other place */PV[t.id]=v;if(v<bv)');
r('let flips=0;function dispatch(){','let flips=0;function dispatch(){if(PAR.swap&&PAR.pick&&mix&&!force&&T0-swT>8000)swapJob();');
r('resetClock:()=>{T0=1e6;','resetClock:()=>{T0=1e6;swT=-1e9;');
// counter: movements tried (sim) and plans made
r('if(!best)return null;const seq=[];','window.SIMS=(window.SIMS||0)+sims;window.PLANS=(window.PLANS||0)+1;if(!best)return null;const seq=[];');
wr('./core_tune.js',c);
c=rd('./h.mjs');r("'./core.js'","'./core_tune.js'");
r('let quiet=0,ns=0;','let quiet=0,ns=0;const SW=[];let s0=0;o.window.SIMS=0;o.window.PLANS=0;');
r('step();const nw=T0()-t0;','step();const nw=T0()-t0;{const q=o.window.SIMS-s0;if(q>0)SW.push(q);s0=o.window.SIMS}');
r('const t0=T0(),B=[]','s0=o.window.SIMS;const p0=o.window.PLANS,t0=T0(),B=[]');
r('r.pn=K.PS.n;','SW.sort((a,b)=>a-b);r.sw=[SW.length,Math.round(SW.reduce((a,b)=>a+b,0)/Math.max(1,SW.length)),SW[Math.floor(SW.length*.95)]||0,SW[Math.floor(SW.length*.99)]||0,SW[SW.length-1]||0,o.window.PLANS-p0];r.swaps=K.PS.swaps||0;r.pn=K.PS.n;');
r('none:0,rej:0,back:0,stuck:0,wide:0,flips:0}','none:0,rej:0,back:0,stuck:0,wide:0,flips:0,swaps:0}');
wr('./h_tune.mjs',c+'// added by patch_tune.mjs: sw = [decisions (moments with planning), movements tried per decision: mean, 95 %, 99 %, most; plans made]; swaps = orders given to the other train\n');
c=rd('./run.mjs');r("import('./h.mjs')","import('./h_tune.mjs')");wr('./run_tune.mjs',c);
