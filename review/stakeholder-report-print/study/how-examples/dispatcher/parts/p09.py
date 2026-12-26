# ---------------------------------------------------------------- page 9: right of way
Q=json.load(open(HERE+'row.json')); W=960; PH=232; L0=150; R0=W-8; LH=40; gx=lambda t:L0+t*(R0-L0)/430
b=''
for s_,l in bands:
    y1,y2=gyy(X[s_]+LEN[s_]),gyy(X[s_]); b+=rc(L0,y1,R0-L0,y2-y1,'#f1f2f4' if s_!='WT' else '#fdf0d5')+(tx(L0-6,(y1+y2)/2+4,l,12,'end'))
b+=rc(L0,PH+20,R0-L0,LH,'#f1f2f4')+tx(L0-6,PH+20+LH/2+4,'14 Lounge loop',12,'end')
for t in range(0,421,30): b+=ln(gx(t),14,gx(t),PH+20+LH,'#dfe1e5',.8)+tx(gx(t),PH+20+LH+13,t,12,'middle')
b+=tx(L0-6,PH+20+LH+13,'seconds after the order',12,'end',400,GR)
def path(tr_,i,n,w,ex='',tmax=430):
    o=''; run=[]; prev=None
    for q in tr_:
        t=q[0]; (s_,f_),h=q[1][i][0],q[1][i][1]
        if t>tmax: break
        y=ax(s_,h if f_ else LEN[s_]-h)
        if y is None: continue
        z='loop' if s_ in('N2','L2') else 'main'
        if prev and z!=prev: o+=pl(run,C[n],w,ex)+ln(*run[-1],gx(t),y,C[n],1.2,'stroke-dasharray="3 3"'); run=[]
        run.append((gx(t),y)); prev=z
    return o+pl(run,C[n],w,ex)
b+=path(D['trace'],1,'BEER-02',1.6,'stroke-dasharray="7 4"',400)+path(D['trace'],2,'FREIGHT-01',1.6,'stroke-dasharray="7 4"',400)
for i,n in ((0,'BEER-01'),(2,'FREIGHT-01'),(1,'BEER-02')): b+=path(Q['trace'],i,n,3.2 if i==1 else 2.2,'',423)
def ps(t,i): (s_,f_),h=Q['trace'][t][1][i][0],Q['trace'][t][1][i][1]; return gx(t),ax(s_,h if f_ else LEN[s_]-h)
def rf(t,i,n,dx,dy): x,y=ps(t,i); return ln(x,y,x+dx,y+dy,RED,1.2)+f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.6" fill="{RED}"/><circle cx="{x+dx:.1f}" cy="{y+dy:.1f}" r="9" fill="{RED}"/>'+tx(x+dx,y+dy+4.3,n,12.5,'middle',600,'#fff')
b+=rf(3,0,1,10,-26)+rf(100,1,2,-2,-26)+rf(75,0,2,22,10)+rf(124,2,3,20,12)+rf(371,2,4,12,20)
x,y=ps(423,1); b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{RED}"/>'+tx(x-8,y-8,'423 s with the rules, 400 s without',12.5,'end',600,RED)
b+=tx(gx(30),gyy(X['S1']+190),'BEER-02 with the order',12.5,'start',600,C['BEER-02'],tg)+tx(gx(262),gyy(X['WE']+10),'FREIGHT-01 starts 92 s later',12.5,'start',600,C['FREIGHT-01'],tg)+tx(gx(236),ax('WT',32)+16,'BEER-01 stands at A',12.5,'start',600,C['BEER-01'],tg)
b+=ln(gx(300),PH+36,gx(325),PH+36,GR,2.6)+tx(gx(329),PH+40,'with the present rules',12)+ln(gx(300),PH+51,gx(325),PH+51,GR,1.6,'stroke-dasharray="7 4"')+tx(gx(329),PH+55,'plan alone',12)
fig=svg(W,PH+20+LH+17,b,'The same order with the present right-of-way rules')
ta=table(['','At','Refused step','Rule used','What follows'],[
 ['<b>1</b>','0 s','BEER-01: from 13 to 12','no overtaking: BEER-02 beside it leaves first','stands 33 s, until BEER-02 has changed direction'],
 ['<b>2</b>','62 s','BEER-02: from 2 to b; BEER-01: from 12 to 14','head-on, no free passing track between them: both hold','BEER-01 stands 21 s; a standing train is no meet, so the beer goes on. Then the beer is held 18 s to let BEER-01 leave 12'],
 ['<b>3</b>','124 s','FREIGHT-01: from 11 to 12','no overtaking behind BEER-01, then head-on','stands 25 s more, until 149 s'],
 ['<b>4</b>','355 s','FREIGHT-01: from 4 to 5','a meet once decided is kept until both are clear','no entry for 39 s; no loss for the beer']],'',['3%','6%','25%','28%','38%'])
tb=table(['Rule','How it decides'],[
 ['Next block','must be reported clear. Unknown counts as occupied'],
 ['Turnout','its infrared (IR) sensor must report no wheels. No sensor counts as occupied'],
 ['Rank','beer on delivery, then freight and empty beer trains, then passenger'],
 ['Head-on','lower rank waits on the nearest free passing track. Same rank: the nearer one, then the lower locomotive number'],
 ['Same direction','no overtaking, not even on the free track of a passing place'],
 ['Unexplained detection','every train holds until an operator has acknowledged it']],'',['24%','76%'])
tc=table(['One order, to B or D, simulated','Present rules','Rules changed'],[['Beer delivery time, median','2.2 min','2.0 min'],['90 % under','6.7 min','2.2 min'],['Longest','9.5 min','2.2 min'],['Beer never stands','75 %','100 %'],['Longest stand','127 s','2 s']],'',['52%','24%','24%'])
page('Dispatcher: How Right of Way Refuses a Proven Plan','Right of way knows no plan. It judges one step at a time from who is where, and its answer always wins, even if the beer takes longer.',
 f'{fig}<div style="margin-top:3px">{ta}</div><div class="r" style="margin-top:6px"><div style="width:560px">{tb}</div><div style="width:380px">{tc}<p class="st" style="margin-top:3px"><b>Rules changed:</b> with a proven plan, the plan decides who overtakes, who leaves first and who gives way. Block, turnout and IR checks stay. Proposed, see Decisions Required. Table: 96 and 64 beers, 45 s stops, loaded train at D.</p></div></div>')
