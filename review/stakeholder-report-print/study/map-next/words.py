# ---- words, buttons and drawing for the leg TB and the rule
def cut(a,b,new=''):
    global h
    i=h.index(a); j=h.index(b,i)+len(b); assert h.count(a)==1,a; h=h[:i]+new+h[j:]
cut('<div id="props"','Nothing here is on the parts list.</p></div>')
sub(' <strong id="props-h" style="color:#d0021b"></strong>','')
sub("lines","lines",h.count("lines"))
RULE='Beer rule from Phase 2: with no beer on order the long trains run full laps through the wellness room. As soon as a beer is on order they go around it.'
# the switch for long trains
sub('A loaded train waits at D</button>','A loaded train waits at D</button><button type="button" id="ltb" aria-pressed="false">Long trains turn too: needs the two reversing districts</button>')
sub("$('dm-a').addEventListener('click',()=>setAuto(true));","$('dm-a').addEventListener('click',()=>setAuto(true));const setLT=v=>{if(!v&&trains.some(t=>t.turn&&!beer(t)))return say('A long train is turning. Try again when it has turned.');LTURN=v?1:0;graph();dirty=1;$('ltb').setAttribute('aria-pressed',!!v);show();say(v?'Long trains may turn too. On the real layout this needs the two reversing districts. They are not built and have no price yet.':'Only the beer trains turn.')};$('ltb').addEventListener('click',()=>setLT(!LTURN));$('ltb').setAttribute('aria-pressed',!!LTURN);")
sub("setLT:v=>{LTURN=v?1:0;graph()},","setLT:v=>{LTURN=v?1:0;graph();dirty=1},")
sub("$('precan').hidden=phase!==3||!act.d;","$('precan').hidden=phase!==3||!act.d;$('ltb').hidden=!mix;")
# turning, both ways
sub('id="turn">Turn at Fort Langley<','id="turn">Turn train round<')
sub("cur.turn?`${cur.nm} is turning at Fort Langley`:cur.dir?`Turn ${cur.nm} at Fort Langley`:`${cur.nm} runs counter-clockwise`","cur.turn?`${cur.nm} is turning`:`Turn ${cur.nm} to ${cur.dir!==false?'counter-clockwise':'clockwise'}`")
m=re.search(r"\$\('turn'\)\.classList\.toggle\('held',(.*?)\);\$\('turn'\)\.setAttribute\('aria-pressed',(.*?)\);\$\('turn'\)\.hidden",h); assert m,'turn button'
sub(m.group(0),"$('turn').classList.toggle('held',!!cur.turn);$('turn').setAttribute('aria-pressed',!!cur.turn);$('turn').hidden")
m=re.search(r"say\(`\$\{t\.nm\} turns at the Fort Langley wye.*?`\)\}\)",h); assert m,'turn text'
sub(m.group(0),"say(`${t.nm} turns as soon as the way is clear, ${phase===3&&t.dir!==false?'at the Fort Langley wye or ':''}over the new leg TB in the lounge. The other trains make room, which can take a few minutes.`)})")
sub("return'Turns at Fort Langley as soon as the way is clear'","return'Turns round as soon as the way is clear'")
sub("t.cr=false;t.turn=1;t.asked=1;","t.cr=false;if(!beer(t)&&(!LTURN||phase<3))return say(phase<3?'A long train can turn only in Phase 3.':'A long train turns only with the two reversing districts. Switch that on under Trains first.');t.turn=1;t.asked=1;")
sub("On the real layout they are turned by hand for this in Phases 1 and 2.","On the real layout FREIGHT-01 is turned by hand for this.")
sub("if(cur.on&&sel&&cur.turn)q.push('WYE');","if(cur.on&&sel&&cur.turn)q.push(...(phase===3?['WYE','TB']:['TB']));")
# the rule in the cards
sub("'The dispatcher picks the routes, passing places and turns. Beer trains go first.'","phase>1?roomNeed()?'A beer is on order. The long trains go around the wellness room until the beer trains no longer need it.':'No beer needs the wellness room. The long trains run full laps through it. As soon as a beer is on order they go around it.':'The dispatcher picks the passing places. Beer trains go first.'")
sub("'Every train keeps its route and direction. The dispatcher only plans when and where trains pass.'","'Every train keeps its route and direction. The dispatcher only plans when and where trains pass.'+(phase>1?roomNeed()?' A beer is on order, so the long trains go around the wellness room.':' With a beer on order the long trains go around the wellness room.':'')")
sub(":'Waiting until the way to its next long siding is free':'Running'",":'Waiting until the way to its next long siding is free':phase<2?'Running':ruleOf(t)")
sub("let farT=0;function keepFar(){","const ruleOf=t=>{const P=t.path.concat(t.q||[]).map(e=>e[0]);if(roomNeed())return inRoom(t)?'Leaves the wellness room, because a beer is on order':'Goes around the wellness room while a beer is on order';return P.includes('TC')&&!P.includes('WE')?'Goes around the wellness room this time':'Full laps through the wellness room, no beer on order'};let farT=0;function keepFar(){")
# drawing: the leg is planned new track, from Phase 2
sub("L(858,322,'TB','end')","{L(856,325,'New leg TB','end').setAttribute('class','newt');L(856,334,'planned','end').setAttribute('class','newt');mk('path',{d:P.TB,class:'newt nw'},$('ties').parentNode.insertBefore(mk('g',{},$('ties').parentNode),$('blocks')))}")
sub("g.textContent=s};if(ONTB)","g.textContent=s;return g};if(ONTB)")
sub("#rough path{","svg .newt{fill:var(--blue)}svg path.nw{fill:none;stroke:var(--blue);stroke-width:7;stroke-opacity:.22;stroke-linecap:round}[data-phase=\"1\"] .newt{opacity:.35}#rough path{")
if 0: pass
# facts, legend and lists
sub("['Working turnouts',2,8,16]","['Working turnouts, the two of the new leg TB included',2,10,18]")
sub("<span>Track for a later phase, not built yet</span></li>","<span>Track for a later phase, not built yet</span></li><li><svg class=\"k\" viewBox=\"0 0 34 26\" aria-hidden=\"true\"><path class=\"nw\" d=\"M3 13H31\"/><path d=\"M3 13H31\" stroke=\"#c3c4c8\" stroke-width=\"3\"/></svg><span><b>TB</b> Planned new leg in the lounge, from Phase 2: about 1.7 m (5.6 ft) with two turnouts</span></li>")
sub("Its straight side also lets a train turn around. That side is drawn, but not used here.","With the planned new leg TB its straight side leads around the wellness room, and trains can turn there both ways.")
sub("<li>From Phase 2 on, every train passes the wellness room, and with it loading (A) and unloading (B).</li>","<li>"+RULE+"</li><li>A long train that is in the wellness room when a beer is ordered leaves it the quickest way.</li><li>With both loading at Creston and unloading at Nelson switched on, a beer train goes straight from one to the other, without a lap.</li>")
sub("<li>At most two trains run on the wellness loop at once. A third one waits before the triangle, so they cannot lock each other in.</li>","")
sub("<b>Wellness room openings, lounge triangle and wye.</b>","<b>Wellness room openings, lounge triangle with the new leg TB, and wye.</b>")
sub("L1, L2 and L3 are the triangle in the lounge; L3 is drawn, but no train uses it here","L1, L2 and L3 are the triangle in the lounge; L3, N2 and the new leg TB lead around the wellness room")
sub("D is a second place for unloading in Phase 3.</desc>","D is a second place for unloading in Phase 3.</desc>",0) if 0 else None
sub("C, Creston and Nelson are possible options. Each place has its own switch.","C, Creston and Nelson are possible options. Each place has its own switch. From Phase 2 the new leg TB in the lounge lets trains go around the wellness room.")
sub('content="Stakeholder view','content="Stakeholder view'); sub("December 24, 2026","December 25, 2026")
# the new turnout at Creston gets its signal against the direction of the leg
sub("CM:'b',CR:'b',NW:'b',NL:'b'};","...(ONTB?{}:{CM:'b'}),CR:'b',NW:'b',NL:'b'};")
# laps or rest: a button, because it is the host's choice
sub('<button type="button" id="ltb"','<button type="button" id="rst" aria-pressed="true">Long trains rest between two laps</button><button type="button" id="ltb"')
sub("$('ltb').addEventListener('click',()=>setLT(!LTURN));","$('ltb').addEventListener('click',()=>setLT(!LTURN));let RS0=[PAR.slot,PAR.slot2];$('rst').setAttribute('aria-pressed',PAR.slot+PAR.slot2>0);$('rst').addEventListener('click',()=>{const on=PAR.slot+PAR.slot2>0;if(on)RS0=[PAR.slot,PAR.slot2];[PAR.slot,PAR.slot2]=on?[0,0]:RS0;dirty=1;$('rst').setAttribute('aria-pressed',!on);show();say(on?'The long trains start the next lap at once. More laps, but more beers have to wait.':'A long train rests after each full lap, so the way to B is free more often.')});")
sub("$('ltb').hidden=!mix;","$('ltb').hidden=phase!==3;$('rst').hidden=!mix;")
