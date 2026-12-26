# ---------------------------------------------------------------- page 4: search
F=[q for q in E['fronts'] if q]; dep=E['depth']; W=960; H=188; nl=len(F); L0=232; DX=88; gx=lambda i:L0+i*DX
lo,hi=418,470; gv=lambda v:20+(min(v,hi)-lo)/(hi-lo)*(H-40)
b=''
for v in range(420,461,10): b+=ln(L0-22,gv(v),W,gv(v),LT,.8)+tx(L0-28,gv(v)+4,v,12,'end')
b+=tx(0,gv(420)+4,'Cost so far + least cost',12,'start',400,GR)+tx(0,gv(420)+19,'still to come. Best at the top;',12,'start',400,GR)+tx(0,gv(420)+34,'above 470 drawn at the edge.',12,'start',400,GR)
b+=f'<circle cx="6" cy="{gv(446)}" r="2.4" fill="#8f9196"/>'+tx(16,gv(446)+4,'part plan kept',12)+f'<circle cx="6" cy="{gv(451.5)}" r="3.6" fill="#1f7a45"/>'+tx(16,gv(451.5)+4,'complete and safe',12)+ln(0,gv(457),12,gv(457),C['BEER-02'],2.6)+tx(16,gv(457)+4,'plan taken',12)
est=lambda n:n['v']+n['b']; pos_={(i,k):(gx(i),gv(est(n))) for i,row in enumerate(F) for k,n in enumerate(row)}
for i,row in enumerate(F):
    for k,n in enumerate(row):
        if i: x1,y1=pos_[i-1,n['up']]; x2,y2=pos_[i,k]; b+=ln(x1,y1,x2,y2,'#c4c7cd',.7)
for i,row in enumerate(F):
    for k,n in enumerate(row):
        x,y=pos_[i,k]; b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{3.3 if n["full"] else 2.2}" fill="{"#1f7a45" if n["full"] else "#8f9196"}"/>'
wn=[(i,k) for i,row in enumerate(F) for k,n in enumerate(row) if n['win']]; seq=E['seq']
b+=pl([pos_[w] for w in wn],C['BEER-02'],2.6)
for w in wn: x,y=pos_[w]; b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.6" fill="{C["BEER-02"] if w!=wn[-1] else "#1f7a45"}" stroke="#fff"/>'
for i,l in ((1,'501'),(6,'497 to 638'),(7,'500 to 580')): b+=tx(gx(i)+7,gv(999)-6,l,12,'start',400,INK,'stroke="#fff" stroke-width="4" paint-order="stroke"')
y=H+6
def line(label,vals,yy,w=400,col=None,rule=True):
    o=(ln(0,yy-13,W,yy-13,LT,.8) if rule else '')+tx(0,yy,label,12,'start',w if w==600 else 400,INK)
    for i,v in vals: o+=tx(gx(i),yy,v,12,'middle',w,col[i] if col else INK)
    return o
b+=line('Movements in the plan',[(i,i) for i in range(9)],y,600,None,False)
who={i+1:C[q['train']] for i,q in enumerate(seq)}; who.update({6:GR,7:GR,8:GR})
b+=line('Movement added in the plan taken',[(i+1,q['train']) for i,q in enumerate(seq)],y+17,600,who,False)+''.join(tx(gx(i+1),y+31,t,12,'middle') for i,t in enumerate(['A to 3','12 to 14','14 to A','3 to D','11 to 4']))
W_=[F[i][k] for i,k in wn]
rows_=[('Cost so far, plan taken',[(i,f'{n["v"]:.1f}') for i,n in enumerate(W_)]),('Least cost still to come, plan taken',[(i,f'{n["b"]:.1f}') for i,n in enumerate(W_)]),
 ('Movements timed',[(i+1,q['cand']) for i,q in enumerate(dep)]),('Refused: track under a standing train',[(i+1,q['refused']) for i,q in enumerate(dep)]),
 ('Dearer than the best complete plan',[(i+1,q['dear']) for i,q in enumerate(dep)]),('Same places at the same time',[(i+1,q['same']) for i,q in enumerate(dep)]),('Part plans kept, at most 40',[(i+1,q['kept']) for i,q in enumerate(dep)])]
yy=y+50
for l,v in rows_: b+=line(l,v,yy); yy+=18.5
tree=svg(W,round(yy-8),b,'Search tree of the example with its counts')
nt=sum(q['cand'] for q in dep); nw=sum(q['worked'] for q in dep); assert nt+nw==E['tried']
how=f'''<h2>One round of the search</h2><ol style="margin-top:2px">
<li><b>Extend</b> every part plan by every train. A train with a goal: movements in the order of the time they add to its direct way, at most 60 s more; the first 9, and every next standing place. Without a goal: the first 7.</li>
<li><b>Refuse</b> it if any stretch of its way lies under a train that stands after the movements so far.</li>
<li><b>Time</b> it behind all earlier movements (previous page) and <b>price</b> it (next page). Drop it if it is already dearer than the best complete plan.</li>
<li><b>Drop doubles:</b> same trains in the same places, last movement ready within 4 s. The cheapest stays.</li>
<li><b>Add the least cost still to come:</b> the wait that each goal cannot avoid behind the movements so far, tried on its 4 quickest ways; 5 for each train that stands where it does not fit; 6 for each movement missing until the oldest order is at its next lift.</li>
<li><b>Keep the best 40</b> and start again. Without an order 14, on the layout map 120.</li></ol>'''
s3=seq[2]
one=table(['One try in full: movement 3, BEER-01 from 14 to A','Result'],[
 ['Way: turnout, 2, a, turnout, 1. Under other trains: 3, 10, 11','free: not refused'],
 [f'Free to go at {s3["start"]:.0f} s; at the turnout after 2 s; must be free 3.8 s before','needed at 63 s'],
 ['BEER-02 gives the turnout back at 99.4 s','waits 36.3 s'],
 ['Restart 30 / (2 &times; 2.0)','+ 7.5 s'],
 ['64.7 + 48.0 running + 36.3 + 7.5','at A at 156.5 s'],
 ['0.25 &times; 156.5 instead of 0.25 &times; 112.7, + 0.006 &times; 43.8 s lost','cost + 11.2'],
 ['Still to come: FREIGHT-01 stands in 11, too short for it','+ 5.0'],
 ['<b>Rank value 439.2 + 5.0</b>','<b>444.2: kept</b>']],'',['74%','26%'])
page('Dispatcher: How the Search Builds a Joint Plan','The search adds one movement of one train at a time, keeps the 40 most promising part plans and ends with the cheapest complete one.',
 f'<h2>One beer, A to D: with a free way for every train the cost is 421.7, the plan costs 444.8</h2>{tree}<div class="r" style="margin-top:5px"><div style="width:490px">{how}</div><div style="width:450px">{one}<ul style="margin-top:5px"><li><b>End:</b> no cheaper part plan left (here), 11 movements, or 15,000 tries once a plan exists. No movement without a goal starts later than 600 s ahead.</li><li><b>Effort:</b> {E["tried"]:,} tries = {nt:,} movements timed + {nw} part plans worked out. All orders of 5 movements with 22 choices each would be 5.2 million.</li><li><b>Limit:</b> the best plan can be lost among those dropped. A search ten times wider gave beer delivery times 5 % better (0 to 11 %, 32 cases, layout map).</li></ul></div></div>')

