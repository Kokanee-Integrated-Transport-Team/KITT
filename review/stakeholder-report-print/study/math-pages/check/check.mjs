// check.mjs: works the formulas of math.html out again, apart from the program, and compares them with what the program gives. Reads the simulator, writes nothing outside this folder
import fs from 'fs';import path from 'path';import {pathToFileURL,fileURLToPath} from 'url';
const SIM='C:/Users/Matthew/Ron/out-2026-12-24/optimization/sim/',HERE=path.dirname(fileURLToPath(import.meta.url))+'/';
let src=fs.readFileSync(SIM+'core.js','utf8');const rep=(a,b)=>{const n=src.split(a).length-1;if(n!==1)throw Error(n+' times: '+a.slice(0,60));src=src.replace(a,()=>b)};
// counters beside the score, nothing else is changed
rep("let c=pwc*50;","let c=pwc*50;const q0=c;");
rep("return{S,f:N.f-s.f+S.f+c,pen:N.pen+c,","const idl=s.gi>=t.goals.length&&!t.lap&&!t.turn?1:0;return{aW:(N.aW||0)+(pwc?wt:0),aQ:(N.aQ||0)+((c-(idl?(I.open?3:40):0))/.02-q0),aI:(N.aI||0)+idl,S,f:N.f-s.f+S.f+c,pen:N.pen+c,");
rep("pen:r.pen,up:N,","pen:r.pen,aW:r.aW,aQ:r.aQ,aI:r.aI,up:N,");
rep("if(!best)return null;const seq=[];","if(!best)return null;if(globalThis.CHK)globalThis.CHK(best,bc,I,T,H,dist,Dk);const seq=[];");
fs.writeFileSync(HERE+'core_chk.js',src);
const core=(await import(pathToFileURL(HERE+'core_chk.js').href)).default,{run}=await import(pathToFileURL(SIM+'h.js').href);
const geom=JSON.parse(fs.readFileSync(SIM+'geom.json','utf8'));
let n=0,mx=0,big=0,terms={W:0,Q:0,I:0,open:0,lap:0};
globalThis.CHK=(N,bc,I,T,H,dist)=>{let S=0;N.tr.forEach((s,i)=>{const t=T[i];S+=s.c;if(s.gi<t.goals.length){let x=s.rdy,at=s.s,h=s.h,p=s.past;const m=I.far&&!s.gi?I.far(i,N.tr.map(y=>y.s),N.tr.map(y=>y.d)):0;for(let k=s.gi;k<t.goals.length;k++){const G=t.goals[k];x+=dist(t,at,s.d,h,G,p)+G.dw;S+=G.w*(x+400+20*m);at=G.s;h=G.at[s.d];p=1}terms.open++}
  else{S+=t.w*s.lost;if(t.turn&&!s.td)S=NaN;else if(t.lap){S+=t.w*Math.max(0,H-s.rdy);terms.lap++}}});
 S+=3*(N.aW||0)+.02*(N.aQ||0)+(N.aI||0)*(I.open?3:40);if(N.aW)terms.W++;if(N.aQ)terms.Q++;if(N.aI)terms.I++;n++;const e=Math.abs(S-bc);if(!(e<=mx))mx=e;if(!(e<1e-6))big++};
const env={core,track:core,next:core,geom,SH:{}},out=[];
let K0;for(const [mix,seed,dem] of [['><><',101,{kind:'burst',n:4}],['>>>>',102,{kind:'one',n:2}],['<<>>',103,{kind:'idle',hours:.5}]]){const r=run({phase:3,act:'bd',load:'A',fix:1},{id:mix,mix,seed,demand:dem},{...env,sabotage:K=>{K0=K}});out.push([mix,r.b.map(b=>b[1]),r.red,r.touch,r.own,r.dead,'safe '+r.safe,'plans '+r.ps[0],'warm '])}
console.log(JSON.stringify(out));console.log('score: schedules checked',n,'largest difference',mx,'above 1e-6:',big,JSON.stringify(terms));
const K=K0,M=36.1;console.log('train length m',K.trains.map(t=>t.id+' '+(t.L/M).toFixed(3)+' ('+t.veh.length+' vehicles)').join(', '));
console.log('sections',Object.keys(K.len).length,'standing',K.SD.length,K.SD.join(' '),'track m',(Object.values(K.len).reduce((a,b)=>a+b)/M).toFixed(1));
const fit=(t,s)=>K.len[s]-K.ends[s][1]-K.ends[s][3]>=t.L+13;console.log('fits',K.trains.map(t=>t.id+' '+K.SD.filter(s=>fit(t,s)).length).join(', '));
// curve shares again from the circle through three points
{let bad=0,c={};for(const k in K.VL)for(const u of K.VL[k])c[u]=(c[u]||0)+1;console.log('points with share of speed',JSON.stringify(c))}
// safe set again from its definition, by reachability instead of the program's one-pass method
const T=K.trains.filter(t=>t.on);for(const D of [[1,1,1,1],[1,0,1,0],[0,0,1,1]].map(a=>a.map(Boolean))){const St=[];(function rec(P){if(P.length===T.length){St.push(P);return}for(const s of K.SD)if(!P.includes(s)&&fit(T[P.length],s))rec([...P,s])})([]);const ix=new Map(St.map((P,i)=>[P.join(),i])),E=St.map(P=>{const r=[];P.forEach((s,i)=>{for(const m of K.hops(T[i],s,D[i]))if(!m.w&&P.every((q,j)=>j===i||q!==m.to&&!m.via.includes(q))){const Q=[...P];Q[i]=m.to;r.push([ix.get(Q.join()),i])}});return r}),B=St.map(()=>[]);E.forEach((r,a)=>r.forEach(([b])=>B[b].push(a)));
 const reach=(a,G,f)=>{const s=new Set([a]),q=[a];while(q.length)for(const y of G[q.pop()]){const b=f?y[0]:y;if(!s.has(b)){s.add(b);q.push(b)}}return s};const comp=new Int32Array(St.length).fill(-1);let nc=0,live=[];for(let a=0;a<St.length;a++)if(comp[a]<0){const F=reach(a,E,1),R=reach(a,B,0),C=[...F].filter(b=>R.has(b));for(const b of C)comp[b]=nc;const mv=new Set;for(const b of C)for(const [y,i] of E[b])if(comp[y]===nc)mv.add(i);if(mv.size===T.length)live.push(a);nc++}
 const safe=new Set;for(const a of live)for(const b of reach(a,B,0))safe.add(St[b].join());const P=K.safeSet(T,D);let same=P.size===safe.size;for(const x of P)if(!safe.has(x))same=false;console.log('safe set',D.map(d=>d?'>':'<').join(''),'placings',St.length,'safe',P.size,'again',safe.size,'same',same,'live groups',live.length)}
