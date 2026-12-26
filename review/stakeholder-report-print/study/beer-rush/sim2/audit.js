// audit.js: an independent look at every step of a run (called through env.dbg). It uses only where the trains are drawn (spot), what is on the cars and the list of events. Written by the attacker, shares no rule with beer_cars.py.
const M=36.1,SC=1.16,LO=.241*M*SC,CW=.2*M*SC;
export function audit(S){
 const NC=S.cars||1,a={bad:[],vmax:0,jump:0,near:0,minLoad:1e9,minUnl:1e9,minGapA:1e9,minGapU:1e9,off:0,pre:-1,cans:{}},st={},ld={},un={},last={},seen={};let nE=-1,n=0,first=true;
 const P={b:[891.4,212],d:[302,386.2]},A=[836,147.5],d2=(p,q)=>Math.hypot(p[0]-q[0],p[1]-q[1]),bad=(k,x)=>{if(a.bad.length<8)a.bad.push(k+' '+x)};
 // true middle of car i, measured from the head of the train
 const mid=(t,i)=>t.rev?(NC-1-i)*CW+CW/2:LO+CW/2+i*CW;
 a.hook=(T,pic,K)=>{const on=K.trains.filter(t=>t.on);n++;if(nE<0){nE=0}
  if(first){first=false;a.pre=on.filter(t=>t.id[0]==='b').reduce((s,t)=>s+(NC>1?(t.cars||[]).filter(x=>x).length:(t.can?1:0)),0)}
  for(const t of on){const H=K.headAt(t),h=K.spot(t,H),q=K.spot(t,Math.max(0,H-t.L)),o=st[t.id];if(o){const f=o.rev!==t.rev,m1=f?d2(h,o.q):d2(h,o.h),m2=f?d2(q,o.h):d2(q,o.q),v=Math.max(f?0:m1,f?0:m2);if(f&&Math.max(m1,m2)>3.2){a.jump++;bad('JUMP',pic())}if(!f){a.vmax=Math.max(a.vmax,v);if(v>30*.44704/87.1*M*.34*1.45){a.jump++;bad('FAST '+v.toFixed(2),pic())}}o.still=m1<.01&&m2<.01?o.still+1:f?o.still:0;o.h=h;o.q=q;o.rev=t.rev}else st[t.id]={h,q,rev:t.rev,still:0}}
  for(;nE<K.EV.length;nE++){const [k,no,t,id,x]=K.EV[nE],tr=K.trains.find(z=>z.id===id),s=id&&st[id];
   if(k==='order'){seen[no]={to:x,t,n:0};continue}if(!seen[no])continue;const O=seen[no];
   if(k==='take'){if(t<O.t-.01)bad('KNEW',no)}
   else if(k==='load'){ld[id]={no,t,i:NC>1?tr.lc:0};O.ld=(O.ld||0)+1;if(O.ld>1)bad('LOADED TWICE',no);const H=K.headAt(tr),p=K.spot(tr,H-mid(tr,ld[id].i)),z=d2(p,A);a.off=Math.max(a.off,z);if(z>5.6)bad('LOAD PLACE '+z.toFixed(1),pic());s.still=0}
   else if(k==='loaded'){const l=ld[id];if(!l||l.no!==no)bad('LOADED WITHOUT LOAD',no);else{const w=t-l.t;a.minLoad=Math.min(a.minLoad,w);if(w<29.6)bad('LOAD TOO FAST '+w,no);if(s.still<80)bad('MOVED WHILE LOADING '+s.still,pic())}if(last.A)a.minGapA=Math.min(a.minGapA,t-last.A);last.A=t;O.car=id}
   else if(k==='unload'){un[no]={no,t};const i=NC>1?tr.uc:0,H=K.headAt(tr),z=d2(K.spot(tr,H-mid(tr,i)),P[O.to]);a.off=Math.max(a.off,z);if(z>5.6)bad('UNLOAD PLACE '+O.to+' '+z.toFixed(1),pic());if(!(S.opt||{}).allU&&NC>1&&(!tr.cars[i]||tr.cars[i].n!==no))bad('WRONG CAR',no);if(O.car&&O.car!==id)bad('OTHER TRAIN',no);s.still=0}
   else if(k==='done'){const l=un[no];O.n++;if(O.n>1)bad('TWICE',no);if(!l||l.no!==no)bad('DONE WITHOUT UNLOAD',no);else{const w=t-l.t;a.minUnl=Math.min(a.minUnl,w);if(w<29.6)bad('UNLOAD TOO FAST '+w,no);if(s.still<80)bad('MOVED WHILE UNLOADING '+s.still,pic())}if(last[O.to])a.minGapU=Math.min(a.minGapU,t-last[O.to]);last[O.to]=t;a.cans[O.to]=(a.cans[O.to]||0)+1;if(!O.ld)a.noload=(a.noload||0)+1}}
  if(n%3===0){const p=on.map(t=>{const H=K.headAt(t),z=[];for(let d=1;d<t.L;d+=3)z.push(K.spot(t,H-d));return z});for(let i=0;i<p.length;i++)for(let j=0;j<i;j++){let m=1e9;for(const u of p[i])for(const v of p[j]){const x=d2(u,v);if(x<m)m=x}a.minD=Math.min(a.minD||1e9,m);if(m<5){a.near++;bad('TOUCH '+m.toFixed(1),pic())}}}};
 a.end=()=>{const o={...a};delete o.hook;delete o.end;for(const k of ['vmax','off','minLoad','minUnl','minGapA','minGapU','minD'])o[k]=+(o[k]||0).toFixed(2);o.vmax=+(o.vmax/M/.34).toFixed(3);const w=Object.values(seen).filter(x=>x.n!==1).length;if(w)o.missing=w;return o};
 return a}
