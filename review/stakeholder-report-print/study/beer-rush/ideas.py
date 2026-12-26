"""ideas.py: the attacker's own ideas, applied by build.py after beer_cars.py. All off by default (then the runs are the same as before). In window.OPT:
 dest  'long'  in a rush (more orders waiting than a train has cars) the place with the most driving left goes first | 'split' a train takes the place that no other train serves, else as 'long' | 'short' the place with the least driving first
 preK  cans a waiting train loads ahead (1 = as on the map). preA 1: the train that waits at A loads ahead too, not only the one at D
 allU  1: all cans for a place leave the train together (one pusher per car), one stop of 30 s
 mixTo 3: one place per trip, but the last orders of the rush join if they all fit
 revP  s of penalty for a plan that takes cans to D with the cars in front (slower running)"""
def add(c):
    def sub(a,b,n=1):
        nonlocal c
        k=c.count(a); assert k==n,('ideas: found %d, wanted %d'%(k,n),a[:170]); c=c.replace(a,b)
    # ---- which place next
    sub("function give(){give0();","""const TC={b:3,d:10.5,c:7,n:7},PK=Math.min(NC,OPT.preK||1);
function reord(){if(!OPT.dest||wait.length<=NC)return;const t0=wait[0].t0,g={};for(const x of wait)if(x.t0<=t0+3e5)(g[x.to]=g[x.to]||[]).push(x);const K=Object.keys(g);if(K.length<2)return;const w=k=>Math.ceil(g[k].length/NC)*TC[k];let P=K;if(OPT.dest==='split'){const s=new Set(trains.filter(t=>beer(t)&&t.on&&t.job).map(t=>t.job.to)),q=K.filter(k=>!s.has(k));if(q.length)P=q}P.sort((a,b)=>OPT.dest==='short'?w(a)-w(b):w(b)-w(a));const x=g[P[0]][0],i=wait.indexOf(x);if(i>0)wait.unshift(wait.splice(i,1)[0])}
// cans loaded ahead get an owner as soon as orders for the place of this train are waiting
function bind(){if(NC===1||PK<2)return;for(const t of trains)if(beer(t)&&t.on&&t.job){const C=CARS(t);for(const i of ordC(t))if(C[i]===1){const q=wait.findIndex(x=>x.to===t.job.to);if(q<0)break;const x=wait.splice(q,1)[0];C[i]=x;ev('take',x.n,t);dirty=1}}}
function give(){reord();give0();bind();""")
    sub("while(wait.length){const b=pickT(wait[0]);if(!b)return;assign(b,{...wait.shift()})}return}","while(wait.length){const b=pickT(wait[0]);if(!b)return;assign(b,{...wait.shift()});bind();reord()}return}")
    # the other free trains get their order only after this one is full, so that two trains do not start with one can each for the same place
    sub("if(i<0){if(!OPT.mixTo)break;i=0}","if(i<0){if(!OPT.mixTo||OPT.mixTo===3&&(wait.length>r||trains.some(q=>beer(q)&&q.on&&!q.job)))break;i=0}")
    # ---- cans loaded ahead
    sub("const assign=(t,j)=>{const r=assign0(t,j);","const assign=(t,j)=>{if(PK>1&&!t.ld&&CARS(t).some(x=>x===1))t.can=1;const r=assign0(t,j);")
    sub("const q=CARS(t).findIndex(x=>x);i=s==='SM'&&q>=0?q:","const pr=preNext(t,s);if(pr>=0)return{s,i:pr,off:offC(t,pr),pr:1};if(PK>1&&!t.can&&!t.ld&&CARS(t).some(x=>x===1)){t.can=1;dirty=1}const q=PK>1?(z=>z===undefined?-1:z)(ordC(t).find(x=>CARS(t)[x])):CARS(t).findIndex(x=>x);if(PK>1&&s!=='SM'&&q>=0&&t.pl!==undefined&&CARS(t)[t.pl]&&hsOf(t,s))i=t.pl;else i=s==='SM'&&q>=0?q:")
    sub("function nextStop(t){","const mayPre=t=>OPT.preA||t===portT||!portT;function preNext(t,s){if(PK<2||s==='SM'||t.can||!LPS().includes(s)||!mix||!av('d')||!mayPre(t)||t.ld)return -1;const n=CARS(t).filter(x=>x).length;if(n>=PK)return -1;const h=hsOf(t,s),f=h?h[1]:t.dir!==false,E=(h?empties(t,s,PK-n):ordC(t).filter(i=>!CARS(t)[i])).filter(i=>h&&t.q.length||Xof(s,f)+offC(t,i)<=endOf(s,f)+.02);return E.length?E[0]:-1}\nfunction nextStop(t){")
    sub("if((OPT.can==='all'||(PAR.pre===1||PAR.pre===2&&!portT)&&mix&&av('d'))&&","if((OPT.can==='all'||OPT.preA&&mix&&av('d')||(PAR.pre===1||PAR.pre===2&&!portT)&&mix&&av('d'))&&")
    # a can loaded ahead uses the lift too: the next order cannot have it at once (the first version forgot this)
    sub("t.ld=1;t.at=0;t.wait=DWL;if(NC>1)t.lc=S3.n.i;dirty=1}","t.ld=1;t.at=0;t.wait=LM==='map'?DWL:loadW(t,s,false,1)*1000;if(NC>1)t.lc=S3.n.i;dirty=1}")
    sub("if(!j){if(t.ld){t.ld=0;t.can=1;C[t.lc||0]=1;t.lc=undefined}mark();return}","if(!j){if(t.ld){t.ld=0;C[t.lc||0]=1;t.pl=t.lc||0;t.lc=undefined;t.can=0;if(preNext(t,t.path.map(e=>e[0]).find(s=>LPS().includes(s))||'')<0)t.can=1}mark();return}")
    sub("else{t.job=null;t.can=0;if(wait.length)give();","else{t.job=null;t.can=PK>1&&C.some(x=>x===1)?1:0;if(wait.length)give();")
    # a train that is loading ahead stays at the lift until it is full, also when its way on is planned already
    sub("(t.job||!mix||!t.q.length||k===E.length-1)","(t.job||!mix||!t.q.length||k===E.length-1||n.pr&&k<t.path.length)")
    sub("const midway=t=>{const j=t.job;if(!j)return false;","const midway=t=>{const j=t.job;if(!j){if(PK<2)return false;const s=LPS().find(s=>hsOf(t,s));return !!s&&(preNext(t,s)>=0||!!t.ld&&CARS(t).filter(x=>x).length+1<PK&&empties(t,s,1).length>0)}")
    sub("j.un=j.to;t.wait=unlW(t,j.to,L.length>1,1)*1000;","j.un=j.to;if(OPT.allU){t.ul=ordC(t).filter(i=>C0(t)[i]&&C0(t)[i]!==1&&C0(t)[i].to===j.to);for(const i of t.ul)if(i!==t.uc)ev('unload',C0(t)[i].n,t,0)}t.wait=unlW(t,j.to,L.length>1,1)*1000;")
    sub("const x=C[t.uc];C[t.uc]=null;t.uc=undefined;made++;","if(OPT.allU&&t.ul)for(const i of t.ul)if(i!==t.uc&&C[i]&&C[i]!==1){made++;ev('done',C[i].n,t);C[i]=null}t.ul=null;const x=C[t.uc];C[t.uc]=null;t.uc=undefined;made++;")
    sub("function stopN(t,k){","const C0=t=>CARS(t);function stopN(t,k){")
    # ---- cars in front only when it pays
    sub("if(NC>1&&beer(t))v+=shortOf(t)*(OPT.shortP||90)});return v","if(NC>1&&beer(t))v+=shortOf(t)*(OPT.shortP||90);if(OPT.revP&&beer(t)&&t.rev&&t.job&&t.job.st<3&&t.job.to==='d')v+=OPT.revP});return v")
    return c
