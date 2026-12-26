"""switches.py: settings the page does not have, added to the extracted logic as switches. window.OPT = {
 mode:  ''        the page's dispatcher
        'set'     set routes: every train keeps its line; no plan, no look ahead in time; the page's older step-by-step logic (control) decides
        'random'  random routes: a train without a task draws its way at every turnout; loaded beer trains head for their place (control); no-jam proof on
        'random0' random routes with block safety alone, without the no-jam proof (Phase 3)
 load:  seconds to load (30), unload: seconds to unload (30)
 beers: number of beer trains (1, 2, 3; 3 only in Phase 3, one only in Phase 1)
 aa:    second loading elevator at A, on the bypass (WQ), same fridge
 can:   'all' = every beer train that stands by at loading holds a loaded can (all phases); otherwise PAR.pre rules (page: one loaded can waits at D)
 preCR: a can may be loaded ahead at Creston too (the page loads ahead only at A)
 fix:   1 = cure for a fault of the page's planner: its list of states already seen left out which train has loaded or delivered, so good plans were thrown away as doubles
 queue: how many orders may wait (page: 5) }
With OPT empty every replaced text gives the same result as before (self-test: proof_node.js)."""
import re
def add(c,show=''):
    def sub(a,b,n=1):
        nonlocal c
        k=c.count(a); assert k==n,('found %d, wanted %d'%(k,n),a[:160]); c=c.replace(a,b)
    # settings at the top; pure tables may be shared between runs of the same set-up (SH)
    sub("const VAR=Object.assign({gone:[]","const OPT=window.OPT||{},MODE=OPT.mode||'',SH=window.SH||{},RND=/^random/.test(MODE),AA=!!OPT.aa&&!(window.KITT_VAR&&window.KITT_VAR.gone||[]).includes('WQ'),isA=w=>w==='WT'||w==='WQ';const VAR=Object.assign({gone:[]")
    sub("const SC={},","const SC=SH.SC||(SH.SC={}),"); sub("U[j.to]},DM={};","U[j.to]},DM=SH.DM||(SH.DM={});")
    # stop times
    sub("DWELL=30000,VL={}","DWELL=30000,DWL=(OPT.load||30)*1000,DWU=(OPT.unload||30)*1000,VL={}")
    sub("LX(j.lp),DWELL/1000,0)","LX(j.lp),DWL/1000,0)"); sub("UX(j.to),DWELL/1000,","UX(j.to),DWU/1000,"); sub("goal(t,...hp(t,w.to),DWELL/1000,.6)","goal(t,...hp(t,w.to),DWL/1000,.6)")
    sub("(b.job.st===0&&i>i1?DWELL/1000:0)","(b.job.st===0&&i>i1?DWL/1000:0)"); sub("(i===i2?DWELL/1000:0)","(i===i2?DWU/1000:0)"); sub("t.wait=j?DWELL:20000","t.wait=j?k===0?DWL:DWU:20000")
    # cans loaded ahead
    sub("(PAR.pre===1||PAR.pre===2&&!portT)&&w==='WT'&&!t.can?DWELL/1000:0","(OPT.can==='all'||PAR.pre===1||PAR.pre===2&&!portT)&&(w==='WT'||(OPT.preCR||OPT.can==='all')&&LPS().includes(w))&&!t.can?DWL/1000:0")
    sub("if((PAR.pre===1||PAR.pre===2&&!portT)&&mix&&av('d')&&s==='WT'&&!t.can&&!t.ld&&!t.cr){t.ld=1;t.at=0;t.wait=DWELL;dirty=1}","if((OPT.can==='all'||(PAR.pre===1||PAR.pre===2&&!portT)&&mix&&av('d'))&&(s==='WT'||(OPT.preCR||OPT.can==='all')&&LPS().includes(s))&&!t.can&&!t.ld&&(!t.cr||opp&&OPT.can==='all')){t.ld=1;t.at=0;t.wait=DWL;dirty=1}")
    # a train that holds a can already goes straight to the place: its distance counts from where it stands
    sub("const d=trip(t,w,j.to)+(claim(t,w)?400:0)","const d=t.can&&(MODE||OPT.can==='all')?tripU(t,j.to):trip(t,w,j.to)+(claim(t,w)?400:0)")
    sub("const assign=(t,j)=>","const tripU=(t,to)=>{const c={job:{st:2,lp:LPS()[0],to},opt:new Set,loop:'kitchen'};let e=t.path[t.path.length-1],d=len[e[0]]-t.h;if(e[0]===U[to]&&t.h<=(e[1]?UX(to):len[e[0]]-UX(to))+t.L/2+.1)return 0;for(let i=0;i<30;i++){e=nxt(e,c);if(e[0]===U[to])break;d+=len[e[0]]}return d};\nconst assign=(t,j)=>")
    # second loading elevator at A, on the bypass
    sub("LPS=()=>[...(avA()?['WT']:[]),","LPS=()=>[...(avA()?AA?['WT','WQ']:['WT']:[]),"); sub("TWOH=()=>TWO()&&","TWOH=()=>TWO()&&av('a2')&&avA()&&")
    sub("ld==='WT'&&!Y||two&&to==='b'&&!(Y&&J.lp!=='WT'):ld==='WT'||lw)","isA(ld)&&!Y||two&&to==='b'&&!(Y&&!isA(J.lp)):isA(ld)||lw||RND&&t.dS===1)"); sub("&&t.job.lp==='WT':t.loop","&&isA(t.job.lp):t.loop"); sub("const queue=t=>beer(t)&&","const queue=t=>!RND&&beer(t)&&"); sub("i=ld==='WT'||b||queue(t)","i=isA(ld)||b||queue(t)"); sub("return!(ld==='WT'||J&&","return!(isA(ld)||J&&")
    sub("if(s==='WQ')c+=a.A==='WT'?4:1;","if(s==='WQ')c+=a.A==='WT'?4:a.A==='WQ'?0:1;if(s==='WT'&&a.A==='WQ')c+=4;")
    sub("const c={job:{st:0,lp:w,to},opt:new Set,loop:'kitchen'},sh=","const c={job:{st:0,lp:w,to},opt:new Set,loop:'kitchen',byp:w==='WQ'},sh=")
    # Phases 1 and 2: which track in the passing places
    sub("t.byp=lpOf(t)!=='WT'&&busy(t,'WT');if(e!=='WLOW'&&e!=='WJ')t.byc=busy(t,'WC')","t.byp=lpOf(t)==='WQ'||lpOf(t)!=='WT'&&(MODE==='set'?true:RND?draw2(t,'A',e):busy(t,'WT'));if(e!=='WLOW'&&e!=='WJ')t.byc=MODE==='set'?!beer(t):RND&&!t.job?draw2(t,'C',e):busy(t,'WC');if(RND){const R=!t.job&&beer(t)&&!idle(t);if(!R)t.dS=0;else if(e!=='WE'&&e!=='WW')t.dS=draw2(t,'S',e)?1:0}")
    sub("const yl=yields(t)||t.ctH;","const yl=(MODE?0:yields(t))||t.ctH;")
    sub("function control(){","""// random routes, Phases 1 and 2: one draw for each pass of a turnout, kept until the train has passed it
function draw2(t,k,e){const D=t.d2=t.d2||{},z=k==='A'?/^W[TQ]$/.test(e):k==='C'?/^W[CB]$/.test(e):/^(N[12X]|E1|L[12]|TC|CO)$/.test(e);if(z){if(!D[k+'z']){D[k+'z']=1;D[k]=undefined}}else D[k+'z']=0;if(D[k]===undefined)D[k]=Math.random()<.5;return D[k]}
// random routes, Phase 3: a train without a task draws its way turnout by turnout as far as the next place it fits in; drawn once, drawn again only after 30 s without getting it
const roams=t=>RND&&!goalOf(t)&&!idle(t)&&!t.job;
function drawn(t){const k=t.st+t.dir;if(!t.dr||t.dr.k!==k||T0-t.dr.t>30000){let H=hops(t,t.st,t.dir).filter(m=>!m.w),i=0;while(H.length>1){const S=[...new Set(H.map(m=>m.g[i]?m.g[i][0]:''))];if(S.length>1){const s=S[Math.floor(Math.random()*S.length)];H=H.filter(m=>(m.g[i]?m.g[i][0]:'')===s)}if(++i>40)break}t.dr={k,t:T0,m:H[0]};GD++}return t.dr.m?[t.dr.m]:[]}let GD=0;
const opts=(t,f)=>roams(t)?drawn(t):f();
function control0(){for(const t of crew().filter(t=>!t.q.length&&!(t.wait>0)&&room(t)-headAt(t)<200&&(p=>p<0||t.h>p+.05)(halt(t,t.path[t.path.length-1]))).sort(first1)){const m=roams(t)?drawn(t)[0]:hops(t,t.st,t.dir).filter(m=>!m.w).sort((a,b)=>cost(t,a)-cost(t,b))[0];if(m){if(goalOf(t)){const z=goalOf(t),h=hops(t,t.st,t.dir).filter(m=>m.to===z||cost(t,m)<3).sort((a,b)=>(a.to===z?-1:0)-(b.to===z?-1:0)||cost(t,a)-cost(t,b))[0];grant(t,h||m)}else grant(t,m)}}}
function control(){""")
    sub("for(const m of hops(t,t.st,t.dir).filter(m=>!m.w&&cost(t,m)<(t.stall>30000&&!t.job?9:3)).sort((a,b)=>cost(t,a)-cost(t,b)))if(okMove","for(const m of opts(t,()=>hops(t,t.st,t.dir).filter(m=>!m.w&&cost(t,m)<(t.stall>30000&&!t.job?9:3)).sort((a,b)=>cost(t,a)-cost(t,b))))if(okMove")
    sub("for(const m of hops(t,t.st,t.dir).filter(m=>!m.w&&cost(t,m)<(t.stall>30000&&!t.job?9:3)).sort((a,b)=>cost(t,a)-cost(t,b)))if(good","for(const m of opts(t,()=>hops(t,t.st,t.dir).filter(m=>!m.w&&cost(t,m)<(t.stall>30000&&!t.job?9:3)).sort((a,b)=>cost(t,a)-cost(t,b))))if(good")
    sub("function traffic(){","function traffic(){if(MODE){if(dirty&&T0-planT>1500||T0-planT>20000){planT=T0;dirty=0;goalsOf(crew())}return MODE==='random0'?control0():control()}")
    sub("const may=c=>c.r.every(r=>own[r]===t.id||!own[r]&&!(first[r]<c.n));","const may=c=>c.r.every(r=>own[r]===t.id||!own[r]&&(MODE==='random0'||!(first[r]<c.n)));")
    # set routes: a long train never leaves its line
    sub("for(const n of sucs(c,e)){if(","for(const n of sucs(c,e)){if(MODE==='set'&&t.L>60&&(NV[t.loop].includes(n.b)||(ONTB||ONCO)&&/^W[TQ]$/.test(n.b))||")
    sub("o:j?D:t.loop==='whole'&&!queue(t)","o:j?D:(t.loop==='whole'||!!MODE&&ld==='SM')&&!queue(t)")
    # without the dispatcher nobody plans for the others when a train is put on the track or turns back at Creston
    sub("t.on=true;force=1;const ok=dispatch();","t.on=true;force=1;const ok=MODE?!!adopt(crew(),[],coreOf().adj):dispatch();"); sub("force=1;ok=dispatch();force=0;if(!ok)ok=!!adopt","force=1;ok=MODE?false:dispatch();force=0;if(!ok)ok=!!adopt")
    sub("depth:PAR.depth};","depth:PAR.depth,fix:OPT.fix};")
    # number of beer trains, length of the queue
    sub("function power(t,on){","function power(t,on){if(on&&OPT.beers&&t.id[0]==='b'&&+t.id[1]>OPT.beers)return;"); sub("if(wait.length>4)return","if(wait.length>(OPT.queue||4))return")
    sub("window.kittTest={","window.kittTest={OPT,no:()=>no,waiting:()=>wait.map(j=>j.n),DWL,DWU,orders,Can:()=>trains.filter(t=>t.can).map(t=>t.id),draws:()=>GD,berthOf:t=>berthOf(t),")
    # ---- faster, same answers (proof_node.js: result by result)
    sub("{av:Float64Array.from(N.av),who:Int8Array.from(N.who)}","{av:N.av.slice(),who:N.who.slice()}")
    sub("let dl=0;for(let q=0;q<p.g.length;q++){const g=p.g[q];let need=-INF;for(const r of g.r){let v=N.av[r];for(let j=0;","let dl=0;for(let q=0;q<p.g.length;q++){const g=p.g[q];let need=-INF;for(const r of g.r){let v=N.av[r];if(r<31?OL&1<<r:OH&1<<r-31)for(let j=0;")
    sub("let b=INF,b0=INF;const lk=","let b=INF,b0=INF,OL=0,OH=0;for(let j=0;j<T.length;j++)if(j!==i){OL|=N.tr[j].hl;OH|=N.tr[j].hh}const lk=")
    sub("const first={};for(const q of trains)if(q!==t&&q.on&&!q.crOn){const A=ahead(q,1e9);if(!A.F){const m=new Map;for(const c of A)for(const r of c.r)if(!(m.get(r)<=c.n))m.set(r,c.n);A.F=[...m]}for(const [r,n] of A.F)if(!(first[r]<=n))first[r]=n}","const before=(r,n)=>{for(const q of trains)if(q!==t&&q.on&&!q.crOn){const A=ahead(q,1e9);let m=A.M;if(!m){m=A.M=new Map;for(const c of A)for(const r of c.r)if(!(m.get(r)<=c.n))m.set(r,c.n)}if(m.get(r)<n)return true}return false};")
    sub("!own[r]&&(MODE==='random0'||!(first[r]<c.n))","!own[r]&&(MODE==='random0'||!before(r,c.n))")
    sub("for(let q=0;q<n;q++){const p=Math.min(cv.length-1,Math.round((h0-i0)/st)+q);let u=1;for(let w=Math.max(0,p-W);w<=p;w++)if(cv[w][0]<u)u=cv[w][0];","let mi=-1,u=1,pp=-1;for(let q=0;q<n;q++){const p=Math.min(cv.length-1,Math.round((h0-i0)/st)+q),lo=Math.max(0,p-W);let w=pp+1;if(pp<0||mi>=0&&mi<lo){mi=-1;u=1;w=lo}for(;w<=p;w++){const v=cv[w][0];if(v<1&&v<=u){u=v;mi=w}}pp=p;")
    sub("I.far=(i,P,D)=>i===g&&D.join()===D0?Math.min(30,(d=>d===undefined?30:d)(toGo(T,g,z).get(keyOf(P)))):0","let M1=null;I.far=(i,P,D)=>i===g&&D.join()===D0?Math.min(30,(d=>d===undefined?30:d)((M1||(M1=toGo(T,g,z))).get(keyOf(P)))):0")
    if show!='next':   # map-next has its own cure in its key
        sub("const y=N.tr.map((s,j)=>j===i?m.to+m.d:s.s+s.d).join()+Math.round(N.tr[i].rdy/4);","let y=0;const yt=Math.round(N.tr[i].rdy/4);if(I.fix){y=N.tr.map((s,j)=>(j===i?m.to+m.d:s.s+s.d)+s.gi).join()+yt}else if(yt>=0&&yt<32768&&T.length<6&&SX.size<56){for(let j=0;j<T.length;j++){const s=N.tr[j];y=y*128+(j===i?num(SX,m.to)*2+(m.d?1:0):num(SX,s.s)*2+(s.d?1:0))}y=y*32768+yt}else y=N.tr.map((s,j)=>j===i?m.to+m.d:s.s+s.d).join()+yt;")
    m=re.search(r"KP=\(\)=>(\[[^;]*?crA\(\)\])\.join\(\);",c); assert m,'KP'
    sub(m.group(0),"KPC=new Map,KP=()=>{const k=phase*64+(avA()?1:0)+(av('a2')?2:0)+(av('n')?4:0)+(act.c?8:0)+(crA()?16:0)+(typeof LTURN==='number'&&LTURN?32:0);let v=KPC.get(k);if(v===undefined)KPC.set(k,v="+m.group(1)+".join());return v};")
    return c
