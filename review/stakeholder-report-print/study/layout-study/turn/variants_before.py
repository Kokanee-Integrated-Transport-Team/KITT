"""variants.py: makes a layout variant from a dispatcher page of map-dispatch (or a later page of the same family).

  python variants.py <page.html> <out.html> [--gone WQ,WB,NS,SS,CR,NL] [--add S2] [--load A|Creston|both] [--unload b,c,d,n] [--phase 1|2|3]

or from Python:  patched(html)  -> page that reads window.KITT_VAR (patch once, use for every variant)
                 variant(html, var) -> page with one variant built in

Sidings that can be taken out:  WQ bypass at loading A (wellness room)   WB siding beside C (at the wye)
                                NS north siding, SS south siding (offices)
                                CR Creston siding, NL Nelson siding (kitchen; on the page only while that place is in use)
Siding that can be added:       S2 kitchen south siding, beside the Nelson Line south of the kitchen, long enough for a full FREIGHT-01 or PASS-01
Out of the layout means: standing place, turnouts, signals and drawing go; the turnout stretches on the main shrink to plain block joints.
A lift place whose siding is gone (Creston, Nelson) stays, on the main track.
Every anchor must be found; when the page has changed too much the script stops with the anchor's text."""
import io,sys,re,json
SIDINGS=['WQ','WB','NS','SS','CR','NL']; ADD=['S2']
# new kitchen south siding: outside of S1, 9 map units away (as other parallel tracks on this map are drawn), curve radius 20.2 units = 559 mm (22 in)
S2='M891.4 440 V458.6 A20.2 20.2 0 0 1 871.2 478.8 H616 C603 478.8 599 469.8 586 469.8'

def patched(h):
    N='\r\n' if '\r\n' in h else '\n'; own2=re.search(r"[,{]S2:'M",h) is not None   # own2: the page already has the kitchen south siding; then it is taken out where a layout does not have it
    def sub(a,b,n=1,opt=False):
        nonlocal h
        c=h.count(a)
        if opt and c==0: return 0
        assert (c>=1 if n==0 else c==n),('anchor found %d times, wanted %s'%(c,n or 'at least 1'),a[:140]); h=h.replace(a,b); return c
    def rsub(p,b,n=1):
        nonlocal h
        h,c=re.subn(p,(lambda m:b),h,flags=re.S); assert c==n,('pattern found %d times, wanted %d'%(c,n),p[:140])
    # ---- the variant and its geometry
    sub("const KIT=/^(N1|L[13]|E[12]|C[MR]|NW|NL|S1|","""const VAR=Object.assign({gone:[],add:[],load:''},window.KITT_VAR||{}),GONE={},MAINOF={WQ:'WT',WB:'WC',SS:'SM',NS:'NM',CR:'CM',NL:'NW'};VAR.gone.forEach(k=>GONE[k]=1);MAINOF.S2='S1';const HAS2=VAR.add.includes('S2')&&!P.S2;if(P.S2&&!VAR.add.includes('S2'))GONE.S2=1;if(HAS2)P.S2='%s';const ON2=!!P.S2&&!GONE.S2;
const KIT=/^(N1|L[13]|E[12]|C[MR]|NW|NL|S1|S2|"""%S2)
    # turnout stretches: a turnout that is not built leaves only a block joint of 2 units
    m=re.search(r"const ends=\{.*?\};",h,re.S); assert m
    h=h[:m.end()]+"""
{const E=(s,i,v)=>{if(ends[s])ends[s][i]=v};if(GONE.WQ){ends.WA=['JB',7,'FW',7];E('WT',1,2);E('WT',3,2);E('WX',1,2)}if(GONE.WB){E('WLOW',3,2);E('WC',1,2);E('WC',3,2);E('WJ',1,2)}if(GONE.SS){E('ARRS',3,2);E('SM',1,2);E('SM',3,2);E('UT',1,2)}if(GONE.NS){E('UT',3,2);E('NM',1,2);E('NM',3,2)}if(GONE.CR){E('E1',3,2);E('CM',1,2);E('CM',3,2)}if(GONE.NL){E('NW',1,2);E('NW',3,2)}if(GONE.S2)ends.S1=['JC',2,'TS',15];if(HAS2){ends.S2=['JC',36,'TS',27];ends.S1=['JC',28,'TS',27]}}"""+h[m.end():]
    # ---- drawing: what is not built is not shown
    rsub(r"(?<=\n)const mkT=\(","for(const k in GONE)for(const e of [el[k],tie[k],...chunks[k].flatMap(c=>[c.e,c.l])])if(e)e.style.display='none';if(HAS2){const g=mk('text',{x:735,y:490,'text-anchor':'end',style:'font-size:9.5px'},$('ties').parentNode);g.textContent='Kitchen south siding'}"+N+"for(const [k,c] of [['CR','.ga2'],['NL','.gne']])if(GONE[k])for(const e of document.querySelectorAll(c))e.style.display='none';"+N+"const mkT=(")
    # signals: the new siding has one at each end, S1 gets its second one
    sub("S1:'b',WQ:'b'","...(HAS2?{}:{S1:'b'}),WQ:'b'",opt=own2); h,c=re.subn(r"for\(const s of \[((?:'\w+',)*)'N1','N2','WE',",r"for(const s of [...(HAS2?['S2']:[]),\1'N1','N2','WE',",h); assert c==1,'list of signals'
    if own2: sub("sig.push({s,f,r,o:","if(!(GONE.S2&&s==='S1'&&k==='a'))sig.push({s,f,r,o:",opt=True)
    sub("const W=len.N1;for(const [s,a,b,c] of","for(let i=sig.length-1;i>=0;i--)if(GONE[sig[i].s]){sig[i].e.style.display='none';sig.splice(i,1)}const W=len.N1;for(const [s,a,b,c] of")
    sub("filter(k=>!/^(L3|CR|NL)$/.test(k)&&f(k))","filter(k=>!/^(L3|CR|NL)$/.test(k)&&!GONE[k]&&f(k))",opt=True); sub("q=Object.keys(P).filter(k=>!/^(CR|NL)$/.test(k))","q=Object.keys(P).filter(k=>!/^(CR|NL)$/.test(k)&&!GONE[k])",opt=True)
    # ---- the graph of standing places
    sub("function graph(){","""function graph(){graph0();if(HAS2){for(const a in LK)if(LK[a].S1)LK[a].S2=[...LK[a].S1.slice(0,-1),'S2'];LK.S2=Object.fromEntries(Object.entries(LK.S1).map(([b,g])=>[b,[...g]]))}for(const k in GONE){delete LK[k];for(const a in LK)delete LK[a][k]}SD=Object.keys(LK);RV={};for(const a of SD)for(const b in LK[a])(RV[b]=RV[b]||{})[a]=[...LK[a][b].slice(0,-1).reverse(),a]}
function graph0(){""")
    # the proof of safety for a beer train in the middle of the Creston turn: it runs against its own direction only for the short hop, so what must be safe is the place where the hop ends, in its own direction
    sub("function safeSet(T,Ds){","""function safeSet(T,Ds){const c=T.findIndex(t=>t.ct);if(c<0)return safeSet0(T,Ds);const E=[...Ds];E[c]=!E[c];const S=safeSet(T.map((t,i)=>i===c?Object.assign(Object.create(t),{ct:0}):t),E),G=Ds[c]?LN:LC,A=Ds[c]?LC:LN;return{size:S.size,has:k=>{const P=k.split(',');if(P[c]!==A)return P[c]===G&&S.has(k);if(P.includes(G))return false;P[c]=G;return S.has(P.join())},[Symbol.iterator]:()=>safeSet0(T,Ds)[Symbol.iterator]()}}
function safeSet0(T,Ds){""")
    # ---- the way through the turnouts for the block logic of Phases 1 and 2 and for distances
    m=re.search(r"function nxt\((?:E,t,plain)\)\{",h); assert m,'function nxt(E,t,plain){'
    h=h.replace(m.group(0),"""// a siding that is not built is never chosen; the kitchen south siding is taken while the main beside it is in use
function nxt(E,t,plain){if(!plain&&!mix&&t.lk&&t.lk[0]===E)return[t.lk[1],E[1]];const n=nxt0(E[0]==='S2'?['S1',E[1]]:E,t,plain),s=n[0];return GONE[s]?[MAINOF[s],n[1]]:ON2&&s==='S1'&&t.by2&&!plain?['S2',n[1]]:n}
function nxt0(E,t,plain){""",1)
    sub("if(!mix){const e=t.path[t.path.length-1][0]","if(!mix&&ON2&&!/^(NW|NL|E2|WLOW|ARRS)$/.test(t.path[t.path.length-1][0]))t.by2=busy(t,'S1');if(!mix){const e=t.path[t.path.length-1][0]")
    sub("if(p==='S1'&&t.dir!==false","if((p==='S1'||p==='S2')&&t.dir!==false",opt=own2 or "/^S[123]$/.test(p)" in h)
    # Phase 3: the planner chooses between C and the siding beside it, so C in use must not change the distances for orders to other places
    sub("(av('c')||t.byc)&&!plain","(av('c')&&!mix||t.byc)&&!plain")
    # ---- loading at A can be off
    sub("act={b:true,c:false,n:false,d:true,a2:false}","act={b:true,c:false,n:false,d:true,a2:false,a:true}")
    rsub(r"LPS=\(\)=>av\('a2'\)\?\['WT','CR'\]:\['WT'\],LX=w=>[^,]*?SA,","avA=()=>phase===1||act.a||!act.a2,LC=GONE.CR?'CM':'CR',LN=GONE.NL?'NW':'NL',LPS=()=>[...(avA()?['WT']:[]),...(av('a2')?[LC]:[])],LX=w=>w==='WT'?SA:w==='SM'?DX:len[w]/2,TWO=()=>LPS().length>1,CTON=()=>av('a2')&&av('n'),LPF=(t,to)=>t.ct||CTON()&&to==='n'?[LC]:LPS(),")
    sub("KP=()=>[av('a2'),","KP=()=>[avA(),av('a2'),"); sub("U={b:'WE',c:'WC',n:'NL',d:'SM'}","U={b:'WE',c:'WC',n:GONE.NL?'NW':'NL',d:'SM'}")
    sub("n:len.NL/2","n:len[U.n]/2",n=0)
    sub("Y&&J.lp==='CR'","Y&&J.lp!=='WT'"); sub("t.job.lp!=='CR'","t.job.lp==='WT'")
    sub("if(j.lp==='CR'&&!av('a2'))j.lp='WT'","if(j.lp&&!LPS().includes(j.lp))j.lp=LPS()[0]")
    sub("['a2','CR'],['b','WE'],['c','WC'],['n','NL']","['a2',LC],['b','WE'],['c','WC'],['n',U.n]"); sub("t.at===(s==='WT'||s==='CR'?0:2)","t.at===(s==='WT'||s===LC?0:2)")
    sub("v=k==='a'||av(k);","v=k==='a'?avA():av(k);"); sub("j.lp==='CR'&&(j.st||0)<2","j.lp===LC&&(j.st||0)<2"); sub("idle(t)==='CR'?TAG.a2","idle(t)!=='WT'?TAG.a2",n=0)
    # Phases 1 and 2: an idle beer train leaves its place when another train cannot get on, but not from the Creston siding, where it is in nobody's way
    sub("||jam(t))return''","||jam(t)&&!(t.path.length===1&&(t.path[0][0]===LC&&!GONE.CR||NLHOME()&&t.path[0][0]==='NL')))return''")
    # Phase 2 without the Creston siding: the beer train for Creston waits in the Nelson siding right beside it, not on the main
    sub("const L=t.cr?['WT']:LPS();","const L=t.cr?['WT']:LPS().map(w=>w===LC&&NLHOME()?'NL':w);"); sub("nl=()=>two&&to==='n'?'NL':'NW'","nl=()=>two&&to==='n'||ld==='NL'?'NL':'NW'")
    sub("const beer=t=>t.id[0]==='b',","const NLHOME=()=>!mix&&!!GONE.CR&&!GONE.NL&&av('n'),beer=t=>t.id[0]==='b',")
    # Phases 1 and 2: a beer train that stands by gives back the track ahead of it, so that the others can use the siding beside it (VAR.hold=1: as before)
    sub("if(!g.every(c=>free(c,t))||yl&&","if((!VAR.hold&&t.pkd&&!t.job||t.ctH)&&!(t.sp>0)||!g.every(c=>free(c,t))||yl&&")
    sub("q.job.st===0&&q.job.lp===w||q.st===w||","q.job.st===0&&q.job.lp===w||w===LC&&ctJob(q)||w==='NL'&&NLHOME()&&!!q.job&&q.job.to==='n'||q.st===w||")
    # an order goes to a beer train that can get there: without the south office siding a beer train that runs against both long trains never reaches D (exact: check/reach2.js). Nobody can: as before
    sub("const j=wait[0],B=trains.filter(t=>beer(t)&&t.on&&!t.job);let b=null;","const F=trains.filter(t=>beer(t)&&t.on&&!t.job);if(!F.length)return;const qi=wait.findIndex(j=>F.some(t=>reach(t,j.to)));if(qi<0&&trains.some(t=>beer(t)&&t.on&&t.job&&wait.some(j=>reach(t,j.to))))return;if(qi>0)wait.unshift(wait.splice(qi,1)[0]);const j=wait[0],B=qi<0?F:F.filter(t=>reach(t,j.to));let b=null;")
    sub("function give(){","const RM={};function reach(t,to){if(!mix||PAR.flip>0||CTON()&&to==='n')return true;const T=crew(),g=T.indexOf(t),D=T.map(x=>x.dir),S=g<0?null:safeSet(T,D),P0=T.map(x=>x.st),k0=P0.join();if(!S||!S.has(k0))return true;const L=LPF(t,to),key=KP()+T.map((x,i)=>x.id+D[i]).join()+g+to+L+'|'+k0;if(RM[key]!==undefined)return RM[key];const M=toGo(T,g,U[to]);if(!M.has(k0))return RM[key]=false;const seen=new Set([k0]),Q=[P0];for(let q=0;q<Q.length;q++){const P=Q[q];if(L.includes(P[g]))return RM[key]=true;for(let i=0;i<T.length;i++)for(const m of hops(T[i],P[i],D[i]))if(!m.w&&okMove(P,i,m)){const N=[...P];N[i]=m.to;const n=keyOf(N);if(!seen.has(n)&&M.has(n)){seen.add(n);Q.push(N)}}}return RM[key]=false}\nfunction give(){")
    # distances for choosing the train: with the Creston turn, Creston and Nelson are next to each other
    rsub(r"const trip=\(t,w,to\)=>\{.*?return d\};","""const trip=(t,w,to)=>{const c={job:{st:0,lp:w,to},opt:new Set,loop:'kitchen'},sh=(len[LC]+len[LN])/2+len.E2;let e=t.path[t.path.length-1],d=len[e[0]]-t.h;if(e[0]===w&&t.h<=(e[1]?LX(w):len[w]-LX(w))+t.L/2+.1)d=0;else if(w===LC&&CTON()&&e[0]===LN&&!(t.sp>0))d=sh;else for(let i=0;i<30;i++){e=nxt(e,c);if(e[0]===w)break;d+=len[e[0]]}if(w===LC&&to==='n')return d+sh;c.job.st=2;e=[w,e[1]];for(let i=0;i<30;i++){e=nxt(e,c);if(e[0]===U[to])break;d+=len[e[0]]}return d};""")
    sub("j.lp=t.cr?'WT':LPS().map(","j.lp=t.cr?'WT':LPF(t,j.to).map("); rsub(r"for\(const w of LPS\(\)\)\{const d=trip\(","for(const w of LPF(t,j.to)){const d=trip(")
    # ---- standing by. A loading place whose siding is not built lies on the main: in Phase 3 the train that waits for an order stands beside it, not on it
    sub("if(mix&&homeT)return t===homeT?L.find(w=>t.path.some(e=>e[0]===w))||L[0]:'';","if(mix){const w=homeOf(t);return w&&SBY(w)===w?w:''}",opt=True) or sub("return L.find(w=>t.path","if(mix){const w=homeOf(t);return w&&SBY(w)===w?w:''}return L.find(w=>t.path")
    sub("function control(){","""const SBY=w=>w==='WT'&&GONE.WQ?'N2':w===LC&&GONE.CR?(av('n')&&!GONE.NL?'NL':'N2'):w;const TWOH=()=>TWO()&&SBY(LC)!==SBY('WT');let home2=null;
const ctJob=t=>!!t&&t.on&&!!t.job&&CTON()&&t.job.to==='n'&&t.job.lp===LC&&SBY(LC)===LC;
const homeOf=t=>t===home2&&TWOH()?LC:t===homeT?LPS()[0]:'';
// the Creston turn. Loading at Creston, unloading at Nelson right beside it: no lap. A beer train that stands at either place may leave it the way it came; the short hop between the two is an ordinary movement for the planner and for the block logic
const wantCR=t=>{if(!CTON()||t.cr||t.free||t.turn||tour)return false;if(t.job)return t.job.st===0&&t.job.lp===LC;if(SBY(LC)!==LC)return false;if(trains.some(q=>q!==t&&q.on&&beer(q)&&(q.path.some(e=>e[0]===LC)||q.job&&q.job.st===0&&q.job.lp===LC||q.st===LC)))return false;if(!mix)return idle(t)===LC||!idle(t)&&!TWO();return TWOH()?!home2||home2===t||!!home2.job:!homeT||homeT===t||!!homeT.job};
const ctWay=t=>[LC,'E2',LN].flatMap(k=>chunks[k]).flatMap(c=>c.r).filter(r=>!/^(K1|K4|JC)$/.test(r)||own[r]===t.id),ctBlk=t=>ctWay(t).map(r=>own[r]).filter(o=>o&&o!==t.id);
// Phases 1 and 2: a beer train that is about to make the short hop sets the track for it aside, piece by piece, as soon as no other train still needs it. Otherwise the next train takes it 100 s before it gets there, and the beer goes the long way. Never takes back what another train holds
function ctRes(t){t.rw=null;const j=t.job,ok=!mix&&CTON()&&beer(t)&&j&&j.to==='n'&&j.lp===LC&&j.st<3&&!(j.st===2&&t.ct)&&!t.cr&&!t.crOn&&!t.turn&&(t.path.length===1&&t.path[0][0]===LC&&!(j.st===2&&t.sp>0)||t.ct&&j.st===0&&t.path.some(e=>e[0]===LC));if(!ok){t.rs=null;t.rT=0;return}t.rT=t.rT||T0;if(T0-t.rT>3e5){t.rs=null;return}
 const W=ctWay(t);for(const id of new Set(ctBlk(t))){const q=trains.find(q=>q.id===id);if(q&&ahead(q,600).some(c=>!c.body&&c.r.some(r=>W.includes(r))))return}t.rw=new Set(W);t.rs=t.rs||new Set;for(const r of W)if(!own[r]||own[r]===t.id){own[r]=t.id;t.rs.add(r)}}
const ctPass=r=>{const x=trains.find(x=>x.rw&&x.rw.has(r));if(x){own[r]=x.id;x.rs.add(r)}};
function ctFlip(t){if(T0-(t.fT||-1e9)<2000)return false;if(!mix&&ctBlk(t).length)return false;t.fT=T0;const e=t.path[0],B=new Set(ahead(t,1e9).filter(c=>c.body).flatMap(c=>c.r));if(t.path.length>1||t.sp>0)return false;const more=Object.keys(own).filter(r=>own[r]===t.id&&!B.has(r));more.forEach(r=>delete own[r]);const o={path:t.path,h:t.h,q:t.q,rev:t.rev,dir:t.dir,st:t.st,est:t.est,lk:t.lk,sp:t.sp,ct:t.ct,esc:t.esc};
 endFor(t);t.dir=t.path[0][1];t.q=[];t.lk=null;t.sp=0;t.est=t.h;t.ct=t.ct?0:1;let ok=[...new Set(ahead(t,1e9).filter(c=>c.body).flatMap(c=>c.r))].every(r=>B.has(r));if(ok&&mix){t.st=e[0];force=1;ok=dispatch();force=0;if(!ok)ok=!!adopt(crew(),[],coreOf().adj);if(window.CTLOG&&!ok)CTLOG.push(crew().map(x=>x.id+(x.dir?'>':'<')+x.path.map(e=>e[0]).join('/')+'~'+x.q.map(e=>e[0]).join('/')).join(' | '))}if(!ok){Object.assign(t,o);more.forEach(r=>{if(!own[r])own[r]=t.id});return false}if(!mix){ctWay(t).forEach(r=>{if(!own[r])own[r]=t.id})}t.ctn=(t.ctn||0)+1;t.ctH=0;dirty=1;return true}
// another train is just passing between the two places: a short stop is better than the long way round
const ctHold=t=>{if(mix)return 0;const B=ctBlk(t).map(o=>trains.find(q=>q.id===o));if(!B.length||B.some(q=>q&&q.stall>25000)||t.hT&&T0-t.hT>2.4e5)return 0;t.hT=t.hT||T0;return 1};
function creston(t){t.ctH=0;if(!mix)ctRes(t);else t.rw=t.rs=null;if(!beer(t)||!CTON()||t.sp>0||t.crOn||t.cr||t.turn||!t.path.length)return;const e=t.path[t.path.length-1],s=e[0],j=t.job;if(s!==LC&&s!==LN)return;
 if(s===LC){const n=j&&j.to==='n'&&j.lp===LC;if(n?!e[1]:t.ct){if(!mix&&n&&j.st<2&&!(GONE.NL&&!ctBlk(t).length)){t.ctH=1;return}if(!ctFlip(t))t.ctH=ctHold(t)}else t.hT=0;return}
 if(j&&j.st>1||t.wait>0)return;const free0=chunks[LC].every(c=>c.r.every(r=>!own[r]||own[r]===t.id)),w=wantCR(t)&&(free0||t.ct);if(w&&e[1]){if(!ctFlip(t)){if(!GONE.NL)t.ctH=ctHold(t)}else if(mix&&!j){if(TWOH()){home2=t;if(homeT===t)homeT=null}else homeT=t}}else if(t.ct&&(!w||!free0&&t.stall>20000))ctFlip(t)}
function control(){""")
    sub("function step(t,dt){","function step(t,dt){creston(t);"); sub("const yl=yields(t);","const yl=yields(t)||t.ctH;")
    sub("made++;last1=T0-t.job.t0;t.job=null;if(wait.length)give()}","made++;last1=T0-t.job.t0;t.job=null;if(wait.length)give();t.hT=0;t.fT=-1e9;creston(t)}"); sub("if(t.job&&t.job.st===1)t.job.st=2;","if(t.job&&t.job.st===1){t.job.st=2;t.hT=0;t.fT=-1e9;creston(t)}")
    sub("for(const r in own)if(own[r]===t.id&&!keep.has(r))delete own[r];","for(const r in own)if(own[r]===t.id&&!keep.has(r)&&!(t.rs&&t.rs.has(r))){delete own[r];ctPass(r)}")
    sub(" D=Math.max(0,D);const w="," D=t.ctH?0:Math.max(0,D);const w=")   # hold = stand still, not creep
    sub("jam=t=>!mix&&trains.some(q=>q!==t&&q.on&&q.stall>60000&&(","jam=t=>!mix&&trains.some(q=>q!==t&&q.on&&q.stall>60000&&!q.ctH&&(")   # a planned short hold is not a jam
    sub("if(q===t||!q.on||q.crOn||!(q.stall>(q.job?8000:180000))","if(q===t||!q.on||q.crOn||q.ctH||!(q.stall>(q.job?8000:180000))"); sub("if(!b.on||!b.job||b.job.st>2||b.stall>15000","if(!b.on||!b.job||b.rT||b.job.st>2||b.stall>15000")   # nobody gives way to a train that only waits for the short hop: it does not come their way
    sub("function put(t){","function put(t){t.rs=t.rw=null;t.rT=0;t.ct=0;t.ctH=0;t.fT=-1e9;")
    # ---- the planner's goals
    rsub(r"homeT=B\.filter\((?=\w+\)\.sort)","homeT=B.filter(t=>t!==home2).filter("); sub("trip(a,'WT','b')-trip(b,'WT','b')","trip(a,LPS()[0],'b')-trip(b,LPS()[0],'b')",n=0); sub("(a,'WT','d')-trip(b,'WT','d')","(a,LPS()[0],'d')-trip(b,LPS()[0],'d')",opt=True)
    sub("if(!homeT||!can(homeT))homeT=","if(!homeT||!can(homeT)&&!(!TWOH()&&ctJob(homeT)))homeT=",opt=True) or sub("if(!homeT||!Can(homeT))homeT=","if(!homeT||!Can(homeT)&&!(!TWOH()&&ctJob(homeT)))homeT=")
    sub("let home=homeT;","const notP=t=>typeof portT==='undefined'||t!==portT;if(!TWOH())home2=null;else if(!home2||!can(home2)&&!ctJob(home2)||home2===homeT||!notP(home2))home2=B.filter(t=>can(t)&&t!==homeT&&notP(t))[0]||null;const hp=(t,to)=>{const w=to==='n'&&CTON()||!TWO()&&!avA()?LC:LPS()[0];return[w,LX(w)]};let home=homeT;")
    sub("goal(t,'WT',SA,45,.6)","goal(t,...hp(t,w.to),45,.6)"); sub("goal(t,'WT',SA,0,.1)","goal(t,...(w=>[SBY(w),SBY(w)===w?LX(w):len[SBY(w)]-20])(hp(t)[0]),0,.1)")
    m=re.search(r"const w=idle\(t\);((?:(?!G\.set\().)*?)G\.set\(t,w&&(!rm&&)?\(t===home((?:\|\|t===\w+)*)\|\|!PAR\.laps\)\?\[goal\(t,w,LX\(w\),([^\[\]]*?),\.25\)\]:\[\]\)",h,re.S); assert m,'goal of the train that stands by'
    pre,rm,oth,dw=m.group(1),m.group(2) or '',m.group(3),m.group(4)
    h=h.replace(m.group(0),"const w=idle(t),b=homeOf(t);"+pre+"G.set(t,b&&"+rm+"SBY(b)!==b?[{s:SBY(b),at:{true:len[SBY(b)]-ends[SBY(b)][3]-10,false:len[SBY(b)]-ends[SBY(b)][1]-10},dw:0,w:.25}]:w&&"+rm+"(t===home||t===home2"+oth+"||!PAR.laps)?[goal(t,w,LX(w),"+dw+",.25)]:[])")
    # the way to Nelson is planned only when the train stands the right way round for it
    sub("if(j.st<3)g.push(goal(t,U[j.to],","if(j.st<3&&!(j.st===0&&j.lp===LC&&j.to==='n'&&t.dir===false))g.push(goal(t,U[j.to],")
    sub("G.set(t,g)}","if(j.st===0&&g.length===1)g[0].w=1+Math.min(5,(T0-j.t0)/3e5);G.set(t,g)}")
    sub("lap:t!==home&&","lap:t!==home&&t!==home2&&",opt=True) or sub("lap:(t!==home&&","lap:(t!==home&&t!==home2&&")
    sub("w:{N1:90,NW:90,NL:90,CM:90,CR:90,S1:90,","w:{N1:90,NW:90,NL:90,CM:90,CR:90,S1:90,S2:90,"); sub("w:['N1','CM','CR','NW','NL','S1',","w:['N1','CM','CR','NW','NL','S1','S2',")
    m=re.search(r"if\(t\.L>30&&!t\.opt\.has\('south'\)\)\{av\.SM=[^;]+;av\.SS=0[^{}]*\}",h); assert m,'avoid list of the long trains'
    sub(m.group(0),m.group(0)+"if(ON2&&!av.S2)av.S2=9;for(const g in GONE)if(/^[SN]S$/.test(g))av[MAINOF[g]]=0;")
    sub("S1:'on the Nelson Line by the kitchen',","S1:'on the Nelson Line by the kitchen',S2:'in the kitchen south siding',")
    h,c=re.subn(r"\['NM','NS','SM','SS','S1'((?:,'\w+')*)\]:SD",r"['NM','NS','SM','SS','S1',...(HAS2?['S2']:[])\1]:SD",h); assert c==1,'list of places for a new long train'

    # ---- what the tests need
    sub("window.kittTest={","window.kittTest={reach,ctBlk,P,el,ends,VAR,GONE,HAS2,sigs:sig,LK:()=>LK,LC,LN,LPS,CTON,TWO,trip,idleOf:t=>idle(t),homes:()=>[homeT&&homeT.id,home2&&home2.id],busyT:t=>!!(t.crOn),setSeed:s=>{Math.random=(a=>()=>{a=a*16807%2147483647;return a/2147483647})(s*7919%2147483646+1)},calm:()=>{CORE={};planT=zoneT=fixT=-1e9;fixMsg='';dirty=1;lostT=force=0;wait=[];homeT=home2=null;trains.forEach(t=>{t.job=null;t.at=-1;t.wait=0;t.cr=false;t.free=false;t.ct=0;t.fT=-1e9;t.lk=null;t.rs=t.rw=null;t.rT=0;t.esc=0;t.by2=0;t.run=0;t.say=null;t.vc=1;t.dev=0;t.jT=t.hT=undefined;t.ctH=0;t.go2='';t.eta=0;t.off=null;t.byp=t.byc=false;t.holdBy='';t.vf=undefined});mark()},safeNow:()=>{const T=crew();return safeSet(T,T.map(x=>x.dir)).has(T.map(x=>x.st).join())},wins:()=>T0,")
    return h

def variant(h,var):
    q=patched(h); i=q.index('<script>'); u=var.get('unload')
    js='window.KITT_VAR=%s;'%json.dumps(var)
    q=q[:i]+'<script>'+js+'</script>\n'+q[i:]
    act={'a':var.get('load','A')!='Creston','a2':var.get('load','A')!='A',**({k:k in u for k in 'bcdn'} if u else {})}
    boot="<script>addEventListener('load',()=>{const K=kittTest,A=%s,p=%s;if(p>1)K.setPhase(p);Object.assign(K.act,A);K.graph();K.show()})</script>"%(json.dumps(act),int(var.get('phase',3)))
    return q.replace('</body>',boot+'</body>')

if __name__=='__main__':
    a=sys.argv[1:]
    if len(a)<2: print(__doc__); sys.exit()
    o={a[i][2:]:a[i+1] for i in range(2,len(a),2)}; L=lambda k:[x for x in o.get(k,'').split(',') if x]
    bad=[x for x in L('gone') if x not in SIDINGS]+[x for x in L('add') if x not in ADD]; assert not bad,bad
    v={'gone':L('gone'),'add':L('add'),'load':o.get('load','A'),'unload':L('unload'),'phase':o.get('phase','3')}
    s=io.open(a[0],encoding='utf-8',newline='').read(); io.open(a[1],'w',encoding='utf-8',newline='').write(variant(s,v)); print('ok',a[1],v)
