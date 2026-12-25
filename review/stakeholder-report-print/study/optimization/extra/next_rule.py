# ---- the leg TB is part of the plan from Phase 2
sub("const VAR=Object.assign({gone:[],add:[],load:''},window.KITT_VAR||{})","const VAR=Object.assign({gone:[],add:['TB'],load:''},window.KITT_VAR||{})")
# ---- long trains may turn only when the switch says so: it needs the two reversing districts
sub("CCW=ONTB||ONTS,LTURN=VAR.lt?1:0,","CCW=ONTB||ONTS,"); sub("const ADDS=VAR.add,","let LTURN=VAR.lt?1:0;const ADDS=VAR.add,")
sub("KP=()=>[avA(),","KP=()=>[phase===2?2:3,LTURN,avA(),")
sub("return[...r.filter(m=>!GONE[m.b]),...turns(s,d)]}","return[...r.filter(m=>!GONE[m.b]&&LK[m.b]),...turns(s,d)]}")
# long trains: also not over the wye unless the switch is on
sub("if(w&&n.w||(K.lt&&L>30?via","if(w&&n.w||L>60&&n.w&&!K.lt||(K.lt&&L>30?via"); sub("if(w&&n.w||(LTURN&&t.L>30?via","if(w&&n.w||t.L>60&&n.w&&!LTURN||(LTURN&&t.L>30?via")
# ---- THE RULE. Beer on order that still needs the wellness room: the long trains go around it over TB. Else they run full laps through it
sub("function dispatch0(){","""const inRoom=t=>t.path.some(e=>/^(W[WATQXE]|L[12])$/.test(e[0]));
function roomNeed(){return wait.length>0&&trains.some(t=>beer(t)&&t.on)||trains.some(t=>t.on&&t.job&&(t.job.st<2&&t.job.lp==='WT'||t.job.to==='b'||inRoom(t)))}
// a long train keeps out of the room: a beer needs it, or (only with PAR.arnd) it is not this train's turn to run through it
const keepOut=t=>t.L>60&&ONTB&&!t.opt.has('well')&&(roomNeed()||!!PAR.arnd&&notTurn(t));
function dispatch0(){""")
sub("never:(ONTB||ONCO)&&t.L>60&&auto&&!t.opt.has('well')?(O?null:[...NV[L],'WT','WQ']):t.job||b||auto&&O?null:NV[L]","never:t.job||b||auto&&O?null:NV[L]")
sub("if(t.L>60&&auto&&(CCW||ONCO)&&!t.opt.has('well')){av.WT=1500;av.WQ=1500}","if(t.L>60&&ONTB){if(keepOut(t)){av.WT=PAR.avr;av.WQ=PAR.avr}else av.TC=PAR.tc}")
sub("gap:0,beam:14,","gap:0,avr:1500,tc:1500,arnd:0,r2:0,slot2:0,sb2:0,beam:14,",1)
# the price of the leg while the room is free, and of the room while it is not
sub("const D0=G?dist(t,s.s,s.d,s.h,G,s.past):0,o=[];","const D0=G?dist(t,s.s,s.d,s.h,G,s.past):0,o=[],TCA=t.long&&t.avoid&&t.avoid.TC||0;")
sub("for(const a of m.via)v+=t.avoid[a]||0;v+=t.avoid[m.to]||0}","for(const a of m.via)v+=t.avoid[a]||0;v+=t.avoid[m.to]||0;if(TCA&&tcOf(m))v+=TCA}")
sub("{for(const v of m.via)c+=t.avoid[v]||0;c+=t.avoid[m.to]||0}","{for(const v of m.via)c+=t.avoid[v]||0;c+=t.avoid[m.to]||0;if(t.long&&t.avoid.TC&&tcOf(m))c+=t.avoid.TC}")
sub(" const CI=new Map,SX=new Map,"," const tcOf=m=>m.tc===undefined?m.tc=m.g.some(e=>e[0]==='TC'):m.tc;const CI=new Map,SX=new Map,")
sub("moves(t.len,s.s,s.d).filter(m=>!m.lv&&!m.w&&!(t.avoid&&t.avoid[m.to]>50))),LM.get(lk))","moves(t.len,s.s,s.d).filter(m=>!m.lv&&!m.w&&!(t.avoid&&(t.avoid[m.to]>50||t.long&&(m.via.some(v=>t.avoid[v]>50)||t.avoid.TC>50&&tcOf(m)))))),LM.get(lk))")
# relay (one long train through the room at a time): a lap past the room does not count as its turn
sub("function relay(){const L=trains.filter(inRelay);","function relay(){if(PAR.arnd)return relayA();const L=trains.filter(inRelay);")
h=h.replace("if(t.path.some(e=>/^(WE|TC|CO|WS)$/.test(e[0])))t.thru=1;","if(t.path.some(e=>e[0]==='WE'))t.thru=1;")
sub("function berthOf(t){","""// PAR.arnd: nobody rests. Passes through the room start PAR.slot seconds apart, one long train after the other; between them the long trains go around it
function relayA(){const L=trains.filter(inRelay);if(!L.length){tok='';return}let t=L.find(x=>x.id===tok);if(!t){t=L[0];tok=t.id;t.thru=0;goT=T0}if(t.path.some(e=>e[0]==='WE'))t.thru=1;else if(t.thru&&!inRoom(t)){const o=L.find(x=>x!==t)||t;t.thru=o.thru=0;tok=o.id;goT=Math.max(T0,goT+slotS()*1000);dirty=1}}
const slotS=()=>phase===2?PAR.slot2:PAR.slot,notTurn=t=>slotS()>0&&inRelay(t)&&!(t.id===tok&&!t.thru&&T0>=goT);
function berthOf(t){if(PAR.arnd||!slotS()||PAR.r2&&roomNeed())return'';if(phase===2)return !inRelay(t)||t.id===tok&&!t.thru&&T0>=goT?'':'S1';""")
sub("function pair(){if(CCW&&auto&&!noTurn&&phase===3","function pair(){if(PAR.pair2&&CCW&&auto&&!noTurn&&phase===3")
sub("sb2:0,","sb2:0,pair2:0,")
sub("const REST=/^(NM|NS)$/,","const REST={test:s=>phase===2?s==='S1':/^(NM|NS)$/.test(s)},")
h=h.replace("*PAR.slot/1000)+PAR.slot*1000)","*slotS()/1000)+slotS()*1000)")
for a in ("if(PAR.slot&&t.pkd","if(PAR.slot)for(const t of T)if(t.L>60)","if(PAR.slot)return !!berthOf(t)","if(PAR.slot)relay();if(PAR.lrest||PAR.slot)","(PAR.lrest||PAR.slot)&&!b&&resting(t)","mix&&PAR.slot&&berthOf(t)"): sub(a,a.replace('PAR.slot','slotS()'))
sub("window.kittTest={turns,","window.kittTest={roomNeed,keepOut,inRoom,setLT:v=>{LTURN=v?1:0;graph()},turns,")
