// patch.mjs: simcopy/sim/core.js -> core_t.js. Turns numbers that are written into the dispatcher code into settings (same values as before) and adds three hooks for later. Nothing of the safety layer is touched.
import fs from 'fs';let c=fs.readFileSync(new URL('./simcopy/sim/core.js',import.meta.url),'utf8');
const r=(a,b,n=1)=>{const k=c.split(a).length-1;if(k!==n)throw Error(k+' times instead of '+n+': '+a);c=c.split(a).join(b)};
// new settings, defaults = today's numbers
r('pfar:200,vw:0}','pfar:200,vw:0,agem:5,agei:300,wnext:.6,whome:.1,widle:.25,wberth:.03,wlong:.02,wbeer:.006,undone:400,wfar:20,idlo:3,idln:40,avk:4,avwt:20,avmain:9,avsid:12,avtb:1500,mingap:1500,late:15000,keep:4,cg:9,cl:7,det:60,wid:3,rmst:45,rmdu:60,flst:30,relc:650,ord:1}');
// weight of an order grows with its age
r('1+Math.min(5,(T0-j.t0)/3e5)','1+Math.min(PAR.agem,(T0-j.t0)/(PAR.agei*1000))',2);
r("DWELL/1000,.6));else if(!home)","DWELL/1000,PAR.wnext));else if(!home)");r("(hp(t)[0]),0,.1))","(hp(t)[0]),0,PAR.whome))");
r('dw:0,w:.25}]','dw:0,w:PAR.widle}]');r('DWELL/1000:0,.25)]','DWELL/1000:0,PAR.widle)]');r('dw:0,w:.03}])}return{G,home}}','dw:0,w:PAR.wberth}])}return{G,home}}');
r('w:b?.006*(1+','w:b?PAR.wbeer*(1+');r(':.02*(1+(O?0:PAR.fair)',':PAR.wlong*(1+(O?0:PAR.fair)');
r('t.goals[k].w*(400+(I.far&&!s.gi?20*I.far','t.goals[k].w*(I.P.undone+(I.far&&!s.gi?I.P.wfar*I.far');r('I.open?3:40;','I.open?I.P.idlo:I.P.idln;');
r('[k,v*4])','[k,v*PAR.avk])');r('WT:20,NL:9,CR:9,WB:(AV[L].WB||0)+9}','WT:PAR.avwt,NL:PAR.avmain,CR:PAR.avmain,WB:(AV[L].WB||0)+PAR.avmain}');r("?'NM':'NS']=12;","?'NM':'NS']=PAR.avsid;");r("?'SM':'SS']=12;","?'SM':'SS']=PAR.avsid;");r('{av.WT=1500;av.WQ=1500}','{av.WT=PAR.avtb;av.WQ=PAR.avtb}');
r('dirty&&T0-planT>1500','dirty&&T0-planT>PAR.mingap');r('J.job.due+15000','J.job.due+PAR.late');r('(J.job.kept||0)+1)<4)','(J.job.kept||0)+1)<PAR.keep)');
r('k<(G?9:7)','k<(G?I.P.cg:I.P.cl)');r('m.lv&&v>60&&','m.lv&&v>I.P.det&&');r('nx.length>=I.beam*3)','nx.length>=I.beam*I.P.wid)');
r('t.stall>45000&&!(t.wait>0))t.roam=T0+60000','t.stall>PAR.rmst*1000&&!(t.wait>0))t.roam=T0+PAR.rmdu*1000');r('(orders()>0||t===portT||t.stall>30000)','(orders()>0||t===portT||t.stall>PAR.flst*1000)');r('T0-65e4*PAR.slot/1000','T0-PAR.relc*PAR.slot');
r('pw:PAR.pw,depth:PAR.depth};','pw:PAR.pw,depth:PAR.depth,P:PAR,leafx:window.LEAF||null};');
// hook 1: window.LEAF(node, trains, input) = extra cost of a finished plan (a model may order the plans; the safety layer still checks the one that is taken)
r("else if(t.lap)c+=t.w*Math.max(0,H-s.rdy)});return c}","else if(t.lap)c+=t.w*Math.max(0,H-s.rdy)});if(I.leafx)c+=I.leafx(N,T,I);return c}");
// hook 2: window.GIVE(waiting orders, free beer trains, api) = [index of the order, train id] or null for today's rule. Setting ord > 1: the first ord waiting orders are compared, not only the oldest
r('if(PAR.pick&&mix){while(wait.length){const b=pickT(wait[0]);','if(PAR.pick&&mix){while(wait.length){const FB=trains.filter(t=>beer(t)&&t.on&&!t.job&&!t.crOn&&t.st);if(FB.length&&(window.GIVE||PAR.ord>1&&wait.length>1)){let g=window.GIVE?window.GIVE(wait,FB):null;if(!g&&PAR.ord>1&&wait.length>1)g=bestOrder();const b=g&&FB.find(t=>t.id===g[1]);if(b&&wait[g[0]]){const j=wait.splice(g[0],1)[0];assign(b,{...j});continue}}const b=pickT(wait[0]);');
r('let flips=0;function dispatch()',"function bestOrder(){const W=wait,B=trains.filter(t=>beer(t)&&t.on&&!t.job&&!t.crOn&&t.st);let b=null,bv=1e18;for(let i=0;i<Math.min(PAR.ord,W.length);i++){const j=W[i];wait=W.filter((_,k)=>k!==i);for(const t of B){const s={can:t.can,ld:t.ld};assign(t,{...j});let v=value();if(PAR.flip&&t.path.length===1&&!(t.sp>0)&&(t.wait>9500||!(t.wait>0))&&(t.wait>0||t.stall>0||t.pkd)){const o=flip(t);if(o){v=Math.min(v,value());unflip(t,o)}}t.job=null;t.can=s.can;t.ld=s.ld;if(t===portT&&t.can&&j.to!=='d')v+=PAR.pfar;if(i)v+=1;if(v<bv){bv=v;b=[i,t.id]}}}wait=W;return b}\nlet flips=0;function dispatch()");
// hook 3 for the harness: the waiting list
r('window.kittTest={turns,','window.kittTest={waitList:()=>wait,berthOf,setWait:v=>{wait=v},turns,');
fs.writeFileSync(new URL('./core_t.js',import.meta.url),c);console.log('core_t.js',c.length);
