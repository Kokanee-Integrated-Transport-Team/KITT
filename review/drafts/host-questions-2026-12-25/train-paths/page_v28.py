# v28: bypass at the fridge (Phase 1), siding at C (Phase 2), a switch and an elevator tag for every loading and unloading place
import io
p='train-paths/index.html';h=io.open('train-paths-v27.html',encoding='utf-8').read()
def r(a,c,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:140]); h=h.replace(a,c)
def cut(a,b,c):
    global h
    assert h.count(a)==1,(h.count(a),a[:90]); i=h.index(a); j=h.index(b,i); h=h[:i]+c+h[j:]
# ---- track
r("WT:'M790 147.5 H871 Q891.4 147.5 891.4 167.6 V178'","WA:'M790 147.5 H804',WT:'M804 147.5 H868',WQ:'M804 147.5 C814 147.5 813 161.5 823 161.5 H849 C859 161.5 858 147.5 868 147.5',WX:'M868 147.5 H871 Q891.4 147.5 891.4 167.6 V178'")
r("EA:'M891.4 264 V440'","E1:'M891.4 264 V330',CM:'M891.4 330 V384',CR:'M891.4 330 C891.4 340 871 343 871 353 V361 C871 371 891.4 374 891.4 384',E2:'M891.4 384 V386',NW:'M891.4 386 V440',NL:'M891.4 386 C891.4 396 871 399 871 409 V417 C871 427 891.4 430 891.4 440'")
r("// L1, L2 and L3 are","// At the fridge: WA, then WT (place A) or the bypass WQ, then WX. East side of the kitchen: E1, CM (or CR, Creston), E2, NW (or NL, Nelson). At C: WC, or WB beside it.\n// L1, L2 and L3 are")
r("const KIT=/^(N1|L[13]|EA|S1|WLOW|WC|WB|WJ|WTOP)$/","const KIT=/^(N1|L[13]|E[12]|C[MR]|NW|NL|S1|WLOW|WC|WB|WJ|WTOP)$/,XT={CR:'a2',NL:'ne',CM:'a2',E1:'kn'}")
r("INW=/^W[ETW]$/","INW=/^W[ETWQ]$/")
r("class:'trk'+(KIT.test(k)?","class:'trk'+(k==='CR'||k==='NL'?' '+XT[k]:KIT.test(k)?")
r("WT:['JB',2,'JA',2]","WA:['JB',2,'FW',12],WT:['FW',11,'FE',11],WQ:['FW',17,'FE',17],WX:['FE',18,'JA',2]")
r("EA:['TE',40,'JC',2]","E1:['TE',40,'K1',12],CM:['K1',11,'K2',11],CR:['K1',14,'K2',14],E2:['K2',1,'K3',1],NW:['K3',11,'K4',11],NL:['K3',14,'K4',14]")
r("class:'bl '+(k==='WB'?'xc':KIT","class:'bl '+(XT[k]?XT[k]:KIT")
# ---- places
r("own={},place='b',","own={},act={b:true,c:false,n:false,d:true,a2:false},")
r("const at0=","""const MINP={b:1,c:2,n:2,d:3,a2:2},U={b:'WE',c:'WC',n:'NL',d:'SM'},TAG={b:'ELEV-UNLOAD-01',d:'ELEV-UNLOAD-02',c:'ELEV-UNLOAD-03',n:'ELEV-UNLOAD-04',a2:'ELEV-LOAD-02'},NAME={b:'B, wellness room',c:'C, beside the wye',n:'Nelson, kitchen',d:'D, Port of Vancouver',a2:'Creston, kitchen'},ONAMES=['b','c','n','d'];
const av=k=>act[k]&&phase>=MINP[k],firstU=()=>ONAMES.find(av),LPS=()=>av('a2')?['WT','CR']:['WT'],LX=w=>w==='CR'?len.CR/2:SA,KP=()=>[av('a2'),av('n'),act.c,crA()].join();
const at0=""")
cut("const beer=t=>","\n// stay:","""const beer=t=>t.id==='b1'||t.id==='b2',jam=t=>trains.some(q=>q!==t&&q.on&&q.stall>60000&&(!beer(q)||q.free||q.job&&q.job.st===2));
// the loading place an idle beer train waits at: the first one that no other beer train uses
const claim=(t,w)=>trains.some(q=>q!==t&&q.on&&beer(q)&&(q.job&&q.job.st===0&&q.job.lp===w||q.st===w||q.path.some(e=>e[0]===w))),idle=t=>{if(!beer(t)||!t.on||t.job||t.free||tour||t.turn||!t.cr&&trains.some(q=>q.cr&&q.on)||jam(t))return'';const L=t.cr?['WT']:LPS();return L.find(w=>t.path.some(e=>e[0]===w)&&!claim(t,w))||L.find(w=>!claim(t,w))||''},pk=t=>!!idle(t),lpOf=t=>t.job?t.job.st===0?t.job.lp:'':idle(t),busy=(t,k)=>trains.some(q=>q!==t&&q.on&&(own[k+0]===q.id||own[k+1]===q.id||q.path.some(e=>e[0]===k)));""")
cut("function nxt([s,f],t,plain){","\n return[f?","""function nxt([s,f],t,plain){const J=plain!==2&&t.job,Y=plain===1,to=J&&J.to,two=J&&(Y||J.st===2),D=two&&to==='d',K=J?!D:t.loop!=='whole',lw=t.loop==='w'&&(plain||t.free||!beer(t)||tour),ld=J?Y||J.st===0?J.lp:'':plain?'':idle(t),stay=phase===1||(J?ld==='WT'&&!Y||two&&to==='b'&&!(Y&&J.lp==='CR'):ld==='WT'||lw),wl=()=>two&&to==='c'?'WC':(av('c')||t.byc)&&!plain?'WB':'WC',wq=()=>t.byp&&!plain?'WQ':'WT',cs=()=>ld==='CR'?'CR':'CM',nl=()=>two&&to==='n'?'NL':'NW',nn=()=>t.opt.has('north')&&!J?'NS':'NM',ss=()=>D?'SM':t.opt.has('south')&&!J?'SS':'SM';""")
r("WW:'WT',WT:'WE',WE:stay?'N2':'EA',EA:'S1',S1:K","WW:'WA',WA:wq(),WT:'WX',WQ:'WX',WX:'WE',WE:stay?'N2':'E1',E1:cs(),CM:'E2',CR:'E2',E2:nl(),NW:'S1',NL:'S1',S1:K")
r("ARRS:'S1',S1:'EA',EA:'WE',N2:'WE',WE:'WT',WT:'WW',","ARRS:'S1',S1:nl(),NW:'E2',NL:'E2',E2:cs(),CM:'E1',CR:'E1',E1:'WE',N2:'WE',WE:'WX',WX:wq(),WT:'WA',WQ:'WA',WA:'WW',")
r("(t.job?(t.job.to||place)==='b':t.loop==='w')?'N2':'N1'","(t.job?t.job.to==='b'&&t.job.lp!=='CR':t.loop==='w')?'N2':'N1'")
# ---- traffic control
cut("const LK={","// phase 3 traffic control","""let LK,SD,RV;const crA=()=>trains.some(t=>t.crOn);
function graph(){const c=av('a2'),n=av('n'),X={NW:['E2','NW'],...(n?{NL:['E2','NL']}:{})};LK={N1:{WW:['L1','WW']},N2:{WW:['L2','WW']},WW:{WT:['WA','WT'],WQ:['WA','WQ']},WT:{WE:['WX','WE']},WQ:{WE:['WX','WE']},WE:{N2:['N2'],...(c?{CM:['E1','CM'],CR:['E1','CR']}:{NW:['E1','CM','E2','NW'],...(n?{NL:['E1','CM','E2','NL']}:{})})},...(c?{CM:X,CR:X}:{}),NW:{S1:['S1']},...(n?{NL:{S1:['S1']}}:{}),S1:{WC:['WLOW','WC'],WB:['WLOW','WB'],ARRS:['ARRS']},WC:{N1:['WJ','WTOP','N1']},WB:{N1:['WJ','WTOP','N1']},ARRS:{SM:['SM'],SS:['SS']},SM:{UT:['UT']},SS:{UT:['UT']},UT:{NM:['NM'],NS:['NS']},NM:{N1:['NB','NA','N1']},NS:{N1:['NB','NA','N1']}};SD=Object.keys(LK);RV={};
for(const a of SD)for(const b in LK[a])(RV[b]=RV[b]||{})[a]=[...LK[a][b].slice(0,-1).reverse(),a]}graph();
""")
r("filter(b=>(b!=='WB'||place==='c')&&(!/^W[ET]$/.test(b)||!crA()))","filter(b=>!/^W[ET]$/.test(b)||!crA())")
r("for(const b of place==='c'?['WC','WB']:['WC'])","for(const b of ['WC','WB'])")
r("const k=t.id+s+d+place+crA();","const k=t.id+s+d+KP();")
r("const K0=place+crA()+T.map","const K0=KP()+T.map")
r("k=place+crA()+T.map","k=KP()+T.map")
r("ld=j?j.st===0:pk(t),b=j&&j.st===2&&(j.to||place)==='b',i=ld||b||","ld=lpOf(t),b=j&&j.st===2&&j.to==='b',i=ld==='WT'||b||")
r("return{o:j?D:t.loop==='whole',i,","return{A:ld,U:j&&j.st===2&&j.to==='n',o:j?D:t.loop==='whole',i,")
r("C:!!j&&j.st===2&&(j.to||place)==='c'}","C:!!j&&j.st===2&&j.to==='c'}")
r("if(s==='WB'&&a.C)c+=4;if(s==='WC'&&!a.C&&place==='c')c+=1;","if(s==='WQ')c+=a.A==='WT'?4:1;if(s==='CM'&&a.A==='CR'||s==='NW'&&a.U)c+=4;if(s==='CR'&&a.A!=='CR'||s==='NL'&&!a.U)c+=1;if(s==='WB')c+=a.C?4:av('c')?0:1;if(s==='WC'&&!a.C&&av('c'))c+=1;")
r("j.st===0?'WT':(j.to||place)==='b'?'WE':(j.to||place)==='c'?'WC':'SM'}","j.st===0?j.lp:U[j.to]}")
# ---- waiting at a loading place
cut("function standby(t){","function put(t){","""function standby(t){if(!beer(t)||t.job||t.free||tour||!t.cr&&trains.some(q=>q.cr&&q.on))return false;const w=(t.cr?['WT']:LPS()).find(w=>!own[w+0]&&!own[w+1]&&!claim(t,w)&&!trains.some(q=>q!==t&&q.on&&(q.st===w||q.path.some(e=>e[0]===w))));if(!w)return false;
 t.path=[[w,true]];t.h=LX(w)+t.L/2;const c=ahead(t,5).filter(c=>c.body),T=[...crew().filter(q=>q!==t),t];if(!c.every(c=>free(c,t))||mix&&!safeSet(T,T.map(q=>q.dir)).has(keyOf(T.map(q=>q===t?w:q.st)))){t.path=[];return false}
 c.forEach(c=>c.r.forEach(r=>own[r]=t.id));if(mix)t.st=w;t.pkd=1;return true}
""")
r("function put(t){t.pkd=0;","function put(t){t.pkd=0;t.byp=t.byc=false;")
r("for(let i=0;i<16;i++){const s=e[0];","for(let i=0;i<24;i++){const s=e[0];")
cut("if(!j)return s==='WT'&&pk(t)","};\nfunction step(","if(!j){const w=idle(t);return w&&s===w?q(s,LX(w)):-1}return j.st===0?s===j.lp?q(s,LX(s)):-1:j.st===2&&s===U[j.to]?q(s,{b:SB,c:len.WC/2,n:len.NL/2,d:DX}[j.to]):-1")
r("t.at===0&&t.wait>0&&(t.job.to||place)==='b')","t.at===0&&t.wait>0&&t.job&&t.job.to==='b')")
r("if(t.crOn)return haul(t,q);const H=","if(t.crOn)return haul(t,q);if(!mix){const e=t.path[t.path.length-1][0];if(e!=='WA')t.byp=lpOf(t)!=='WT'&&busy(t,'WT');if(e!=='WLOW')t.byc=busy(t,'WC')}const H=")
r("stop(t,s==='WT'?0:2);","stop(t,t.job.st===0?0:2);")
# ---- the Windermere Turn, over the new piece WX
r("const WR=['WT0','WT1','JA','WE0','WE1'];","const WR=['WT0','WT1','FE','WX0','JA','WE0','WE1'];")
r("if(t.job?(t.job.to||place)!=='b'","if(t.job?t.job.to!=='b'")
r("s===G?stopAt-t.h:len[s]-t.h+stopAt)","s===G?stopAt-t.h:len[s]-t.h+(s==='WX'?0:len.WX)+stopAt)")
r("t.h-=len[s];s=G;t.path.push([s,e[1],0])}","t.h-=len[s];s=s==='WX'?G:'WX';t.path.push([s,e[1],0])}")
# ---- orders: the train and loading place with the shortest trip
cut("const toLoad=","const mmss=","""const trip=(t,w,to)=>{const c={job:{st:0,lp:w,to},opt:new Set,loop:'kitchen'};let e=t.path[t.path.length-1],d=len[e[0]]-t.h;if(e[0]===w&&t.h<=(e[1]?LX(w):len[w]-LX(w))+t.L/2+.1)d=0;else for(let i=0;i<30;i++){e=nxt(e,c);if(e[0]===w)break;d+=len[e[0]]}c.job.st=2;e=[w,e[1]];for(let i=0;i<30;i++){e=nxt(e,c);if(e[0]===U[to])break;d+=len[e[0]]}return d};
const assign=(t,j)=>{j.lp=t.cr?'WT':LPS().map(w=>[trip(t,w,j.to)+(claim(t,w)?400:0),w]).sort((a,b)=>a[0]-b[0])[0][1];j.st=0;t.job=j;return j};
function give(){if(!wait.length)return;const c=trains.find(t=>t.cr&&t.on);if(c){if(!c.job)assign(c,{...wait.shift()});return}const j=wait[0],B=trains.slice(0,2).filter(t=>t.on&&!t.job);let b=null;for(const t of B)for(const w of LPS()){const d=trip(t,w,j.to)+(claim(t,w)?400:0);if(!b||d<b[0])b=[d,t]}if(b)assign(b[1],{...wait.shift()})}
""")
r("const to=j=>'ELEV-UNLOAD-0'+(j.to?2:1);","const to=j=>TAG[j.to];")
# ---- places on the map
cut("function mark(){","  const Q=[...wait","""function mark(){const at=s=>trains.some(t=>t.on&&t.at===(s==='WT'||s==='CR'?0:2)&&t.path[t.path.length-1][0]===s),B=document.body;
 for(const [k,s] of [['a','WT'],['a2','CR'],['b','WE'],['c','WC'],['n','NL'],['d','SM']]){const g=$('g-'+k),v=k==='a'||av(k);g.classList.toggle('hot',v&&at(s));g.classList.toggle('use',v);if(k!=='a'){const w=$('sw-'+k);w.setAttribute('aria-checked',v);w.style.display=phase<Math.max(2,MINP[k])?'none':'';$('el-'+k).checked=v;$('el-'+k).disabled=phase<Math.max(2,MINP[k]);$('el-'+k).parentNode.classList.toggle('dim',phase<MINP[k])}}
 B.toggleAttribute('data-a2',av('a2'));B.toggleAttribute('data-ne',av('n'));B.toggleAttribute('data-kn',av('a2')||av('n'));
""")
cut("B=Q.some(j=>!j.to),","$('turn').classList","PEND=k=>Q.some(j=>j.to===k);ONAMES.forEach(k=>{const b=$('or-'+k);b.hidden=!av(k)&&!(k==='b'&&phase===1);b.classList.toggle('held',PEND(k))});")
r("'Waiting at ELEV-LOAD-01':pk(t)?'Going to ELEV-LOAD-01 to wait'","'Waiting at '+(idle(t)==='CR'?TAG.a2:'ELEV-LOAD-01'):pk(t)?'Going to '+(idle(t)==='CR'?TAG.a2:'ELEV-LOAD-01')+' to wait'")
r("${t.job.to?' for ELEV-UNLOAD-02':''}: ${t.nm} is"," for ${TAG[t.job.to]}: ${t.nm} is")
r("['h1','WT',at0('WT',800,147.5)],['h2','EA',13]","['h1','WA',at0('WA',800,147.5)],['h2','E1',13]")
r("'WWa','EAa',","'WWa','E1a','WTb','CMb','NWb',")
r("H=Math.abs(vx)>Math.abs(vy),","H=!/^(CR|NL)$/.test(s)&&Math.abs(vx)>Math.abs(vy),")
r("only={WT:'b',WE:'b',S1:'b'}","only={WT:'b',WE:'b',S1:'b',WQ:'b',CM:'b',CR:'b',NW:'b',NL:'b'}")
r("'WE','WT','WW','EA','S1'","'WE','WT','WQ','WW','E1','CM','CR','NW','NL','S1'")
r("s==='WB'?'xc':KIT.test(s)?'x2':OFF.test(s)?'x3':'',s==='WC'?10.2:14.5)","s==='E1'?k==='b'?'kn':'x2':XT[s]?XT[s]:KIT.test(s)?'x2':OFF.test(s)?'x3':'',{WC:10.2,CM:9,NW:9,CR:9,NL:9,WT:9,WQ:9}[s]||14.5)")
r("['EA',0,42,'q2']","['E1',0,42,'q2']"); r("lamp('EA',42,","lamp('E1',42,")
r("v=t||(VT[g.s+g.f]=VT[g.s+g.f]||{path","v=t||(v=>{v.byp=busy(v,'WT');v.byc=busy(v,'WC');return v})(VT[g.s+g.f]=VT[g.s+g.f]||{path")
r("if(c.l){const v=trains.some(t=>t.on&&own[c.r[0]]===t.id&&(n.get(c.e)||'').startsWith('occ'));","if(c.l){const v=(k==='NW'&&!av('a2')?[c,...chunks.CM.filter(c=>!c.t),...chunks.E1.filter(c=>!c.t)]:[c]).some(c=>trains.some(t=>t.on&&own[c.r[0]]===t.id&&(n.get(c.e)||'').startsWith('occ')));")
# ---- phases and switches
r("W[ETW])$/.test(e[0])","W[ETWAQX])$/.test(e[0])")
r("if(n<3)[...wait,...trains.map(t=>t.job)].forEach(j=>{if(j)j.to=''});if(n===1)place='b';","if(n===1||!firstU())act.b=true;[...wait,...trains.map(t=>t.job)].forEach(j=>{if(j){if(!av(j.to))j.to=firstU();if(j.lp==='CR'&&!av('a2'))j.lp='WT'}});graph();")
r("function setPhase(n){","""function setAct(k,v){if(phase<MINP[k]||v===act[k])return mark();const J=[...wait,...trains.map(t=>t.job)].filter(Boolean),s={a2:'CR',n:'NL'}[k];
 if(!v){const no=k!=='a2'&&ONAMES.filter(av).length<2?'One unloading place has to stay on.':J.some(j=>k==='a2'?j.lp==='CR'&&(j.st||0)<2:j.to===k)?`A beer order still needs ${TAG[k]}. Switch it off after the delivery.`:s&&trains.some(t=>t.on&&(t.st===s||k==='a2'&&t.st==='CM'||[...t.path,...(t.q||[])].some(e=>e[0]===s)))?'A train is in that siding. Try again in a moment.':'';if(no){mark();return say(no)}}
 act[k]=v;graph();show();say(`${TAG[k]} (${NAME[k]}) is ${v?'on':'off'}.`)}
function setPhase(n){""")
r("cur.job={n:++no,to:'',st:0,t0:T0};","assign(cur,{n:++no,to:firstU(),t0:T0});")
r("else if(!o.job&&wait.length)o.job={...wait.shift(),st:0}}","else give()}")
r("$('order').addEventListener('click',()=>ord(''));$('order2').addEventListener('click',()=>ord('d'));\n['b','c'].forEach(k=>$('d-'+k).addEventListener('click',()=>{place=k;show()}));","for(const [k,x,y] of [['b',842,225],['c',610,404],['d',290,436],['a2',822,357],['n',822,421]]){const w=mk('g',{class:'sw',id:'sw-'+k,role:'switch',tabindex:0,'aria-label':`${TAG[k]}, ${NAME[k]}`,transform:`translate(${x} ${y})`},$('sws'));mk('rect',{class:'hit',x:-7,y:-4,width:38,height:20,rx:3},w);mk('rect',{class:'tr',width:24,height:12,rx:6},w);mk('circle',{cx:6,cy:6,r:4},w)}\nONAMES.forEach(k=>$('or-'+k).addEventListener('click',()=>ord(k)));\nObject.keys(MINP).forEach(k=>{$('el-'+k).addEventListener('change',e=>setAct(k,e.target.checked));const w=$('sw-'+k);w.addEventListener('click',()=>setAct(k,!act[k]));w.addEventListener('keydown',e=>{if(e.key===' '||e.key==='Enter'){e.preventDefault();setAct(k,!act[k])}})});")
r("filter(k=>k!=='WB'&&k!=='L3'&&f(k))","filter(k=>!/^(L3|CR|NL)$/.test(k)&&f(k))")
r("Object.keys(P).filter(k=>k!=='WB').sort","Object.keys(P).filter(k=>!/^(CR|NL)$/.test(k)).sort")
r("['Working turnouts',0,4,12]","['Working turnouts',2,8,16]")
r("setRun,show,setPhase,","setRun,show,setPhase,setAct,act,av,graph,")
# ---- html
cut('<g class="ph2"><path class="opt2" d="M891.4 330','\n<g id="spots">','<g class="ph2"><path class="opt2 ga2" d="M891.4 330 C891.4 340 871 343 871 353 V361 C871 371 891.4 374 891.4 384"/><path class="opt2 gne" d="M891.4 386 C891.4 396 871 399 871 409 V417 C871 427 891.4 430 891.4 440"/></g>')
cut('<g id="spots">','\n<g id="tracks">','''<g id="spots"><rect x="847" y="121.6" width="24" height="12.4" rx="1" class="fr0"/><text x="859" y="130.6" text-anchor="middle" style="font-size:7.6px">Fridge</text>
<g class="pl" id="g-a"><rect x="829" y="121.6" width="14" height="12.4" rx="1"/><text x="836" y="132" text-anchor="middle">A</text><text x="811" y="184" style="font-size:9px">ELEV-LOAD-01</text></g>
<g class="pl" id="g-b"><rect x="870.5" y="205" width="13" height="14" rx="1"/><text x="877" y="216.2" text-anchor="middle">B</text><text x="866" y="209" text-anchor="end" style="font-size:8.6px">ELEV-UNLOAD-01</text><text x="866" y="220" text-anchor="end" style="font-size:8.6px">BOS-01</text></g>
<g class="pl" id="g-c"><rect x="573" y="396.5" width="13" height="13" rx="1"/><text x="579.5" y="407.2" text-anchor="middle">C</text><text x="610" y="399" style="font-size:8.6px">ELEV-UNLOAD-03</text></g>
<g class="pl" id="g-d"><rect x="296.5" y="390.5" width="11" height="13" rx="1"/><text x="302" y="401.2" text-anchor="middle">D</text><text x="302" y="419" text-anchor="middle" style="font-size:8.6px">ELEV-UNLOAD-02</text></g>
<g class="pl ph2" id="g-a2"><rect x="850.5" y="350" width="15" height="14" rx="1"/><text x="846" y="341" text-anchor="end" style="font-size:9.5px">Creston, optional</text><text x="846" y="352" text-anchor="end" style="font-size:8.6px">ELEV-LOAD-02</text></g>
<g class="pl ph2" id="g-n"><rect x="850.5" y="406" width="15" height="14" rx="1"/><text x="846" y="405" text-anchor="end" style="font-size:9.5px">Nelson, optional</text><text x="846" y="416" text-anchor="end" style="font-size:8.6px">ELEV-UNLOAD-04</text></g></g>''')
cut('<g id="l-c">','\n<g id="train">','<g id="sws"></g>')
r('<button type="button" id="order">ELEV-UNLOAD-01</button><button type="button" id="order2" disabled>ELEV-UNLOAD-02</button>','<button type="button" id="or-b">ELEV-UNLOAD-01</button><button type="button" id="or-d">ELEV-UNLOAD-02</button><button type="button" id="or-c">ELEV-UNLOAD-03</button><button type="button" id="or-n">ELEV-UNLOAD-04</button>')
opt=lambda k,t:f'<label class="opt"><input type="checkbox" id="el-{k}">{t}</label>'
cut('<div><h3>Unloading place for beer orders</h3>','\n</div></div><div class="in legbox">','<div><h3>Beer elevators: switch each place on or off</h3><div class="route" id="els"><label class="opt"><input type="checkbox" checked disabled>ELEV-LOAD-01, at A</label>'+opt('a2','ELEV-LOAD-02, at Creston')+opt('b','ELEV-UNLOAD-01, at B')+opt('d','ELEV-UNLOAD-02, at D')+opt('c','ELEV-UNLOAD-03, at C')+opt('n','ELEV-UNLOAD-04, at Nelson')+'</div></div>')
# ---- css
r("body:not([data-c]) #signals .xc,body:not([data-c]) .bl.xc{display:none}body:not([data-c]) #tk-WB{stroke-dasharray:3 9;opacity:.7}","body:not([data-a2]) .a2,body:not([data-ne]) .ne,body:not([data-kn]) .kn,[data-a2] .ga2,[data-ne] .gne{display:none!important}.sw{cursor:pointer}.sw .hit{fill:#fff;fill-opacity:.01;stroke:none}.sw .tr{fill:#fff;stroke:#8f9094;stroke-width:1.4}.sw circle{fill:#8f9094;transition:transform .2s ease}.sw[aria-checked=true] .tr{fill:var(--blue);stroke:var(--blue)}.sw[aria-checked=true] circle{fill:#fff;transform:translateX(12px)}.sw:focus{outline:none}.sw:focus-visible .hit{stroke:var(--blue);stroke-width:1.6}.dim{opacity:.45}")
r("#spots rect{fill:#8c8d91;fill-opacity:.1;stroke:#a9aaae;stroke-width:1.5}","#spots rect{fill:#8c8d91;fill-opacity:.1;stroke:#a9aaae;stroke-width:1.5}#spots .pl rect{stroke-dasharray:4 4;fill-opacity:.04}#spots .pl text{fill:#7d7e83}")
cut("#spot-d rect{","\n","#spots .use:not(.hot) text{fill:var(--blue)}#spots .use:not(.hot) rect{stroke:var(--blue);stroke-dasharray:none;fill:var(--blue);fill-opacity:.08}#spots .hot text{fill:var(--red)}#spots .hot rect{fill:var(--red);stroke:var(--red);stroke-dasharray:none;fill-opacity:.12}")
r("SA=at0('WT',829,147.5)","SA=at0('WT',836,147.5)")
# ---- words
r('<text x="838" y="246" class="rm"','<text x="836" y="253" class="rm"');r('<text x="838" y="260" class="rm"','<text x="836" y="266" class="rm"')
r("D is a second place for unloading in Phase 3. C, Creston and Nelson are only possible options.","A small bypass at A lets other trains go around a beer train that waits there. D is a second place for unloading in Phase 3. C, Creston and Nelson are possible options. Each place has its own switch.")
r("<li>Unloading at C is only a possible option. It would add a bypass with two more turnouts.</li>","<li>At the fridge a small bypass lets other trains go around a beer train that waits or loads at A.</li><li>Phase 2 has a siding at C, so two trains can stand side by side there.</li><li>Every loading and unloading place has its own switch and its own elevator tag. Any mix can be on, and each beer goes to the place it was ordered for.</li><li>Unloading at C, loading at Creston and unloading at Nelson are possible options. Creston and Nelson each need a siding with two more turnouts.</li>")
r("If another train comes up behind it, it makes a lap to let that train pass.","The other trains use the bypass.")
r("<b>D</b> unloading at the offices, in Phase 3. <b>C</b> is only a possible option","<b>D</b> unloading at the offices, in Phase 3. <b>C</b> unloading, a possible option. Dashed means switched off")
r("They can come in any phase from Phase 2</span>","Switch them on in the map, from Phase 2</span>")
r("D, by the offices, follows in Phase 3. C, Creston and Nelson are only possible options.","D, by the offices, follows in Phase 3. Unloading at C, Creston and Nelson are only possible options.")
io.open(p,'w',encoding='utf-8',newline='\n').write(h)
