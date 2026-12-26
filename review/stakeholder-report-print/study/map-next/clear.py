# ---- a long train enters the wellness room only when its way out is free for its whole length: it never stands in the room (PAR.clr)
sub("arnd:0,rlx:1,p2:1,","arnd:0,rlx:1,clr:1,p2:1,")
# planner: the way out counts at the way in
sub("const P={g,rel,lo,hi,hl,hh,kl,kh,tl,at,T:tm[n],d:Z-h0};","let re=-1,rx=-1;if(T.long&&T.clr){const F=ix.get('FE'),E=ix.get('TE'),a=g.findIndex(q=>q.r.includes(F)),b=g.findIndex(q=>q.r.includes(E));if(a>=0&&b>=0){const o=td.get(a<b?E:F),z=rel.find(q=>q[1]===(a<b?E:F));re=Math.min(a,b);const x=z?z[0]:INF;for(let q=re;q<g.length&&g[q].o<=x;q++)rx=q}}const P={g,rel,lo,hi,hl,hh,kl,kh,tl,at,T:tm[n],d:Z-h0,re,rx};")
sub("for(const r of g.r)if(av[r]>need){need=av[r];b=N.who[r]}","for(const r of g.r)if(av[r]>need){need=av[r];b=N.who[r]}if(q===p.re)for(let j=q+1;j<=p.rx;j++){const y=p.g[j].o-g.o;for(const r of p.g[j].r)if(av[r]-y>need){need=av[r]-y;b=N.who[r]}}")
sub("+(T.fv?'f'+T.fv+'/'+T.lcv:''))","+(T.fv?'f'+T.fv+'/'+T.lcv:'')+(T.long&&T.clr?'c':''))")
sub("slow:t.slow,fv:t.fv,lcv:t.lcv})","slow:t.slow,fv:t.fv,lcv:t.lcv,long:t.long,clr:t.clr})"); sub("long:t.L>60,","long:t.L>60,clr:O?PAR.clro:PAR.clr,")
# safety layer: the block before the room is not left until every block of the way out may be taken
sub("||!g.every(may))break;g.forEach","||!g.every(may)||t.L>60&&(orders()?PAR.clro:PAR.clr)&&!g.every(c=>own1(c,t))&&!wayOut(cs,i,j,t,may))break;g.forEach")
sub("const own1=(c,t)=>","""// does this step take the long train into the wellness room (past FE clockwise, past TE counter-clockwise)? Then the whole way out must be free
const wayOut=(cs,i,j,t,may)=>{let k=-1,x='';for(let q=i;q<=j;q++){if(cs[q].body)continue;if(cs[q].r.includes('FE')){k=q;x='TE';break}if(cs[q].r.includes('TE')){k=q;x='FE';break}}if(k<0||cs.some(c=>c.body&&c.r.includes(x)||c.body&&c.r.includes('WE0')))return true;let z=-1;for(let q=k+1;q<cs.length;q++)if(cs[q].r.includes(x))z=q;else if(z>=0)break;if(z<0)return true;const X=cs[z].b+t.L+12;for(let q=j+1;q<cs.length&&cs[q].a<X;q++)if(!may(cs[q]))return false;return true};
const own1=(c,t)=>""")
# planner: every second a long train stands still in the room costs PAR.inr seconds
sub("arnd:0,rlx:1,clr:1,","arnd:0,rlx:1,clr:1,inr:1,")
sub("const lead=t.cap/(2*t.dec),pen=t.cap/(2*t.acc),av=N.av;","let ri=INF,ro=-1;if(t.long&&t.inr){for(const [o,r] of RL)if(r===idWE||r===idFE)ro=Math.max(ro,o);if(ro>=0)ri=p.re>=0?p.g[p.re].o:-1}const lead=t.cap/(2*t.dec),pen=t.cap/(2*t.acc),av=N.av;")
sub("const tcOf=m=>","const idWE=ix.get('WE0'),idFE=ix.get('FE');const tcOf=m=>")
sub("const e=need-at;wt+=e;","const e=need-at;wt+=e;if(g.o>ri&&g.o<=ro)rmw+=e;"); sub("let tz=0;for(let q=0;q<=p.g.length;q++)","let tz=0,rmw=0;for(let q=0;q<=p.g.length;q++)")
sub("reach(t,S);let c=pwc*50;","reach(t,S);let c=(pwc+(rmw&&t.inr?t.inr*rmw:0))*50;")
sub("long:t.L>60,clr:O?PAR.clro:PAR.clr,","long:t.L>60,clr:O?PAR.clro:PAR.clr,inr:PAR.inr,")
# a long train that would have to wait on the way waits where it stands and then runs through without a stop (PAR.nbs: from this many seconds)
sub("arnd:0,rlx:1,clr:1,","arnd:0,rlx:1,nbs:4,clr:1,")
sub("const A=put?put.av:null,W=put?put.who:null;","const A=put?put.av:null,W=put?put.who:null;if(t.long&&t.nbs&&s.ok&&p.g.length){let d=dl;for(let q=0;q<p.g.length;q++){const g=p.g[q];let need=-INF;for(const r of g.r)if(av[r]>need)need=av[r];if(q===p.re)for(let j=q+1;j<=p.rx;j++){const y=p.g[j].o-g.o;for(const r of p.g[j].r)if(av[r]-y>need)need=av[r]-y}const at=s.rdy+g.o+d-(q||!s.stp?lead:0);if(need>at){const e=need-at;d+=e+(s.stp&&!q?0:pen*Math.min(1,e/12))}}if(d-dl>t.nbs){wt=d-dl;for(const g of p.g.slice(0,1))for(const r of g.r)by=N.who[r];let hi=-INF;for(const g of p.g)for(const r of g.r)if(av[r]-g.o>hi){hi=av[r]-g.o;by=N.who[r]}dl=d;nb=s.rdy+dl-pen}}")
sub("inr:PAR.inr,","inr:PAR.inr,nbs:PAR.nbs,")
# waiting on the way, away from a standing place, costs a long train PAR.enr per second: an idle beer train on its laps does not slip in before it
sub("nbs:4,clr:1,","nbs:4,enr:1,enro:0,clro:0,clr:1,")
sub("let c=(pwc+(rmw&&t.inr?t.inr*rmw:0))*50;","let c=(pwc+(rmw&&t.inr?t.inr*rmw:0)+(t.long&&t.enr&&wt>1&&!nb?t.enr*wt:0))*50;")
sub("nbs:PAR.nbs,","nbs:PAR.nbs,enr:PAR.enr,")
# the way over a turnout is fixed as soon as the head is on it
sub("if(!c.t)k=Math.max(k,c.i)}return E.slice(0,k+1)}","if(!c.t)k=Math.max(k,c.i)}{const e=t.path[t.path.length-1];if(E[t.path.length]&&t.h>len[e[0]]-ends[e[0]][e[1]?3:1]-1){let j=t.path.length;while(j<E.length-1&&chunks[E[j][0]].every(c=>c.t))j++;k=Math.max(k,j)}}return E.slice(0,k+1)}")
# end of the Windermere Turn: the train keeps every piece of track it stands on
sub("t.crOn=0;t.pkd=0;for(const r of WR.slice(2))delete own[r];return 0}","t.crOn=0;t.pkd=0;for(const r of WR.slice(2))delete own[r];ahead(t,1e9).filter(c=>c.body).forEach(c=>c.r.forEach(r=>{if(!own[r])own[r]=t.id}));return 0}")
# nobody rests while a train is to turn: in Phase 2 the resting FREIGHT-01 stands on the only way round
sub("||PAR.r2&&roomNeed())return'';","||PAR.r2&&roomNeed()||trains.some(q=>q.on&&q.turn===1))return'';")
# while a train is to turn, the laps of the long trains count less, and they may wait on the way for it
sub("enr:PAR.enr,","enr:T.some(q=>q.turn===1)?0:O?PAR.enro:PAR.enr,")
# a turn that needs a movement before it (Phase 2: once around first) may not look worse on the way than standing still
sub("return f+t.turn*(x+200)","return f+t.turn*300")
sub("beam:O&&PAR.beamo||PAR.beam,","beam:O&&PAR.beamo||(T.some(q=>q.turn===1)?100:PAR.beam),")
# two states are the same only when every train has the same goals behind it
sub("const y=N.tr.map((s,j)=>j===i?m.to+m.d:s.s+s.d).join()+Math.round(N.tr[i].rdy/4);","const y=N.tr.map((s,j)=>(j===i?m.to+m.d:s.s+s.d)+(I.gk?s.gi+(s.td?'t':''):'')).join()+Math.round(N.tr[i].rdy/4);")
sub("swap:20,","gk:1,swap:20,") if 0 else sub("arnd:0,rlx:1,","arnd:0,gk:1,rlx:1,"); sub("work:PAR.work,","work:PAR.work,gk:PAR.gk,")
sub("nbs:PAR.nbs,","nbs:O?PAR.nbso:PAR.nbs,"); sub("nbs:4,enr:1,","nbs:4,nbso:0,enr:1,")
sub("PAR.r2&&roomNeed()","(phase===2?PAR.r22&&!av('c')&&!av('n'):PAR.r2)&&roomNeed()"); sub(",r2:0,slot2",",r2:0,r22:1,slot2")
sub("rest:1,wait0","rest:0,wait0")
