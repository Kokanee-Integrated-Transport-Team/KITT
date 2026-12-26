# ---------------------------------------------------------------- page 7: proof
AX=['N1','WW','WT','WQ','WE','NW','S1','ARRS','SM','N2','NS']; W=600; L0=0; gap=5
wid={'N1':52,'WW':50,'WT':38,'WQ':46,'WE':42,'NW':48,'S1':84,'ARRS':50,'SM':56,'N2':42,'NS':50}; x=0; XX={}
for s in AX: XX[s]=x; x+=wid[s]+gap-1
b=''; rowh=55
for s in AX: b+=tx(XX[s]+wid[s]/2,12,NO[s],13,'middle',600)
nm=['Lounge','West','A','Bypass','B','Kitchen','Kitchen south','Arrival','South D','Loop','North']
for s,n in zip(AX,nm): b+=tx(XX[s]+wid[s]/2,26,n,12,'middle',400,GR)
names4=['BEER-01','BEER-02','FREIGHT-01','PASS-01']
txt=['Start: each train stands at the end of the track it already holds','1. BEER-02 from A to 3','2. BEER-01 from 12 to 14','3. BEER-01 from 14 to A','4. BEER-02 from 3 to D','5. FREIGHT-01 from 11 to 4']
needs=['','needs 11 stretches, incl. 1, 2 and 3','needs 4 stretches, incl. 14','needs 6 stretches, incl. 2 and 1','needs 8 stretches, incl. 4, 5 and 6','needs 20 stretches, incl. 12, 13, 2, 3 and 4']
for k,stp in enumerate(E['proof']):
    y=34+k*rowh+ (6 if k else 0); b+=tx(0,y+14,txt[k]+('' if not k else ': '+needs[k][6:] if 0 else ''),12.5,'start',600,C[names4[stp['i']]] if k else INK)
    if k: b+=tx(596,y+14,needs[k]+'; held by others: none',12,'end',400,INK)
    ns=set(stp.get('need') or [])
    for s in AX:
        b+=rc(XX[s],y+20,wid[s],19,'#fff','#b4b6bb',.9)
        if s+'0' in ns: b+=rc(XX[s]+1.5,y+21.5,wid[s]-3,16,'none',C[names4[stp['i']]],2,'stroke-dasharray="4 2.5"')
        for i,h in enumerate(stp['hold']):
            if s+'0' in h: b+=rc(XX[s]+4,y+24,wid[s]-8,11,C[names4[i]])
y=34+6*rowh+12; b+=ln(0,y-4,596,y-4,LT,1)+tx(0,y+14,'Test: movement 3 placed before movement 1',12.5,'start',600,RED)+tx(596,y+14,'needs section 1, held by BEER-02: plan rejected',12,'end',600,RED)
for s in AX:
    b+=rc(XX[s],y+20,wid[s],19,'#fff','#b4b6bb',.9)
    if s in('N2','WE','WT'): b+=rc(XX[s]+1.5,y+21.5,wid[s]-3,16,'none',C['BEER-01'],2,'stroke-dasharray="4 2.5"')
    o={'N1':'FREIGHT-01','WT':'BEER-02','N2':'BEER-01','NS':'PASS-01'}.get(s)
    if o: b+=rc(XX[s]+4,y+24,wid[s]-8,11,C[o])
b+=rc(XX['WT']-2,y+18,wid['WT']+4,23,'none',RED,2.4)
lx=0; yb=y+58
for n in names4: b+=rc(lx,yb-9,16,10,C[n])+tx(lx+20,yb,n,12); lx+=92
b+=rc(lx,yb-9,22,10,'none',GR,1.6,'stroke-dasharray="4 2.5"')+tx(lx+27,yb,'needed; turnouts not drawn',12)
fig=svg(600,yb+6,b,'Proof of the example plan, one movement after the other')
# picture of a dead end
b=''
def tr(x,y,w,c,right): 
    return f'<path d="M{x} {y-6}h{w-8}l8 6l-8 6h-{w-8}z" fill="{c}"/>' if right else f'<path d="M{x+w} {y-6}h-{w-8}l-8 6l8 6h{w-8}z" fill="{c}"/>'
b+=ln(0,44,340,44,INK,2)+pl([(150,44),(166,22),(214,22)],INK,2)+pl([(284,44),(298,58),(340,58)],INK,2)+tr(74,44,72,C['FREIGHT-01'],True)+tr(172,44,70,C['PASS-01'],False)
b+=tx(110,64,'4',12.5,'middle',600)+tx(208,64,'5',12.5,'middle',600)+tx(220,26,'to C: 1.22 m clear',12)+tx(312,38,'6, 7',12.5,'middle',600)+tx(0,38,'from 3',12)
dead=svg(340,68,b,'Two long trains head to head')
cnt=table(['Placings of the four trains, this mix of directions','Number'],[['All placings: each train at a place where it fits','5,460'],['Single movements that lead from one to another','24,384'],['<b>Safe:</b> every train can keep moving for ever','<b>5,064</b>'],['Not safe although some train can still move','386'],['Nothing can move','10']],'',['82%','18%'])
right=f'''<h2>Part 2: the last placing must be safe</h2><p style="margin:0 0 3px">A placing is a list of who stands where. The program works out all of them once for each mix of directions:</p>{cnt}<ol style="margin-top:5px"><li>Join two placings if one movement leads from one to the other and no train stands on its way.</li><li>Group placings that can be reached from each other, there and back.</li><li>A group is good if <b>all four</b> trains move inside it.</li><li>Safe = a good group can still be reached. Checked by going backwards from the good groups.</li></ol><h2 style="margin-top:7px">Why a simple &ldquo;can anyone move?&rdquo; is not enough</h2>{dead}<ul><li>FREIGHT-01 (5.95 m) and PASS-01 (5.74 m) are head to head in 4 and 5. The way past C has no place long enough for either; long trains do not run in reverse.</li><li>Both beer trains can still move, yet the long trains never will. The planner never ends a plan here.</li></ul>'''
low='''<div class="r" style="margin-top:7px"><div style="flex:1"><h2>Why late trains cannot break the proof</h2><ul><li>The proof uses the <b>order</b> only, no times.</li><li>Each stretch is given out in the order of the plan. If BEER-02 is late, FREIGHT-01 waits; it can never overtake it in the queue.</li><li>A train waits only for one with an earlier number. A ring would need one that waits for a later number, so none can form.</li></ul></div><div style="flex:1"><h2>If the proof fails</h2><ul><li>The plan is thrown away before any train gets track from it.</li><li>The last proven plan stays in force; without one, every train holds.</li><li>Next attempt: after 5 s if no plan is in force, else after 20 s.</li></ul></div><div style="flex:1"><h2>Basis and limits</h2><ul><li>All 16 mixes of directions: 5,048 to 5,460 of 5,460 placings are safe.</li><li>5,460 placings per mix, worked out once in 0.1 to 0.25 s on a desktop computer, then read from memory.</li><li>Valid only if no train passes its stop line. An automatic stop there does not exist yet.</li></ul></div></div>'''
page('Dispatcher: How a Plan Is Proven Free of Deadlock','Deadlock: trains that wait for each other for ever. A plan is used only if its order works without any clock and ends in a placing with a way out.',
 f'<div class="r"><div style="width:600px"><h2>Part 1: one movement after the other, while all other trains stand still</h2>{fig}</div><div style="width:340px">{right}</div></div>{low}')

