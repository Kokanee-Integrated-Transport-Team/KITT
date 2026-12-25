import io,re
f='variants.py'; h=io.open('turn/variants_before.py',encoding='utf-8').read(); 
def sub(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:120]); h=h.replace(a,b)
sub("[--add S2]","[--add S2,TB,TS | S2,CO] [--lt 1]")
sub("Siding that can be added:       S2 kitchen south siding, beside the Nelson Line south of the kitchen, long enough for a full FREIGHT-01 or PASS-01",
"""Track that can be added:        S2 kitchen south siding, beside the Nelson Line south of the kitchen, long enough for a full FREIGHT-01 or PASS-01
                                TB turn-back leg and short cut-off past the wellness room (1.71 m, 2 turnouts, from Phase 2)
                                TS turn-back leg at the arrival, arrival bend redrawn (1.50 m, 2 turnouts, Phase 3)
                                CO long cut-off past the wellness room (8.26 m, 2 turnouts, from Phase 2). It crosses TB as drawn: never both. It cannot turn a train
With TB or TS a counter-clockwise train can turn back to clockwise (Phase 3). VAR.lt=1 (--lt 1): long trains may use the new turns too; NEEDS THE TWO REVERSING DISTRICTS.""")
sub("ADD=['S2']","ADD=['S2','TB','TS','CO']")
sub("S2='M891.4 440 V458.6","""# with TB everything between Creston and the south corner starts 0.15 m (5.4 units) further south; with TS the turnout at the end of S1 stands 6 units further east
GEO=r'''const ADDS=VAR.add,HASS=k=>ADDS.includes(k),ONTB=HASS('TB'),ONTS=HASS('TS'),ONCO=HASS('CO'),HASCO=ONCO&&!P.CO,CCW=ONTB||ONTS,LTURN=VAR.lt?1:0,COMP={},OV={TC:'N2',WS:'WC'},KEYS={TB:1,L3:1,TSL:1};
if(ONTB&&ONCO)throw Error('TB and CO cross each other');
for(const k of ['CO','S3','A2','SC','WP','LS'])if(P[k]&&!HASS(k))GONE[k]=1;Object.assign(MAINOF,{CO:'N1',A2:'ARRS',S3:'CM',SC:'L1',WP:'L1',LS:'N1'});
if(ONTB){Object.assign(P,{N2:'M852 296 H796',E1:'M891.4 264 V335.4',CM:'M891.4 335.4 V389.4',CR:'M891.4 335.4 C891.4 345.4 871 348.4 871 358.4 V366.4 C871 376.4 891.4 379.4 891.4 389.4',E2:'M891.4 389.4 V391.4',NW:'M891.4 391.4 V445.4',NL:'M891.4 391.4 C891.4 401.4 871 404.4 871 414.4 V422.4 C871 432.4 891.4 435.4 891.4 445.4',S1:P.S1.replace('M891.4 440','M891.4 445.4')});if(P.S2)P.S2=P.S2.replace('M891.4 440','M891.4 445.4');P.NX='M891.4 264 Q891.4 296 862 296 H852';P.TB='M852 296 A39.4 39.4 0 0 1 891.4 335.4'}
if(HASCO)P.CO='M608 296 H612 C627 296 637 308 652 308 H869.4 A22 22 0 0 1 891.4 330';
if(ONTS){P.S1=P.S1.replace('H586','H592');if(P.S2)P.S2=P.S2.replace('H616 C603 478.8 599 469.8 586 469.8','H622 C609 478.8 605 469.8 592 469.8');P.WLOW='M592 469.8 A24 24 0 0 1 568 446';P.ARA='M592 469.8 A24 24 0 0 0 568 493.8 V500';P.ARRS='M568 500 A35.75 35.75 0 0 1 496.5 500 V414.8 Q496.5 386.2 468 386.2 H452';P.TSL='M568 446 V500'}
if(ONTB){P.TC='M725 296 H852 A39.4 39.4 0 0 1 891.4 335.4';COMP.TC=[['L3',true],['N2',false],['TB',true]]}
if(ONTS){P.WS='M568 352 V500';COMP.WS=[['WJ',false],['WC',false],['TSL',true]]}
'''
ENDS=r'''
if(ONTB){ends.N2=['T2',8,'TL',10];ends.NX=['TE',40,'T2',20];ends.E1=['TE',40,'K1',24];ends.TB=['T2',30,'K1',32];ends.TC=['TW',36,'K1',26];if(GONE.CR)ends.CM[1]=3}
if(HASCO){ends.N1[1]=28;ends.E1[3]=Math.max(ends.E1[3],20);ends.CO=['WY',28,'K1',24];if(GONE.CR)ends.CM[1]=3}
if(ONTS){ends.WLOW=['TS',20,'CS',20];if(GONE.WB)ends.WC[1]=3;ends.ARA=['TS',20,'T5',26];ends.ARRS=['T5',10,'P3',ends.ARRS[3]];ends.TSL=['CS',24,'T5',26];ends.WS=['WY',3,'T5',26]}'''
S2='M891.4 440 V458.6""")
sub("def patched(h):\n","""def flat(h,show=''):
    \"\"\"The final page of map-95 carries its proposals ('blocks', 'track') as text replacements that it applies to its own code when one is chosen. Here the chosen one is built in (none: the standard page) and the switching code goes, so that there is one plain page to patch.\"\"\"
    m=re.search(r'const PROP=(\{.*?\}),TXT=',h,re.S)
    if not m: assert not show,'this page has no proposals'; return h
    P=json.loads(m.group(1).replace('<\\\\/','</')); a=h.rfind('<script>',0,m.start()); b=h.index('</script>',m.end())+9; h=h[:a]+h[b:]
    h=re.sub(r'<script>window\.KITT0=[^<]*</script>\\s*','',h)
    if show:
        s=[(x.start(1),x.end(1)) for x in re.finditer(r'<script>(.*?)</script>',h,re.S)]; k=next(i for i,(p,q) in enumerate(s) if 'const KittDispatch=' in h[p:q]); T=[h[s[k][0]:s[k][1]],h[s[k+1][0]:s[k+1][1]]]
        nl=lambda x:x.replace('\\r\\n','\\n').replace('\\n','\\r\\n') if '\\r\\n' in h else x
        for i,x,y in P[show]:
            if x not in T[i]: x,y=nl(x),nl(y)
            assert x in T[i],('proposal does not fit',x[:100]); T[i]=T[i].replace(x,y)
        h=h[:s[k][0]]+T[0]+h[s[k][1]:s[k+1][0]]+T[1]+h[s[k+1][1]:]
    return h

def patched(h,show=''):
    h=flat(h,show)
""")
# geometry goes in right after S2 is known; ends after the ends
sub("const ON2=!!P.S2&&!GONE.S2;\nconst KIT=/^(N1|L[13]|E[12]|C[MR]|NW|NL|S1|S2|\"\"\"%S2)","const ON2=!!P.S2&&!GONE.S2;\n\"\"\"%S2+GEO+\"\"\"const KIT=/^(N1|L[13]|E[12]|C[MR]|NW|NL|S1|S2|TB|TC|CO|\"\"\")")
sub("ends.S1=['JC',28,'TS',27]}}\"\"\"+h[m.end():]","ends.S1=['JC',28,'TS',27]}}\"\"\"+ENDS+h[m.end():]\n"+r'''    # ---- a through section is made of the real blocks and turnouts it runs over. A train takes it in one piece, up to the block after it (the planner knows no stopping point inside a section)
    sub("c.forEach(q=>{const u=Math.floor(q.a)","if(COMP[k]){c.length=0;let x=0;for(const [s,f] of COMP[k]){for(const q of f?chunks[s]:[...chunks[s]].reverse())c.push({a:x+(f?q.a:len[s]-q.b),b:x+(f?q.b:len[s]-q.a),r:[...q.r],t:1});x+=len[s]}c[c.length-1].b=L}c.forEach(q=>{const u=Math.floor(q.a)")
    sub("if(!q.t&&k!=='WX')","if(!q.t&&k!=='WX'&&!COMP[k])"); h,c=re.subn(r"OFF=/\^\(","OFF=/^(ARA|TSL|WS|",h); assert c==1,'OFF'
    sub("['h2','N2',13]","['h2',ONTB?'NX':'N2',13]"); sub("/^(N2|L2|W[ETWAQX])$/","/^(N2|NX|L2|W[ETWAQX])$/",n=0); sub("/^(L[12]|N2|W[WATQXE])$/","/^(L[12]|N[2X]|W[WATQXE])$/")
    # ---- turning: a link turns the train only while its turnout to the other direction is still ahead of it. w=2: one of the new turns, for a long train only with VAR.lt
    sub("w:g.some(e=>e[0]==='WYE')?1:0","w:l.w&&g.some(e=>e[0]==='WYE'||e[0]==='TB'||e[0]==='L3'||e[0]==='TSL')?l.w:0")
    GO="if(w&&n.w||(%s?via.filter(v=>v===n.b).length>(w||n.w?1:0):via.includes(n.b))||n.w===2&&%s>30&&!%s||%s>30&&n.b==='N2'&&!%s)continue"
    sub("if(w&&n.w||via.includes(n.b)||L>30&&n.b==='N2')continue",GO%("K.lt&&L>30","L","K.lt","L","K.lt")); sub("if(f)out.push({to:n.b,d:n.d,via,g:G,w:W,lv})","if(f&&!(L>30&&!W&&via.includes('N2')))out.push({to:n.b,d:n.d,via,g:G,w:W,lv})")
    sub("if(n.b!==s)go(n.b,n.d,[...via,n.b],G,W,lv+(f?1:0))","if(n.b!==s&&!(K.lt&&L>30&&W&&f))go(n.b,n.d,[...via,n.b],G,W,lv+(f?1:0))"); sub("speed:MPH*1000}","lt:LTURN,prune:CCW||ONCO?(VAR.prune===undefined?250:VAR.prune):0,speed:MPH*1000}")
    sub("else if(m.w)v=-50;","else if(m.w)v=K.prune?-50+pr(t,m,s.h,s.s,s.d,G).T/10:-50;")   # of several ways to turn the shorter one first
    # faster, same answers: what a train may do next depends only on where it stands, so it is worked out once per plan instead of once per node of the search (proof: turn/speed.py, all runs identical)
    sub("const cand=(N,i)=>{const t=T[i],s=N.tr[i],G=t.goals[s.gi],M=","const CM=new Map,LM=new Map;const cand=(N,i)=>{const s=N.tr[i];if(s.rdy>H&&!T[i].goals[s.gi])return[];const k=i+s.s+(s.d?1:0)+(s.past?1:0)+(s.td?1:0)+(s.ok?1:0)+s.gi+'|'+s.h;let v=CM.get(k);if(!v)CM.set(k,v=cand0(N,i));return v},cand0=(N,i)=>{const t=T[i],s=N.tr[i],G=t.goals[s.gi],M=",opt=True)
    sub("const M=G?direct(t,s,G):moves(t.len,s.s,s.d).filter(m=>!m.lv&&!m.w&&!(t.avoid&&t.avoid[m.to]>50));","const lk=G?0:i+s.s+(s.d?1:0),M=G?direct(t,s,G):LM.get(lk)||(LM.set(lk,moves(t.len,s.s,s.d).filter(m=>!m.lv&&!m.w&&!(t.avoid&&t.avoid[m.to]>50))),LM.get(lk));",opt=True)
    # the list of blocks ahead of a train is asked for by every other train at every step; it only changes when that train moves or gets a new plan
    sub("function ahead(t,far,G=mix){","function ahead(t,far,G=mix){if(!G||far!==1e9)return ahead0(t,far,G);const p=t.path,q=t.q,m=t.mA;if(m&&m.h===t.h&&m.p===p&&m.a===p.length&&m.b===p[0]&&m.q===q&&m.c===q.length&&m.d===q[0]&&m.L===t.L)return m.o;const o=ahead0(t,far,G);t.mA={h:t.h,p,a:p.length,b:p[0],q,c:q.length,d:q[0],L:t.L,o};return o}\nfunction ahead0(t,far,G){",opt=True)
    sub("for(const c of ahead(q,1e9))for(const r of c.r)if(!(first[r]<=c.n))first[r]=c.n;","{const A=ahead(q,1e9);if(!A.F){const m=new Map;for(const c of A)for(const r of c.r)if(!(m.get(r)<=c.n))m.set(r,c.n);A.F=[...m]}for(const [r,n] of A.F)if(!(first[r]<=n))first[r]=n}",opt=True)
    # more track gives the planner thousands of ways from one place to another. Ways through three or more places that are longer than the shortest one by more than K.prune units (45 s) are left out, and of the ways through four or more places those that use more than two sidings; the planner still reaches the same places in steps
    sub("})(s,d,[],[],0,0);return q[k]=out}","})(s,d,[],[],0,0);if(K.prune){const B={},n=m=>m.g.reduce((a,e)=>a+K.len[e[0]],0);const zz=m=>m.to+m.d+(m.w?'w':'');for(const m of out){m.n=n(m);const z=zz(m);if(!(B[z]<=m.n))B[z]=m.n}const sd=m=>m.via.filter(v=>/^(WQ|WB|SS|NS|CR|NL|S2)$/.test(v)).length;return q[k]=out.filter(m=>m.lv<3&&!m.w||m.n<=B[zz(m)]+K.prune&&(m.lv<4||sd(m)<=2))}return q[k]=out}")
    sub("if(w&&n.w||via.includes(n.b)||t.L>30&&n.b==='N2')continue",GO%("LTURN&&t.L>30","t.L","LTURN","t.L","LTURN")); sub("if(fits(t,n.b))out.push({to:n.b,d:n.d,via,g:G,w:!!W});","if(fits(t,n.b)&&!(t.L>30&&!W&&via.includes('N2')))out.push({to:n.b,d:n.d,via,g:G,w:!!W});")
    sub("return r},HC={}","return[...r.filter(m=>!GONE[m.b]),...turns(s,d)]},HC={}")
    # nobody may stand on a place that lies under the way of another train (through sections run over N2 or over C)
    sub("okMove=(P,i,m)=>P.every((q,j)=>j===i||q!==m.to&&!m.via.includes(q))","okMove=(P,i,m)=>{const x=m.x||(m.x=CCW?[...m.via,...m.g.map(e=>OV[e[0]]).filter(Boolean)]:m.via);return P.every((q,j)=>j===i||q!==m.to&&!x.includes(q))}")
    sub("if(s==='WYE'&&t.turn===1)t.turn=2","if(t.turn===1&&(s==='WYE'?!(ONTS&&(e[1]?t.q[0]&&t.q[0][0]==='WS':t.path.length>1&&t.path[t.path.length-2][0]==='WS')):CCW&&KEYS[s]))t.turn=2")
    sub("if(t.turn===2&&!t.path.some(e=>e[0]==='WYE')&&![...t.path,...t.q].some(e=>e[0]==='WYE'))","if(t.turn===2&&(CCW?!t.path.some(e=>KEYS[e[0]])&&!t.path.concat(t.q).some((e,i,a)=>i&&e[1]!==a[i-1][1]):!t.path.some(e=>e[0]==='WYE')&&![...t.path,...t.q].some(e=>e[0]==='WYE')))")
    sub("has turned at Fort Langley and now runs counter-clockwise.","has turned and now runs ${t.dir!==false?'clockwise':'counter-clockwise'}.",opt=True); sub("if(!t.dir)return say(","if(!t.dir&&!CCW)return say("); sub("!!cur.turn||!cur.dir","!!cur.turn||!cur.dir&&!CCW",n=0)
    sub("function pair(){","""function pair(){if(CCW&&auto&&!noTurn&&phase===3&&!tour&&!orders()&&T0-turnT>=60000){const T=crew(),n=T.filter(t=>t.dir===false).length;if(T.length>1&&!want&&!T.some(t=>t.turn||t.cr||t.free)&&n>Math.ceil(T.length/2)){const t=T.filter(t=>beer(t)&&t.dir===false).sort((a,b)=>(idle(a)?1:0)-(idle(b)?1:0))[0];if(t){turnT=T0;t.turn=1;t.tr=T0;dirty=1;chg.push({at:T0,m:`${t.nm} turns back to clockwise so that trains run both ways.`});mark();return}}}""")
    sub("turn:t.turn===1?.06:0","turn:t.turn===1&&!(CCW&&fix.some((e,i)=>i&&e[1]!==fix[i-1][1]))?.06*(CCW?1+Math.min(20,(T0-(t.tr||T0))/1.2e5):1):0")   # the way over the turn is already set: no second turn
    # ---- old step-by-step logic and speeds on the new track; long trains keep out of the wellness room where there is another way
    sub("if(s==='WQ')c+=a.A","if((ONTB||ONCO)&&t.L>60&&(s==='WT'||s==='WQ'))c+=4;if(ONTS&&t.L<60&&(/^N[MS]$/.test(p)&&s==='ARRS'||p==='ARRS'&&/^N[MS]$/.test(s)))c+=4;if(s==='WQ')c+=a.A")
    sub("never:t.job||b||auto&&O?null:NV[L]","never:(ONTB||ONCO)&&t.L>60&&auto&&!t.opt.has('well')?(O?null:[...NV[L],'WT','WQ']):t.job||b||auto&&O?null:NV[L]",opt=True)
    h,c=re.subn(r"FASTS=\[(?='\w+')","FASTS=[...(ONTB?['NX','TB','TC']:[]),...(ONCO?['CO']:[]),",h); assert c==1,'FASTS'
    h=re.sub(r"FAST2=\[(?='\w+')","FAST2=[...(ONTB?['NX','TB','TC','L3']:[]),...(ONCO?['CO']:[]),...(ONTS?['ARA','TSL','WS']:[]),",h)
    h,c=re.subn(r"PL=\{(?=\w+:')","PL={CO:'on the long cut-off',",h); assert c==1,'PL'
    sub("function step(t,dt){","function step(t,dt){if((ONTB||ONCO)&&!mix){const s=t.path[t.path.length-1][0];if(!/^(N1|C[MR]|WTOP)$/.test(s))t.old=0;else if(!t.old&&t.stall>60000&&cutWay(t))t.old=1}"); sub("const full=(t,g)=>{const e=","const full=(t,g)=>{if(cutWay(t))return false;const e="); sub("const r=R[s];if(!r)continue;","const r=R[s]||s==='TC'&&R.N2;if(!r)continue;")
    sub("const home=t=>phase===1||","const home=t=>ONCO&&cut(t)?'CO':phase===1||"); sub("z=p===2&&phase!==1&&t.loop!=='w'?'N1':home(t)","z=p===2&&phase!==1&&t.loop!=='w'?(ONCO&&cut(t,2)?'CO':'N1'):home(t)")''')
sub("if(e)e.style.display='none';if(HAS2){","if(e)e.style.display='none';for(const k in COMP)tie[k].style.display='none';{const L=(x,y,s,a)=>{const g=mk('text',{x,y,'text-anchor':a||'start',style:'font-size:9.5px'},$('ties').parentNode);g.textContent=s};if(ONTB){L(858,322,'TB','end');for(const e of document.querySelectorAll('.ga2,.gne'))e.style.translate='0 5.4px'}if(ONTS)L(561,492,'TS','end');if(ONCO)L(745,321,'Cut-off','middle');if(LTURN&&CCW)L(120,540,'Long trains turn too: needs the two reversing districts')}if(HAS2){")
sub("s of [...(HAS2?['S2']:[]),\\1'N1'","s of [...(HAS2?['S2']:[]),...(HASCO?['CO']:[]),\\1'N1'")
sub("""sub("const W=len.N1;for(const [s,a,b,c] of","for(let i""","""sub("s==='ARRS'?16:s==='N2'?48:al+5","s==='ARRS'&&!ONTS?16:s==='N2'&&!ONTB?48:al+5")
    sub("const W=len.N1;for(const [s,a,b,c] of","if(ONTS)for(const [f,o,r] of [[true,len.WJ+len.WC-ends.WC[1]-5,'CS'],[false,len.TSL+len.WC-ends.WC[3]-5,'CN']])sig.push({s:'WS',f,r,o,e:mk('g',{},$('signals'))});for(let i""")
sub("&&!GONE[k]&&f(k))","&&!GONE[k]&&!COMP[k]&&f(k))"); sub(".test(k)&&!GONE[k])\",opt=True)",".test(k)&&!GONE[k]&&!COMP[k])\",opt=True)")
# graph
sub('function graph(){graph0();if(HAS2){','''function graph(){graph0();const KX=Object.entries(LK.WE).filter(([b,p])=>b!=='N2'&&!GONE[b]);if(ONTB){for(const [b,p] of KX)LK.N1[b]=['TC',...p.slice(1)];LK.WE.N2=['NX','N2']}if(HASCO){for(const a of['NM','NS'])LK[a].CO=['NB','NA','CO'];for(const a of['WC','WB'])LK[a].CO=['WJ','WTOP','CO'];LK.CO=Object.fromEntries(KX.map(([b,p])=>[b,p.slice(1)]))}if(ONTS){LK.S1.ARRS=['ARA','ARRS'];for(const a of['NM','NS'])LK[a].ARRS=['NB','WYE','WS','ARRS']}if(HAS2){''')
sub("for(const k in GONE){delete LK[k];for(const a in LK)delete LK[a][k]}","for(const k in GONE){delete LK[k];for(const a in LK){delete LK[a][k];for(const b in LK[a])if(LK[a][b].includes(k))delete LK[a][b]}}")
sub("\nfunction graph0(){\"\"\")",r'''
// the new turns, all forward: over TB and L3 at the wellness room, over TS at the arrival. s, d: where the train stands and which way it runs
function turns(s,d){const r=[],P2=(k,f)=>k.map(x=>[x,f]);if(ONTB){const KX=Object.entries(LK.WE).filter(([b])=>b!=='N2');if(s==='N2'&&d)r.push({b:'N1',d:false,w:2,g:[['L3',false],['N1',false]]});if(s==='N1'&&d)r.push({b:'N2',d:false,w:2,g:[['L3',true],['N2',false]]});if(!d)for(const [b,p] of KX){if(s==='N2')r.push({b,d:true,w:2,g:[['TB',true],...P2(p.slice(1),true)]});if(s===b)r.push({b:'N2',d:true,w:2,g:[...P2(p.slice(1,-1).reverse(),false),['TB',false],['N2',true]]})}}
 if(ONTS&&!d){if(s==='WC'||s==='WB')r.push({b:'ARRS',d:true,w:2,g:[['TSL',true],['ARRS',true]]});if(s==='ARRS')for(const b of['WC','WB'])if(!GONE[b])r.push({b,d:true,w:2,g:[['TSL',false],[b,true]]})}return r}
function graph0(){""")''')
# way of a train without a plan
a=h.index("function nxt(E,t,plain){if(!plain"); b=h.index("\nfunction nxt0(E,t,plain){\"\"\",1)")
h=h[:a]+r'''// cut: this train has no business in the wellness room and takes the way past it (from Phase 2)
function cut(t,plain){if(!(ONTB||ONCO)||phase<2||!t||!t.opt||t.opt.has('well'))return false;if(t.old)return false;if(t.L>60)return t.loop!=='w';const J=plain!==2&&t.job,Y=plain===1,ld=J?Y||J.st===0?J.lp:'':plain?'':idle(t);return!(ld==='WT'||J&&(Y||J.st===2)&&J.to==='b'||!J&&t.loop==='w'&&(plain||t.free||!beer(t)||tour))}
const cutWay=t=>{const e=t.path[t.path.length-1],x=e&&/^(N1|C[MR]|WTOP|NA)$/.test(e[0])&&!mix?nxt(e,t)[0]:'';return x==='TC'||x==='CO'};
function nxt(E,t,plain){if(!plain&&!mix&&t.lk&&t.lk[0]===E)return[t.lk[1],E[1]];let e=E[0],f=E[1];
 if(CCW||ONCO){if(e==='WYE')return[f&&ONTS?'WS':f?'WJ':'NB',f&&!ONTS?false:f];if(f){if(e==='NX')return['N2',f];if(e==='ARA'||e==='WS'||e==='TSL')return['ARRS',f];if(e==='TC'||e==='TB'||e==='CO')e='E1';if(e==='L3')return['N2',false]}else{if(e==='TC'||e==='L3')return['N1',f];if(e==='CO')e='N1';if(e==='NX')return['WE',f];if(e==='ARA')e='ARRS';else if(e==='ARRS'&&ONTS)return['ARA',f];if(e==='TB')return['N2',true];if(e==='WS')return['WYE',f];if(e==='TSL')return['WC',true]}}
 const n=nxt0(e==='S2'?['S1',f]:e===E[0]?E:[e,f],t,plain);let s=n[0];
 if(CCW||ONCO){if(ONTB&&(s==='N2'&&f&&e==='WE'||s==='WE'&&e==='N2'))s='NX';if(ONTS&&s==='ARRS'&&f)s='ARA';if((s==='L1'&&e==='N1'&&f||s==='E1'&&!f)&&ONTB&&cut(t,plain))s='TC';if((s==='N1'&&f||s==='E1'&&!f)&&ONCO&&cut(t,plain))s='CO'}
 return GONE[s]?[MAINOF[s],n[1]]:ON2&&s==='S1'&&t.by2&&!plain?['S2',n[1]]:[s,n[1]]}'''+h[b:]
sub("if(ON2&&!av.S2)av.S2=9;","if(ON2&&!av.S2)av.S2=9;if(t.L>60&&auto&&(CCW||ONCO)&&!t.opt.has('well')){av.WT=1500;av.WQ=1500}")
sub("...(HAS2?['S2']:[])\\1]:SD","...(HAS2?['S2']:[]),...(HASCO?['CO']:[])\\1]:SD")
sub("w:{N1:90,NW:90,NL:90,CM:90,CR:90,S1:90,S2:90,","w:{N1:90,NW:90,NL:90,CM:90,CR:90,S1:90,S2:90,CO:90,"); sub("'NL','S1','S2',\")","'NL','S1','S2','CO',\")")
sub("t.ct=0;t.fT=-1e9;t.lk=null;t.rs","t.ct=0;t.old=0;t.d0=0;t.fT=-1e9;t.lk=null;t.rs")
h=re.sub(r'\bt\.rs\b','t.cRs',h); h=re.sub(r'\bx\.rs\b','x.cRs',h); assert not re.search(r'\.rs\b',h)
sub("t.ct=0;t.old=0;t.d0=0;","t.ct=0;t.old=0;t.d0=0;t.can=t.ld=t.rest=t.thru=t.roam=0;t.rm=false;")
sub("homeT=home2=null;trains.forEach","homeT=home2=null;if(typeof portT!=='undefined')portT=null;trains.forEach")
sub("    # ---- the planner's goals","    h=re.sub("+'r"function resting\(t\)\{if\(t\.path\.some\(e=>e\[0\]===\'WE\'(?:\|\|e\[0\]===\'CO\')?\)\)",lambda m:"function resting(t){if(t.path.some(e=>/^(WE|TC|CO|WS)$/.test(e[0])))"'+",h)   # a long train rests after each lap, also after one past the wellness room
    # relay of the final page (PAR.slot): one long train runs, the other rests in a north siding. Where the north siding is not built it rests in the kitchen south siding, else in the south office siding; where neither is there, only one of them can rest
    sub(\"if(t.path.some(e=>e[0]==='WE'))t.thru=1;else if\",\"if(t.path.some(e=>/^(WE|TC|CO|WS)$/.test(e[0])))t.thru=1;else if\",opt=True) or sub(\"if(t.path.some(e=>e[0]==='WE'||e[0]==='CO'))t.thru=1;else if\",\"if(t.path.some(e=>/^(WE|TC|CO|WS)$/.test(e[0])))t.thru=1;else if\",opt=True)
    if sub(\"REST=/^(NM|NS)$/;\",\"RS2=!GONE.NS?'NS':ON2?'S2':!GONE.SS?'SS':'',REST=new RegExp('^(NM'+(RS2&&'|'+RS2)+')$');\",opt=True): sub(\"return me||(ot?ot==='NM'?'NS':'NM':t.id==='pa'?'NM':'NS')\",\"return me||(ot?ot==='NM'?RS2:'NM':t.id==='pa'?'NM':RS2)\"); sub(\"if(typeof portT!=='undefined')portT=null;\",\"if(typeof portT!=='undefined')portT=null;if(typeof tok!=='undefined'){tok='';goT=0}\")
    # ---- the planner's goals")
sub("window.kittTest={reach,","window.kittTest={turns,cut,COMP,CCW,LTURN,reach,")
sub("'load':o.get('load','A'),'unload'","'lt':int(o.get('lt',0)),'load':o.get('load','A'),'unload'")
io.open(f,'w',encoding='utf-8',newline='\r\n').write(h); print('ok')
