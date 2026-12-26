// check3.mjs: second check, written apart from check.mjs. Equations (2), (12) to (21) of math.html as plain functions of metres and seconds; every schedule the program makes in real runs is worked out again
// movement by movement (time an element is needed, time it is given back, wait, ready time) and as a score. Then the predictions are compared with what the simulated trains really did
import fs from 'fs';import path from 'path';import {pathToFileURL,fileURLToPath} from 'url';
const SIM='C:/Users/Matthew/Ron/out-2026-12-24/optimization/sim/',HERE=path.dirname(fileURLToPath(import.meta.url))+'/';
let src=fs.readFileSync(SIM+'core.js','utf8');const rep=(a,b)=>{const n=src.split(a).length-1;if(n!==1)throw Error(n+' times: '+a.slice(0,60));src=src.replace(a,()=>b)};
rep("if(!best)return null;const seq=[];","if(!best)return null;if(globalThis.CHK3)globalThis.CHK3({best,bc,root,I,T,H,K,ix});const seq=[];");
fs.writeFileSync(HERE+'core_chk3.js',src);
const core=(await import(pathToFileURL(HERE+'core_chk3.js').href)).default,{run}=await import(pathToFileURL(SIM+'h.js').href),geom=JSON.parse(fs.readFileSync(SIM+'geom.json','utf8'));
const M=36.1,MPH=.44704/87.1;                                                     // map units in 1 m; 1 scale mph in m/s
const F1=new Set(['N1','L1','WW','WA','WT','WQ','WX','WE','E1','CM','CR','E2','NW','NL']),F2=new Set(['N1','L1','L2','N2','WW','WA','WT','WQ','WX','WE','E1','CM','CR','E2','NW','NL','S1','ARRS','NA','NB','WLOW','WC','WB','WJ','WTOP']);
const D={rdy:[0,0],o:0,free:[0,0],score:[0,0],n:0,mv:0,waits:0,terms:{}},dif=(k,a,b)=>{const e=Math.abs(a-b);D[k][0]=Math.max(D[k][0],e);D[k][1]+=e};
const TC=new Map,ST=+(process.argv[2]||.5);        // step of the integration in map units: 0.5 = 0.014 m, or 4 = 0.11 m as the program takes it
// (12): running time of the head from h0 to any place, own integration in steps of 0.014 m
function tau(K,t,E,h0,end){const key=[t.id,t.cap,t.slow,E.map(e=>e.join('')).join('/'),h0.toFixed(2),end.toFixed(2)].join();if(TC.has(key))return TC.get(key);const B=[];let x=0;for(const [s,f] of E){B.push([x,s,f]);x+=K.len[s]}const Z=B[B.length-1][0]+end,st=ST,n=Math.max(1,Math.ceil((Z-h0)/st)),a0=Math.max(0,h0-t.len);
 const at=y=>{let j=0;while(j<B.length-1&&(ST>1?y>B[j+1][0]:y>=B[j+1][0]))j++;return[B[j][1],B[j][2],y-B[j][0]]},kap=y=>{const [s,f,z]=at(y),u=K.curve[s];return u[Math.min(u.length-1,Math.max(0,Math.round(f?z:K.len[s]-z)))]},ks=[];for(let y=a0;y<=Z+st;y+=st)ks.push(kap(y));
 const T=new Float64Array(n+1);for(let q=0;q<n;q++){const y=h0+q*st,p=Math.round((y-a0)/st),lo=Math.max(0,p-Math.ceil(t.len/st));let u=1;for(let w=lo;w<=p;w++)u=Math.min(u,ks[Math.min(w,ks.length-1)]);const s=at(y)[0],c=t.long?(F2.has(s)?Math.max(t.cap,30):t.cap):(F1.has(s)&&!t.slow?Math.max(t.cap,30):t.cap);T[q+1]=T[q]+Math.min(st,Z-h0-q*st)/M/(u*c*MPH)}
 const g=y=>{const q=Math.max(0,Math.min(n,(y-h0)/st)),i=Math.floor(q);return i>=n?T[n]:T[i]+(T[i+1]-T[i])*(q-i)};const o={at:g,T:T[n],Z};TC.set(key,o);return o}
globalThis.CHK3=({best,bc,root,I,T,H,K,ix})=>{D.n++;const RP=[];                      // RP: predictions, read below
 const st=T.map((t,i)=>{const s=root.tr[i];return{s:s.s,d:s.d,h:s.h,rho:s.rdy,stand:s.stp,k:s.gi,lost:0,sumC:s.c,past:s.past,tail:(s.tl||[]).map(a=>[...a])}}),A=Float64Array.from(root.av),chain=[];for(let N=best;N.up;N=N.up)chain.unshift(N);
 let S=0,Wb=0,eta=0,N0=0;const who=Int8Array.from(root.who),FR={},nm=[...ix.keys()];who.forEach((i,r)=>{if(i>=0)FR[i+nm[r]]=root.av[r]});
 for(const N of chain){const m=N.mv,i=m.i,t=T[i],s=st[i],E=[[s.s,s.d],...m.g];D.mv++;const G=t.goals[s.k],stop=(q,f)=>K.len[q]-(f?K.ends[q][3]:K.ends[q][1])-10,end=G&&m.to===G.s?G.at[m.d]:stop(m.to,m.d),R=tau(K,t,E,s.h,end);
  // elements along the way in the order of travel; groups = turnouts and the block beyond them
  const C=[];let x=0;for(const [q,f] of E){const n=K.len[q];for(const c of f?K.chunks[q]:[...K.chunks[q]].reverse())C.push([x+(f?c.a:n-c.b),x+(f?c.b:n-c.a),c.r,c.t]);x+=n}
  const gr=[],rel=new Map;let cur=null;for(const [a,b,r,tn] of C){if(a>=R.Z)break;if(b+t.len+3>s.h||a>s.h)for(const q of r)rel.set(q,b+t.len+3);if(a>s.h){if(!cur)gr.push(cur={y:a,r:new Set});r.forEach(q=>cur.r.add(q));if(!tn)cur=null}}
  const back=[];for(const [r,y] of rel)if(y<=R.Z)back.push([R.at(y),r]);const old=s.tail;s.tail=[];for(const [r,y] of rel)if(y>R.Z)s.tail.push([ix.get(r),y-R.Z]);const names=new Set([...rel.keys()].map(r=>ix.get(r)));for(const [r,y] of old)if(!names.has(r)){if(y<=R.Z-s.h)back.push([R.at(s.h+y),r,1]);else s.tail.push([r,y-(R.Z-s.h)])}back.sort((a,b)=>a[0]-b[0]);
  const al=t.cap/(2*t.acc),be=t.cap/(2*t.dec);let de=s.stand?al:0,k=0,w=0,by=-1;const give=lim=>{while(k<back.length&&back[k][0]<=lim){const r=back[k][2]?back[k][1]:ix.get(back[k][1]),v=s.rho+back[k][0]+de;D.free[0]=Math.max(D.free[0],Math.abs(v-N.av[r]));A[r]=v;who[r]=i;if(FR[i+nm[r]]===undefined)FR[i+nm[r]]=v;k++}};
  gr.forEach((g,q)=>{const o=R.at(g.y);give(o);let a=-1e9,b=-1;for(const r of g.r)if(A[ix.get(r)]>a){a=A[ix.get(r)];b=who[ix.get(r)]}const first=!q&&s.stand,e=Math.max(0,a-(s.rho+o+de-(first?0:be)));if(e>0){w+=e;if(by<0||e>20)by=b;de+=e+(first?0:al*Math.min(1,e/12));D.waits++}});give(1e9);
  if(!G&&!t.lap&&!t.turn)N0++;                                                      // a movement of a train that has no stop left and runs no laps
  if(G&&w>1&&by>=0&&T[by].long)Wb+=w;if(t.avoid&&!m.w&&!(t.off&&t.off.includes(s.s)))for(const v of [...m.via,m.to])eta+=t.avoid[v]||0;
  Object.assign(s,{s:m.to,d:m.d,h:end,rho:s.rho+R.T+de,stand:0,lost:s.lost+de,past:0});dif('rdy',s.rho,m.end);if(process.env.V&&Math.abs(s.rho-m.end)>1&&(D.v=(D.v||0)+1)<6)console.log(t.id,t.slow,t.cap,E.map(e=>e.join('')).join('/'),'h',st[i].h,'mine',R.T.toFixed(2),de.toFixed(2),s.rho.toFixed(2),'prog',m.end.toFixed(2),'wait',w.toFixed(2),m.wait.toFixed(2),'fv',t.fv,t.lcv,'pace',t.pace);
  for(let G=t.goals[s.k];G&&G.s===s.s&&s.h<=G.at[s.d]+1&&!s.past;G=t.goals[s.k]){s.rho+=G.dw;if(G.dw)s.stand=1;s.sumC+=G.w*s.rho;s.k++;s.past=1}}
 // (18) to (21)
 T.forEach((t,i)=>{const s=st[i];S+=s.sumC;if(s.k<t.goals.length){const far=I.far&&!s.k?I.far(i,st.map(z=>z.s),st.map(z=>z.d)):0;let x=s.rho,q=s.s,h=s.h,p=s.past;for(let k=s.k;k<t.goals.length;k++){const G=t.goals[k];let b=0;if(!(q===G.s&&!p&&h<=G.at[s.d]+1)){b=1e9;const go=(c,g,via)=>{for(const l of K.links){if(l.a!==c||l.d!==s.d||l.w||via.includes(l.b))continue;const E=[...g,...l.g];if(t.len>30&&l.b==='N2')continue;if(l.b===G.s)b=Math.min(b,tau(K,t,[[q,s.d],...E],h,G.at[s.d]).T);if(l.b!==q)go(l.b,E,[...via,l.b])}};go(q,[],[]);if(b>1e8)b=900}else b=Math.max(0,G.at[s.d]-h)/M/(t.cap*MPH);x+=b+G.dw;S+=G.w*(x+400+20*far);q=G.s;h=G.at[s.d];p=1}}
  else{S+=t.w*s.lost;if(t.lap)S+=t.w*Math.max(0,600-s.rho)}});
 S+=3*Wb+.02*eta+N0*(I.open?3:40);dif('score',S,bc);if(process.env.V&&Math.abs(S-bc)>1&&(D.u=(D.u||0)+1)<6)console.log('S',S,bc,Wb,eta,N0,'open',I.open,T.map((t,i)=>[t.id,t.goals.length,st[i].k,t.lap,best.tr[i].gi,+t.w.toFixed(3)].join(':')).join(' '));D.big=Math.max(D.big||0,Math.abs(bc));D.sum=(D.sum||0)+Math.abs(bc);globalThis.LAST={FR,ids:T.map(t=>t.id),n:chain.length}};
// what really happened: for each element, the time the schedule in force gave for the train to leave it, against the time the safety layer freed it
const occ=[],eta=[];const env={core,track:core,next:core,geom,SH:{}};
for(const [mix,seed,dem] of [['><><',201,{kind:'burst',n:4}],['<<>>',202,{kind:'one',n:3}],['>>>>',203,{kind:'burst',n:3}]]){let P=null,pn=-1,own={},wt=0;
 const r=run({phase:3,act:'bd',load:'A',fix:1},{id:mix,mix,seed,demand:dem},{...env,sabotage:K=>{const g=K.go;K.go=(t,dt)=>{const m=g(t,dt),now=K.T0()/1000;if(LASTOF()!==P){P=LASTOF();P.t=now}const o=K.own();if(t===K.trains.find(q=>q.on)){for(const e in own)if(own[e].id!==o[e]){const h=own[e];const p=(h.L||[]).filter(a=>now-a[0]>=15).pop();if(p)occ.push([p[1]-now,now-p[0]]);delete own[e]}for(const e in o){const h=own[e]||(own[e]={id:o[e]});if(P&&P!==h.P){h.P=P;const a=P.FR[P.ids.indexOf(o[e])+e];if(a>5){(h.L=h.L||[]).push([P.t,P.t+a])}}}}
  if(t.job&&t.job.pred)eta.push?.call(JOBS(mix,t.job),0);return m}}});
 for(const j of Object.values(JB).filter(j=>j.mix===mix)){const b=r.b;j.done=1}
 console.log(mix,'beers s',r.b.map(b=>b[1]).join(' '),'red',r.red,'touch',r.touch,'own',r.own);globalThis.RB=(globalThis.RB||[]).concat(r.b.map((b,i)=>[mix+(i+1),b[1]]))}
function LASTOF(){return globalThis.LAST}
function JOBS(mix,j){globalThis.JB=globalThis.JB||{};const k=mix+j.n;JB[k]={mix,pred:j.pred};return[]}
const q=(a,p)=>{a=[...a].sort((x,y)=>x-y);return a[Math.floor(p*(a.length-1))].toFixed(1)};
console.log('schedules',D.n,'movements',D.mv,'waits',D.waits);
console.log('ready time after each movement, s: mean difference',(D.rdy[1]/D.mv).toFixed(3),'largest',D.rdy[0].toFixed(2));
console.log('time an element is given back, s: largest difference',D.free[0].toFixed(2));
console.log('score: mean difference',(D.score[1]/D.n).toPrecision(3),'largest',D.score[0].toPrecision(3),'mean score',(D.sum/D.n).toFixed(1),'largest score',D.big.toFixed(1));
console.log('real run, element freed: last prediction made 15 s or more before, minus real, s: number',occ.length,'median',q(occ.map(a=>a[0]),.5),'5 to 95 %',q(occ.map(a=>a[0]),.05),q(occ.map(a=>a[0]),.95),'median lead time s',q(occ.map(a=>a[1]),.5));
const e2=RB.filter(([k])=>JB[k]&&JB[k].pred.length).map(([k,b])=>{const p=JB[k].pred;return[k,p[0][1],p[p.length-1][1],b]});console.log('beer, s after the order: first prediction, last prediction, real',JSON.stringify(e2));
