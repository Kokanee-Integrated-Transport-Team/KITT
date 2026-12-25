"""patch_blocks.py: index.html (final dispatcher page, unchanged) -> index_b.html with window.KITT_BLK = {section: number of blocks | [cut positions in map units]}.
Without KITT_BLK the page behaves as before."""
import io
D='C:/Users/Matthew/Ron/out-2026-12-24/map-95-blocks/'
h=io.open(D+'index.html',encoding='utf-8',newline='').read()
def sub(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:100]); h=h.replace(a,b)
# 1. more than one detected block in the middle of a section. The names go on counting: S10, S11, S12
sub("const pts={},chunks={},M=36.1,","const BLK=window.KITT_BLK||{},CUTS={},blkOf=s=>chunks[s].filter(c=>!c.t).map(c=>c.r[0]),pts={},chunks={},M=36.1,")
sub("c.push({a:al,b:L-bl,r:[(k==='WX'?'WE':k)+0],t:0});","{const q=BLK[k],z=!q?[]:Array.isArray(q)?q:Array.from({length:q-1},(_,i)=>al+(L-bl-al)*(i+1)/q),e=[al,...z,L-bl];CUTS[k]=z;for(let i=0;i<e.length-1;i++)c.push({a:e[i],b:e[i+1],r:[(k==='WX'?'WE':k)+i],t:0})}")
sub("const [a,al,b,bl]=ends[k],c=[];","const [a,al,b,bl]=ends[k],c=[];CUTS[k]=[];")
# 2. a train may enter a section that another one is still leaving (never one that the other train will stop in, never against it)
sub("const may=c=>c.r.every(r=>own[r]===t.id||!own[r]&&!(first[r]<c.n));","const bar={},shut=c=>{if(c.i<=z)return false;const s=Q[c.i]&&Q[c.i][0];if(!s||!CUTS[s].length)return false;if(bar[s]===undefined)bar[s]=trains.some(q=>q!==t&&q.on&&!q.crOn&&blkOf(s).some(r=>own[r]===q.id)&&(f=>f[f.length-1][0]===s||!q.path.concat(q.q).some(e=>e[0]===s&&e[1]===Q[c.i][1]))(fixed(q)));return bar[s]};const may=c=>c.r.every(r=>own[r]===t.id||!own[r]&&!(first[r]<c.n))&&(own[c.r[0]]===t.id||!shut(c));")
sub("const WR=['WT0','WT1','FE','WX0','JA','WE0','WE1'];","const WR=['WT0','WT1','FE','WX0','JA','WE0','WE1','WE2'];")
# 3. change from Phase 2 to 3 with any number of blocks
sub("body.some(b=>b.includes(pp+0)||b.includes('P2'))","body.some(b=>blkOf(pp).some(r=>b.includes(r))||b.includes('P2'))")
sub("at[k]=new Set([pick[k].to+0,pick[k].to+1])","at[k]=new Set([pick[k].to+0,pick[k].to+1,...blkOf(pick[k].to)])")
# 4. signals at the cuts, both ways
sub("const W=len.N1;for(const [s,a,b,c] of","for(const s in CUTS)CUTS[s].forEach((x,i)=>{const R=blkOf(s);for(const f of [true,false]){const o=f?x-5:x+5;sig.push({s,f,r:R[f?i+1:i],cut:1,o:f?o:len[s]-o,e:lamp(s,o,f,1,XT[s]?XT[s]:KIT.test(s)?'x2':OFF.test(s)?'x3':'',9)})}});const W=len.N1;for(const [s,a,b,c] of")
sub("let i=c.findIndex(c=>c.t&&!c.body&&c.r.includes(g.r));","if(g.cut){const i=c.findIndex(c=>!c.t&&!c.body&&c.r[0]===g.r);if(i<0||!c.slice(0,i+1).every(c=>c.body||pass(c)))return[i<0&&own[g.r]===v.id?1:0,false];let j=i+1;while(c[j]&&c[j].t)j++;return[c[j]&&c.slice(i+1,j+1).every(pass)?2:1,false]}let i=c.findIndex(c=>c.t&&!c.body&&c.r.includes(g.r));")
# 5. planner: a train that follows another one inside a section gets there only after the other has cleared each block
sub("tr.forEach((s,i)=>s.f=est(i,s));","for(let i=0;i<T.length;i++){const t=T[i],p=px[i];let dl=0;for(const g of p.g)for(const r of g.r)for(let j=0;j<T.length;j++)if(j!==i&&hx[j].has(r)&&!hx[i].has(r)){const e=px[j].rel.find(a=>a[1]===r),v=e?e[0]+tr[j].w0:px[j].T+tr[j].w0+10;dl=Math.max(dl,v-tr[i].w0-g.o)}if(dl>0){tr[i].rdy+=dl;tr[i].lost+=dl;for(const [o,r] of p.rel)if(who0[r]===i)av0[r]+=dl}}tr.forEach((s,i)=>s.f=est(i,s));")
sub("const tr=T.map((t,i)=>{const [s,d]=t.fix[t.fix.length-1],","const px=[],hx=T.map(t=>new Set(t.held.map(id)));const tr=T.map((t,i)=>{const [s,d]=t.fix[t.fix.length-1],")
sub("p=prof(t,t.fix,Math.min(t.h,x+e0),e0),w=(t.wait||0);","p=px[i]=prof(t,t.fix,Math.min(t.h,x+e0),e0),w=(t.wait||0);")
sub("for(const [o,r] of p.rel){av0[r]=o+w;who0[r]=i}","for(const [o,r] of p.rel)if(o+w>av0[r]){av0[r]=o+w;who0[r]=i}")
sub("const S={s,d,h:e0,rdy:p.T+w,","const S={s,d,h:e0,w0:w,rdy:p.T+w,")
# 6. KITT_FLIP: a standing beer train may leave the way it came (it backs up, as in the Windermere Turn). The planner tries both ways round and takes the better one
sub("let best=null,bc=INF,front=[root];","const roots=[root];T.forEach((t,i)=>{if(!t.flip)return;for(const N of [...roots]){const s=N.tr[i],t2=[...N.tr],S={...s,d:!s.d,h:K.len[s.s]-(s.h-t.len),stp:1};t2[i]=S;S.f=est(i,S)+(t.fw||0);roots.push({...N,tr:t2,f:N.f-s.f+S.f,flip:[...(N.flip||[]),i]})}});let best=null,bc=INF;for(const rt of roots){let front=[rt];")
sub("const seq=[];for(let N=best;N.up;N=N.up)seq.unshift(N.mv);return{seq,","const seq=[];let N0=best;for(;N0.up;N0=N0.up)seq.unshift(N0.mv);return{seq,flip:N0.flip||[],")
sub("let homeT=null,auto=true,","let FLIP=window.KITT_FLIP||0;const canFlip=t=>FLIP&&beer(t)&&!t.crOn&&!t.cr&&!t.turn&&!(t.sp>0)&&(FLIP>1||t.job)&&t.path.length===1&&SD.includes(t.path[0][0])&&t.h-t.L>=ends[t.path[0][0]][t.path[0][1]?1:3]&&t.h<=len[t.path[0][0]]-ends[t.path[0][0]][t.path[0][1]?3:1]&&Object.keys(own).every(r=>own[r]!==t.id||blkOf(t.path[0][0]).includes(r));const flipT=t=>{t.rev0=t.rev;endFor(t);t.dir=t.path[0][1];t.est=undefined;t.q=[]};let homeT=null,auto=true,")
sub("goals:G.get(t)||[],past:","goals:G.get(t)||[],flip:canFlip(t),fw:PAR.fw,past:")
sub("PAR={gap:0,","PAR={fw:3,gap:0,")
sub("I.far=(i,P,D)=>i===g&&D.join()===D0?Math.min(30,(d=>d===undefined?30:d)(toGo(T,g,z).get(keyOf(P)))):0}","const FD=new Set([D0]);if(FLIP)T.forEach((t,i)=>{if(canFlip(t))for(const k of [...FD]){const a=k.split(',').map(x=>x==='true');a[i]=!a[i];FD.add(a.join())}});const TV={};I.far=(i,P,D)=>{const k=D.join();return i===g&&FD.has(k)?Math.min(30,(d=>d===undefined?30:d)(toGo(k===D0?T:TV[k]=TV[k]||T.map((t,j)=>D[j]===t.dir?t:Object.assign(Object.create(t),{dir:D[j]})),g,z).get(keyOf(P)))):0}}")
sub("ok=adopt(T,R.seq,adj);","const fl=(R.flip||[]).map(i=>T[i]);fl.forEach(flipT);ok=adopt(T,R.seq,adj);if(!ok)fl.forEach(flipT);else if(fl.length){PS.flip=(PS.flip||0)+fl.length;fl.forEach(t=>t.nfl=(t.nfl||0)+1)}")
sub("const all=new Set;for(let dep=0;","const all=new Set;let b1=null,c1=INF;for(let dep=0;")
sub("const c=leaf(N);if(c<bc&&safe(N)){bc=c;best=N}}if(dep===I.depth||best&&sims>I.work)break;","const c=leaf(N);if(c<c1&&safe(N)){c1=c;b1=N}}if(dep===I.depth||b1&&sims>I.work)break;")
sub("if(r&&r.f<bc+1)C.push","if(r&&r.f<c1+1)C.push")
sub("front=nx.slice(0,I.beam)}","front=nx.slice(0,I.beam)}if(c1<bc){bc=c1;best=b1}}")
# 7. a wider search while an order is open (PAR.beamO, PAR.depthO; 0 = as before)
sub("work:PAR.work,beam:PAR.beam,","work:PAR.work,beam:hard||O&&PAR.beamO||PAR.beam,"); sub("depth:PAR.depth};","depth:O&&PAR.depthO||PAR.depth};"); sub("PAR={fw:3,","PAR={fw:3,beamO:0,depthO:0,beamE:0,per:0,")
sub("const RUN=Math.max(...T.filter","const sg=O+T.map(t=>t.job?t.id+t.job.n+'.'+t.job.st:'').join(),hard=O&&PAR.beamE&&sg!==sig0?PAR.beamE:0;sig0=sg;const RUN=Math.max(...T.filter")
sub("let homeT=null,auto=true,","let sig0='',homeT=null,auto=true,")
# 8. lap timer: while no order is open a long train leaves the Port at most once in PAR.per seconds; it waits there, out of the way
sub("long:t.L>60}}),","long:t.L>60,per:!O&&t.L>60?PAR.per:0,gz:t.gz?(t.gz-T0)/1000:0}}),")
sub("const S={s,d,h:e0,w0:w,","const S={gz:t.gz||0,s,d,h:e0,w0:w,")
sub("const A=put?put.av:null,","const gate=t.per&&(s.d?s.s==='NM'||s.s==='NS':s.s==='SM'||s.s==='SS')&&!m.w;if(gate&&s.gz>s.rdy){nb=s.gz;dl=Math.max(dl,nb-s.rdy+pen)}const A=put?put.av:null,")
sub("const S={s:m.to,d:m.d,h:G&&m.to===G.s","const S={gz:gate?Math.max(s.rdy,s.gz)+t.per:s.gz,s:m.to,d:m.d,h:G&&m.to===G.s")
sub("s=e[0];t.path.push(e);t.est=t.h;","s=e[0];t.path.push(e);if(PAR.per&&t.L>60&&(e[1]?s==='NB':s==='ARRS'))t.gz=T0+PAR.per*1000;t.est=t.h;")
sub(" let R=C.plan(I),ok=0;"," if(window.DBGI)window.DBGI(I,C,T);let R=C.plan(I),ok=0;")
# 9. idle speed of the long trains
sub("capOf=t=>t.job||orders()?TOP:20,","capOf=t=>t.job||orders()?TOP:t.L>60&&PAR.lcap||20,"); sub("PAR={fw:3,","PAR={fw:3,lcap:0,")
sub("const LINKS=()=>{","if(window.KITT_PAR)Object.assign(PAR,window.KITT_PAR);const LINKS=()=>{")
sub("window.kittTest={","window.kittTest={CUTS,blkOf,nR:()=>new Set(Object.values(chunks).flat().flatMap(c=>c.r)).size,")
io.open(D+'index_b.html','w',encoding='utf-8',newline='').write(h); print('ok',len(h))

# the two finished pages: settings l18, without and with the six extra blocks
B="window.KITT_PAR={beamO:60,depthO:16,beamE:200,per:1800,lcap:30};window.KITT_FLIP=1;"
for f,x in (('index_best.html',''),('index_best_6blocks.html','window.KITT_BLK={S1:2,ARRS:3,WW:2,WE:[27,54]};')):
    i=h.index('<body'); io.open(D+f,'w',encoding='utf-8',newline='').write(h[:i]+'<script>'+B+x+'</script>'+h[i:])
