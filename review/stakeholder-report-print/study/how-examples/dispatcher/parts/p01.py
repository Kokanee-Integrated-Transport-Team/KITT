# ---------------------------------------------------------------- page 1: the track
S=.72; X0,Y0=-88,-78
def g(p): return (p[0]*S+X0,p[1]*S+Y0)
b=''
for k in geo.P:
    if k in('L3','CR','NL'): b+=pl([g(p) for p in geo.PT[k]],'#c9cace',1.6,'stroke-dasharray="4 3"')
for k in CONN: b+=pl([g(p) for p in geo.PT[k]],'#8f9196',2)
for k in NO: 
    b+=pl([g(p) for p in geo.PT[k]],'#8f9196',2)
    a,z=END[k][1],LEN[k]-END[k][3]; b+=pl([g(geo.at(k,a+(z-a)*i/60)) for i in range(61)],INK,5)
# turnouts: at the end of the stretch that carries the name
tq={'TW':('N1',1),'TN':('WW',0),'TL':('N2',1),'FW':('WA',1),'FE':('WX',0),'TE':('WE',1),'TS':('S1',1),'CS':('WLOW',1),'CN':('WJ',0),'P3':('ARRS',1),'P4':('UT',0),'P1':('UT',1),'P2':('NB',0),'W1':('WTOP',0),'W2':('WYE',0),'W3':('N1',0),'K1':('E1',1),'K2':('E2',0),'K3':('E2',1),'K4':('S1',0)}
for k,(s,e) in tq.items():
    x,y=g(geo.at(s,LEN[s]*e)); b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.4" fill="#fff" stroke="{RED}" stroke-width="1.6"/>'
off={'WT':(0,-15),'WE':(17,0),'NW':(17,2),'S1':(0,16),'ARRS':(-15,30),'SM':(0,15),'SS':(60,-13),'UT':(17,0),'NM':(0,-14),'NS':(-70,15),'N1':(0,15),'WW':(-16,-14),'WQ':(0,15),'N2':(0,16),'WC':(16,0),'WB':(-15,0)}
for k,n in NO.items():
    x,y=g(geo.at(k,LEN[k]/2)); dx,dy=off[k]
    if k=='ARRS': x,y=g((546,495)); dx,dy=15,0
    if k=='N2': x,y=g((862,296)); dx,dy=0,15
    if k=='WW': x,y=g((760.5,215)); dx,dy=-15,0
    b+=f'<circle cx="{x+dx:.1f}" cy="{y+dy:.1f}" r="9.5" fill="#fff" stroke="{INK}" stroke-width="1"/>'+tx(x+dx,y+dy+4.2,n,12.5,'middle',600)
co={'WX':(11,-6),'E1':(12,4),'CM':(12,4),'E2':(12,4),'WLOW':(-3,14),'WJ':(11,4),'WTOP':(10,8),'WYE':(-10,10),'NB':(0,-7),'NA':(0,-7),'L1':(-13,-9),'L2':(13,-9),'WA':(-3,-7)}
for k,n in CONN.items():
    x,y=g(geo.at(k,LEN[k]/2)); dx,dy=co[k]; b+=tx(x+dx,y+dy,n,12.5,'middle',400,GR)
for t,s,p,lab in (('A','WT',32,1),('B','WE',34,1),('D','SM',150,1)):
    x,y=g(geo.at(s,p)); b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{RED}"/>'
b+=tx(*[g((836,130))[0]+15,g((836,130))[1]],'A','14','start',600,RED)+tx(g((880,221))[0]-7,g((880,221))[1]+4,'B',14,'end',600,RED)+tx(g((302,400))[0]-12,g((302,400))[1]+7,'D',14,'middle',600,RED)
x,y=g((160,500)); b+=ln(x,y,x+5*M*S,y,INK,2)+ln(x,y-4,x,y+4,INK,1.5)+ln(x+5*M*S,y-4,x+5*M*S,y+4,INK,1.5)+tx(x+2.5*M*S,y-6,'5 m (16.4 ft)',12.5,'middle')
x,y=g((160,146)); b+=ln(x,y,x+34,y,INK,5)+tx(x+42,y+4,'standing place 1 to 16')+ln(x,y+18,x+34,y+18,'#8f9196',2)+tx(x+42,y+22,'connecting section a to m: running only')+f'<circle cx="{x+17}" cy="{y+36:.1f}" r="3.4" fill="#fff" stroke="{RED}" stroke-width="1.6"/>'+tx(x+42,y+40,'turnout, 20 in total')+ln(x,y+54,x+34,y+54,'#c9cace',1.6,'stroke-dasharray="4 3"')+tx(x+42,y+58,'3 optional sections, switched off here')
b+=arrow(x+140,y+70,x+185,y+70)+tx(x+132,y+74,'"forward" = clockwise',12.5,'end')
plan=svg(588,318,b,'Plan of the track with numbered sections')
rows=[]
for k,n in NO.items():
    c=LEN[k]-END[k][1]-END[k][3]; sp=(c-214.6564-13)*MM
    rows.append([n,NAME[k],f'{m(LEN[k])} ({LEN[k]/M*3.2808:.1f})',f'{m(c)} ({c/M*3.2808:.1f})',f'{sp:,.0f}' if sp>0 else 'too short'])
t1=table(['No.','Standing place','Length,<br>m (ft)','Clear,<br>m (ft)','Spare for<br>freight, mm'],rows,'n',['22px','112px','74px','68px','auto'])
# anatomy of section 2
b=''; q=390/LEN['WE']; x0=14; yy=74; f=lambda u:x0+u*q
b+=rc(f(0),yy-7,2*q,14,'#e9c46a')+rc(f(2),yy-7,74*q,14,'#dfe6f7')+rc(f(76),yy-7,10*q,14,'#f3d3d8')+ln(f(0),yy-3,f(86),yy-3,INK,1.6)+ln(f(0),yy+3,f(86),yy+3,INK,1.6)
h=34+18.4673/2; b+=rc(f(h-18.4673),yy-19,18.4673*q,11,C['BEER-02'])+tx(f(h)-18.4673*q/2,yy-24,'beer train 0.51 m',12,'middle',400,C['BEER-02'])
b+=ln(f(34),yy-20,f(34),yy+16,RED,1.6)+tx(f(34),yy+28,'B: lift centre, 0.94 m',12,'middle',600,RED)
b+=ln(f(66),yy-30,f(66),yy+14,INK,1.6,'stroke-dasharray="4 3"')+tx(f(66),yy-34,'stop line, 0.28 m before the turnout',12,'middle')
b+=dim(f(2),f(76),yy+46,'clear length, 2.05 m (6.7 ft)',12,0)+dim(f(76),f(86),yy+46,'0.28 m',12,0)+tx(f(81),yy+28,'turnout',12,'middle',400,RED)+tx(f(0),yy+28,'joint',12,'start',400,GR)
ana=svg(420,140,b,'Section 2 with its parts')
LK=json.load(open(HERE+'plans.json'))['moves']; ft=lambda u:f'{u/M:.2f} m ({u/M*3.2808:.1f} ft)'
t2=table(['Stored for section 2, from its joint with a','Length','Held under the name','A train may'],[
 ['Joint with section a','55 mm (2 in)','joint a/2','pass'],
 ['Block, seen by its own train detector','2.05 m (6.7 ft)','block 2','pass and stand'],
 ['Turnout to b or 14, seen by a light beam','0.28 m (0.9 ft)','turnout 2/b','pass'],
 ['Speed factor, every 28 mm (1.1 in)','87 values','','run at 1.0: straight']],'',['39%','18%','22%','21%'])
t2b=table(['Links of section 2','Leads to','Sections on the way','Length between'],[
 ['forward','3','b, c, d',ft(LEN['E1']+LEN['CM']+LEN['E2'])],['forward','14','none: the turnout is part of 2 and 14','0'],['backward','1 or 13','a',ft(LEN['WX'])]],'',['19%','19%','39%','23%'])
page('Dispatcher: The Track as a Graph','The planner calculates with 29 track sections, 20 turnouts and one rule for where a train may stand. Every later page is arithmetic on these numbers.',
 f'<style>.dk .n td{{padding-top:1.5px;padding-bottom:1.5px}}</style><div class="r"><div style="width:588px;height:302px;overflow:visible">{plan}</div><div style="width:352px">{t1}</div></div><div class="r" style="margin-top:2px"><div style="width:410px"><h2>One section in detail: No. 2, wellness room, 2.38 m, to scale</h2><div style="height:112px;overflow:visible;margin-top:-16px">{ana}</div><ul style="margin-top:14px"><li><b>Clear length</b> = length less the turnout and joint stretches: 2.38 &minus; 0.28 &minus; 0.055 = 2.05 m.</li><li><b>A train may stand here</b> if clear length &ge; train length + 0.36 m (14 in): 0.28 m (11 in) before the turnout, 83 mm (3.3 in) behind the tail.</li><li><b>South main track (D):</b> 10 mm (0.4 in) spare for FREIGHT-01, 5.95 m (19.5 ft). To be measured on site.</li></ul></div><div style="width:530px">{t2}<div style="height:4px"></div>{t2b}<ul style="margin-top:3px"><li><b>52 links</b> join the 16 standing places: 22 each way round, 8 that turn a train round at the wye.</li><li><b>A movement</b> is a chain of links to a place where the train fits: {LK["BEER-01"]:,} in all for a beer train, {LK["FREIGHT-01"]} for FREIGHT-01.</li><li><b>Basis:</b> lengths from the layout map, not measured. Program written and simulated, not connected to the trains.</li></ul></div></div>',True)

