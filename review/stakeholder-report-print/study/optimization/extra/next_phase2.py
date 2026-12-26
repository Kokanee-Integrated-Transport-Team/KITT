# ---- Phase 2 with the look-ahead planner of Phase 3: the same graph without the offices. PAR.p2=0: the older step-by-step logic
sub("arnd:0,r2:0,slot2:0,","arnd:0,p2:1,r2:0,slot2:0,")
sub("for(const k in GONE){delete LK[k];","for(const k of [...Object.keys(GONE),...(phase===2&&P2()?['ARRS','SM','SS','UT','NM','NS']:[])]){delete LK[k];")
sub("function put(t){","const P2=()=>phase===2&&!!PAR.p2;let late=[],lateT=0;\n// trains that still have to come onto the track after a change of phase: tried again until there is room\nfunction addLate(){lateT=T0;late=late.filter(t=>{if(!t.on)t.on=put(t);return !t.on});dirty=1;if(!cur.on)cur=trains.find(t=>t.on)||cur;give();show()}\nfunction put(t){")
sub("t.dir=mix||way>0;","t.dir=P2()?way>0:mix||way>0;"); sub("berth1(t,false)||berth1(t,true)}","berth1(t,false)||berth1(t,P2()?way>0:true)}")
sub("if(phase===3&&!mix)settle();","if((phase===3||P2())&&!mix)settle();if(mix&&late.length&&T0-lateT>3000)addLate();")
sub("function settle(){const R=trains.filter(t=>t.on&&t.id!=='pa'&&!t.crOn),pa=trains[3],T=[...R,pa],","function settle(){const R=trains.filter(t=>t.on&&t.id!=='pa'&&!t.crOn),S2=phase===2,pa=S2?late.find(t=>!beer(t)):trains[3],T=pa?[...R,pa]:R,")
sub("for(const l of ['kitchen','whole'])for(const w of [0,1])","for(const l of S2?['kitchen','w']:['kitchen','whole'])for(const w of [0,1])")
sub("for(const pp of ['NM','NS']){if(","for(const pp of S2?[pa?'S1':'']:['NM','NS']){if(pp&&(")
sub("R.some(t=>t.path.some(e=>e[0]===pp)))continue;","R.some(t=>t.path.some(e=>e[0]===pp))))continue;")
sub("has([...pick.map(p=>p.to),pp].join()))continue;","has([...pick.map(p=>p.to),...(pp?[pp]:[])].join()))continue;")
sub("if(body.some(b=>b.includes(pp+0)||b.includes('P2')))continue;","if(pp&&body.some(b=>b.includes(pp+0)||!S2&&b.includes('P2')))continue;")
sub("if(want){want=false;pa.on=put(pa)}show();return true}","if(S2){want=false;addLate()}else if(want){want=false;pa.on=put(pa)}show();return true}")
sub("if(n===3&&!back){if(in2)b2.on=put(b2);if(f1)fr.on=put(fr);want=true}","""late=[];if(n===3&&!back&&mix){want=false;late=[pa]}else if(n===3&&!back){if(in2)b2.on=put(b2);if(f1)fr.on=put(fr);want=true}
 else if(P2()&&!back){if(pa.on)off(pa);want=false;if(mix){for(const t of trains)if(t.on&&(t.crOn||t.turn||![...t.path,...t.q].every(e=>!OFF.test(e[0]))||!SD.includes(t.st)||!beer(t)&&t.dir!==way>0)){off(t);late.push(t)}const T=crew();if(T.length&&!safeSet(T,T.map(t=>t.dir)).has(T.map(t=>t.st).join()))for(const t of T){off(t);late.push(t)}late.sort((a,b)=>beer(a)-beer(b));addLate()}else{want=trains.some(t=>t.on);late=[...(f1?[fr]:[]),...(in2?[b2]:[])];if(!want){mix=true;addLate()}}}""")
sub("const ok=(t.dir!==false)===way>0&&!t.turn&&","const ok=(t.dir!==false)===way>0&&!t.turn&&!t.rev&&")
sub("}else{t.crOn=0;t.go=0;t.on=false;drop(t);","}else{late=late.filter(q=>q!==t);t.crOn=0;t.go=0;t.on=false;drop(t);")
sub("$('turn').hidden=phase!==3||!sel||!cur.on","$('turn').hidden=!mix||!sel||!cur.on||!beer(cur)&&(!LTURN||phase<3)")
# the second beer train of Phase 2 stands by beside C (PAR.sb2=1) or runs laps (0)
sub("lap:(t!==home&&","lap:!(phase===2&&PAR.sb2&&b&&!t.job&&!t.rm)&&(t!==home&&")
sub("window.kittTest={roomNeed,","window.kittTest={setup,P2,late:()=>late,roomNeed,"); sub("want:()=>want,","want:()=>want||late.length>0,")
m=re.search(r"\?\[goal\(t,w,LX\(w\),([^\[\]]*?),\.25\)\]:\[\]\)",h); assert m
sub(m.group(0),m.group(0)[:-4]+":phase===2&&PAR.sb2&&!rm&&!av('c')&&t!==home&&t!==home2&&!GONE.WB?[{s:'WB',at:{true:len.WB-ends.WB[3]-10,false:len.WB-ends.WB[1]-10},dw:0,w:.1}]:[])")
sub("if(t.L>60)return t.loop!=='w';","if(t.L>60)return t.loop!=='w'&&roomNeed();")
sub("wish=t=>auto&&!t.rt?'whole':t.loop","allL=()=>phase===2?'kitchen':'whole',wish=t=>auto&&!t.rt?allL():t.loop"); sub("&&wish(t)==='whole'","&&wish(t)===allL()"); sub("L=t.rt?t.loop:auto?'whole':t.loop","L=t.rt?t.loop:auto?allL():t.loop")
# Phase 2 has one long train only: it rests until PAR.slot2 seconds after its last start, however long that is
sub("Math.min(goT,T0-65e4*slotS()/1000)","Math.min(goT,T0-(phase===2?2e5:65e4)*slotS()/1000)")
# Phase 2: the only standing place of FREIGHT-01 is S1, on the single track by the kitchen. A beer train at Creston or Nelson passes it while FREIGHT-01 is on its lap, so for the proof S1 does not block the way for good
sub("const E=St.map(P=>{const r=[];P.forEach((s,i)=>{for(const m of hops(T[i],s,Ds[i]))if(!m.w&&okMove(P,i,m)){const Q=[...P];Q[i]=m.to;r.push([ix.get(keyOf(Q)),i])}});return r})","const R2=P2()&&!!PAR.rlx&&(av('a2')||av('n')),E=St.map(P=>{const r=[],lg=R2&&P.some((q,j)=>q==='S1'&&T[j].L>60&&hops(T[j],'S1',Ds[j]).some(m=>!m.w&&okMove(P,j,m))),put=(i,to)=>{const Q=[...P];Q[i]=to;const z=ix.get(keyOf(Q));if(z!==undefined)r.push([z,i])};P.forEach((s,i)=>{for(const m of hops(T[i],s,Ds[i]))if(!m.w){if(okMove(P,i,m))put(i,m.to);else if(lg&&T[i].L<60&&m.to==='S1'&&m.via.every(v=>!P.includes(v)))for(const n of hops(T[i],'S1',Ds[i]))if(!n.w&&okMove(P,i,n))put(i,n.to)}});return r})")
sub("arnd:0,p2:1,","arnd:0,rlx:1,p2:1,"); sub("const K0=KP()+T.map(","const K0=KP()+PAR.rlx+T.map(")
# Phase 2: an idle beer train does not end its way on the single track by the kitchen, where FREIGHT-01 would shut it in
sub("else if(t.lap)c+=t.w*Math.max(0,H-s.rdy)});return c}","else if(t.lap)c+=t.w*Math.max(0,H-s.rdy);if(t.nopark&&s.gi>=t.goals.length&&t.nopark.includes(s.s))c+=t.np||20});return c}")
sub("lap:!(phase===2&&PAR.sb2","nopark:P2()&&b&&!(t.goals0)?['NW','CM','S1']:null,lap:!(phase===2&&PAR.sb2")
