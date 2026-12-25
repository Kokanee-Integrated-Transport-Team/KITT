// hooks.mjs: special dispatchers for the tests, by name (set.hook). Each gets (run, id, set) and returns a result
import {rng} from './cases.mjs';
const h=t=>{let x=7;for(const c of t)x=Math.imul(x,31)+c.charCodeAt(0)|0;return x>>>0};
// bad on purpose: orders and beer trains drawn by lot, and the newest order first
export function lottery(run,id,S){const R=rng(h(id));return run(id,{...S,GIVE:(W,T)=>[W.length-1,T[Math.floor(R()*T.length)].id]})}
// with hindsight: every way to give the orders to the trains is played to the end with the present planner; the best end counts. Only for orders that all come at once
export function hindsight(run,id,S){const max=S.max||60,key=r=>{const T=r.b.map(b=>b[2]<0?9999:b[2]).sort((a,b)=>a-b);return (r.red||r.touch||r.own||r.miss?1e6:0)+T.reduce((a,b)=>a+b)/T.length};let best=run(id,{par:S.par}),bk=key(best),k0=bk,n=1;const Q=[[]],seen=new Set;let evals=0;
 // tree of decisions: a list of choices is forced, after it today's rule decides; each run also tells which choices there were
 while(Q.length&&n<max){const F=Q.shift(),opts=[];let k=0;const r=run(id,{par:S.par,GIVE:(W,T)=>{const c=[];for(let i=0;i<W.length;i++)for(const t of T)c.push([i,t.id]);if(k<F.length)return F[k++];opts.push(c);k++;return null}});n++;const v=key(r);if(v<bk){bk=v;best=r;best.forced=F}
  if(opts.length&&F.length<(S.deep||4))for(const c of opts[0]){Q.push([...F,c])}}
 best.runs=n;best.gain=Math.round(k0-bk);best.open=Q.length;return best}
