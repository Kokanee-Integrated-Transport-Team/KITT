const $=i=>document.getElementById(i),K=window.kittTest;let sd=SEED*48611+17;const R=n=>{sd=(sd*16807)%2147483647;return sd%n},LOG=window.LOG=[];
const b=K.trains[0],f=K.trains[2],click=i=>{const e=typeof i==='string'?($(i)||document.querySelector(i)):i;if(e&&!e.disabled&&e.getClientRects().length){e.click();K.setRun(false);return 1}return 0};
const F={touch:0,both:0,spot:0,red:0,out:0,back:0};let T=0,spotOn=1;
const pts=t=>{const H=K.headAt(t),a=[];for(let d=1;d<t.L;d+=3)a.push(K.spot(t,H-d));return a};
const cen=t=>{const e=t.path[t.path.length-1],c=t.h-t.L/2;return [e[0],e[1]?c:K.len[e[0]]-c]};
const SPOT={};// learned: where the train stands at the lifts on the untouched page
function note(k,x){if(!F[k]++)LOG.push('FIRST '+k+' '+x+' at '+Math.round(T))}
function look(){if(!K.trains[0].on||!K.trains[2].on)return;const P=pts(b),Q=pts(f);let q=0;for(const u of P)for(const v of Q)if(Math.hypot(u[0]-v[0],u[1]-v[1])<6)q=1;if(q)note('touch',st());
 const B=new Set(K.ahead(b,5).filter(c=>c.body).flatMap(c=>c.r));if(K.ahead(f,5).some(c=>c.body&&c.r.some(r=>B.has(r))))note('both',st())}
const st=()=>K.trains.filter(t=>t.on).map(t=>t.id+' '+t.path.map(e=>e[0]+(e[1]?'>':'<')).join('/')+' h'+Math.round(t.h)+(t.crOn?' cr':'')+(t.pkd?' pk':'')+(t.job?' j'+t.job.st:'')).join(' | ');
let nst=0;function tick(ms){for(const t of [...K.trains].sort(K.first1))if(t.on){const e=t.path[t.path.length-1],g=K.sig.find(s=>s.s===e[0]&&s.f===e[1]);let v=9;if(g&&t.h<=g.o&&g.o-t.h<12&&!t.crOn)v=K.clear(g)[0];const h0=t.h,c=t.crOn,o0=t.run||0;K.go(t,ms/SP());if(v===0&&K.phase()<3&&!t.crOn&&!c&&(t.path[t.path.length-1]!==e||t.h>g.o))note('red',t.id+e+' ph'+K.phase()+' opp'+K.opp()+' '+st());
  if(K.opp()&&spotOn&&t===b&&t.wait>0&&t.job){const [s,x]=cen(t),w=t.job.st===1?'WT':'WE';if(s!==w)note('spot',st());else{if(SPOT[w]===undefined)SPOT[w]=x;if(Math.abs(SPOT[w]-x)>.2)note('spot',w+' '+x.toFixed(1)+' instead of '+SPOT[w].toFixed(1)+' '+st())}}}
 T+=ms/1000;if(K.opp()&&b.on&&!b.path.every(e=>/^W[TXE]$/.test(e[0])))note('out',st());if(++nst%4===0)look()}
const SP=()=>+$('speed').value;const run=s=>{const n=Math.ceil(s/.34);for(let i=0;i<n;i++)tick(340)};
const busyB=()=>K.state().wait||K.state().jobs.some(x=>x!==null);
// at the end: one more beer must be delivered and the freight train must run
function live(lim=900){const o={};click('or-b');let k=0;while(k<lim&&busyB()){run(1);k++}o.sec=k;o.left=busyB()?1:0;const r=f.run||0;run(500);o.frun=Math.round((f.run||0)-r);o.st=st();o.bad=o.left||o.frun<700?1:0;return o}
let OUT={};K.setRun(false);
