"""Draws the six dispatcher pages to 73-dispatcher.html. All example values come from worked.json (worked.py)."""
import sys, json, math, html, io
HERE='C:/Users/Matthew/Ron/out-2026-12-24/how-examples/dispatcher/'; sys.path.insert(0,HERE)
import geo
T=json.load(open('C:/Users/Matthew/Ron/KITT-dispatcher/tests/data/planned-full-size/track.json')); D=json.load(open(HERE+'worked.json')); E=D['searches'][-1]
LEN,END=T['len'],T['ends']; M=36.1; MM=1000/M
C={'BEER-01':'#1e2f6b','BEER-02':'#2f6fe0','FREIGHT-01':'#1f7a45','PASS-01':'#a0672b'}; INK='#2f3034'; GR='#6c6d6f'; LT='#d9dade'; RED='#c8102e'
NO={'WT':1,'WE':2,'NW':3,'S1':4,'ARRS':5,'SM':6,'SS':7,'UT':8,'NM':9,'NS':10,'N1':11,'WW':12,'WQ':13,'N2':14,'WC':15,'WB':16}
NAME={'WT':'Loading lift, A','WE':'Wellness room, B','NW':'Kitchen, east side','S1':'Kitchen, south side','ARRS':'Arrival curve','SM':'South main track, D','SS':'South siding','UT':'West curve','NM':'North main track','NS':'North siding','N1':'Lounge','WW':'West of the fridge','WQ':'Fridge bypass','N2':'Lounge loop','WC':'Beside the wye, C','WB':'Siding at C'}
CONN={'WX':'a','E1':'b','CM':'c','E2':'d','WLOW':'e','WJ':'f','WTOP':'g','WYE':'h','NB':'i','NA':'j','L1':'k','L2':'l','WA':'m'}
def tx(x,y,s,sz=12.5,a='start',w=400,f=INK,extra=''): return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{sz}" text-anchor="{a}" font-weight="{w}" fill="{f}" {extra}>{s}</text>'
def rc(x,y,w,h,f='#fff',s='none',sw=1,extra=''): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w,0):.1f}" height="{max(h,0):.1f}" fill="{f}" stroke="{s}" stroke-width="{sw}" {extra}/>'
def ln(x1,y1,x2,y2,s=GR,w=1,extra=''): return f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{s}" stroke-width="{w}" fill="none" {extra}/>'
def pl(p,s=INK,w=2,extra=''): return '<path d="M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in p)+f'" stroke="{s}" stroke-width="{w}" fill="none" stroke-linejoin="round" {extra}/>'
def arrow(x1,y1,x2,y2,s=INK,w=1.4):
    a=math.atan2(y2-y1,x2-x1); q=[(x2-7*math.cos(a+k),y2-7*math.sin(a+k)) for k in (.4,-.4)]
    return ln(x1,y1,x2-4*math.cos(a),y2-4*math.sin(a),s,w)+f'<path d="M{x2:.1f} {y2:.1f}L{q[0][0]:.1f} {q[0][1]:.1f}L{q[1][0]:.1f} {q[1][1]:.1f}Z" fill="{s}"/>'
def dim(x1,x2,y,s,sz=12,up=1): return ln(x1,y,x2,y,GR,.9)+ln(x1,y-4,x1,y+4,GR,.9)+ln(x2,y-4,x2,y+4,GR,.9)+tx((x1+x2)/2,y-4 if up else y+13,s,sz,'middle')
def svg(w,h,b,label): return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" style="display:block" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label}" font-family="D-DIN,Bahnschrift,\'Segoe UI\',sans-serif">{b}</svg>'
def table(head,rows,cls='',w=None):
    cg='<colgroup>'+''.join(f'<col style="width:{x}">' for x in w)+'</colgroup>' if w else ''
    return f'<table class="{cls}">{cg}<tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</table>'
CSS='''<style>.dk{display:block!important;width:10in;height:7.15in!important;font-size:12.5px;line-height:1.27}.dk h1{font-size:24px;margin:0 0 3px}.dk .ld{font-size:14.5px;font-weight:600;margin:0 0 7px;line-height:1.25}.dk h2{font-size:13.5px;margin:0 0 2px;font-weight:600}.dk .r{display:flex;gap:20px}.dk table{font-size:12.2px;margin:0;line-height:1.22}.dk th,.dk td{padding:2.4px 7px 2.4px 0}.dk .n td:nth-child(n+3),.dk .n th:nth-child(n+3){text-align:right}.dk ul,.dk ol{margin:0;padding-left:16px}.dk li{margin:1.5px 0}.dk .st{color:#6c6d6f;font-size:12px;margin:5px 0 0}.dk b{font-weight:600}</style>'''
pages=[]
def page(title,lead,body,first=False): pages.append(f'<section class="wide dk" style="height:7.15in">{CSS if first else ""}<h1>{title}</h1><p class="ld">{lead}</p>{body}</section>')
m=lambda u,n=2: f'{u/M:.{n}f}'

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
x,y=g((160,146)); b+=ln(x,y,x+34,y,INK,5)+tx(x+42,y+4,'standing place 1 to 16')+ln(x,y+18,x+34,y+18,'#8f9196',2)+tx(x+42,y+22,'connecting section a to m: running only')+f'<circle cx="{x+17}" cy="{y+36:.1f}" r="3.4" fill="#fff" stroke="{RED}" stroke-width="1.6"/>'+tx(x+42,y+40,'turnout, 20 in total')+ln(x,y+54,x+34,y+54,'#c9cace',1.6,'stroke-dasharray="4 3"')+tx(x+42,y+58,'optional siding or unused track: switched off here')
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
b+=dim(f(2),f(76),yy+46,'one detected block, 2.05 m (6.7 ft)',12,0)+dim(f(76),f(86),yy+46,'0.28 m',12,0)+tx(f(81),yy+28,'turnout',12,'middle',400,RED)+tx(f(0),yy+28,'joint',12,'start',400,GR)
ana=svg(420,140,b,'Section 2 with its parts')
t2=table(['Read before every plan','From','Used for'],[
 ['Sections each train covers','train detector (BD20) per section','closed to all other trains'],
 ['Last place of the head, direction','detector, tag reader, beam at a lift','start of the calculation'],
 ['Distance run since then','speed step &times; time, speed table','times only, never permission'],
 ['Turnout position; free of wheels','position switch; infrared (IR) beam','leave to run over it'],
 ['Length, speed table of each train','measured once per locomotive','time of each movement'],
 ['Orders: place, age, stage','Beer Order Station','goals and their weight']],'',['34%','37%','29%'])
page('Dispatcher: The Track as a Graph','The planner calculates with 32 track sections and a rule for where a train may stand. Everything after this page is arithmetic on these numbers.',
 f'<div class="r"><div style="width:588px">{plan}</div><div style="width:352px">{t1}</div></div><div class="r" style="margin-top:4px"><div style="width:420px"><h2>One section in detail: No. 2, wellness room, 2.38 m, to scale</h2>{ana}<ul><li><b>A train may stand here</b> if clear length &ge; train length + 0.36 m (14 in): 0.28 m (11 in) to the stop line, 83 mm (3.3 in) behind the tail.</li><li><b>South main track (D):</b> only 10 mm (0.4 in) spare for FREIGHT-01, 5.95 m (19.5 ft). To be measured on site.</li><li><b>Connecting sections a to m:</b> 0.06 to 2.24 m (0.2 to 7.4 ft), '+f'{sum(LEN[k] for k in CONN)/M:.1f} m ({sum(LEN[k] for k in CONN)/M*3.2808:.0f} ft)'+f' in all.</li></ul></div><div style="width:520px">{t2}<ul style="margin-top:4px"><li><b>52 links</b> join the standing places, both directions counted. Each link lists the sections on the way.</li><li><b>Dispatcher:</b> the program that plans all trains together. Written and simulated, not connected to the trains.</li><li><b>Basis:</b> lengths from the layout map. Detectors, beams and switches are not installed.</li></ul></div></div>',True)

# ---------------------------------------------------------------- page 2: timing
c=E['claims'][-1]; y0,end=c['y0'],c['end']; W=590; L0=46; fx=lambda u:L0+(u-y0)*(W-L0-6)/(end-y0)
st=c['steps']; b=''; x=0
heads=[]
for s,f_ in st:
    a,z=max(x,y0),min(x+LEN[s],end); heads.append((s,a,z)); x+=LEN[s]
top=16
for s,a,z in heads:
    n=NO.get(s,CONN.get(s)); b+=rc(fx(a),top,fx(z)-fx(a),15,'#eef0f3' if s in NO else '#fff','#b4b6bb',.8)
    if fx(z)-fx(a)>9: b+=tx((fx(a)+fx(z))/2,top+11.7,n,12,'middle',600 if s in NO else 400)
b+=tx(0,top+11.7,'Section',12,'start',400,GR)
# allowed speed
sp=c['speed']; pts=[]; vs=[]
for (u,t0),(u2,t2_) in zip(sp,sp[1:]):
    v=(u2-u)/(t2_-t0)*MM; pts+=[(fx(u),v),(fx(u2),v)]; vs.append(v)
gy=lambda v:102-(v-60)*(50/100)
for v,lab in ((154,'30'),(108,'21')): b+=ln(L0,gy(v),W,gy(v),LT,.8)+tx(L0-5,gy(v)+4,f'{v:.0f}',12,'end')
b+=pl([(a,gy(v)) for a,v in pts],C['FREIGHT-01'],2)+tx(L0+2,47,'Speed allowed, mm/s',12,'start',400,GR)
b+=tx(fx(420),gy(108)+15,'factor 0.7 as long as any part of the train is in a sharp curve',12,'middle')
# time axis downwards
ty=lambda t:136+t*(334/365)
for t in range(0,361,60): b+=ln(L0,ty(t),W,ty(t),LT,.8)+tx(L0-5,ty(t)+4,t,12,'end')
b+=tx(L0+2,ty(0)-6,'Time, s',12,'start',400,GR)
g0={tuple(n):v for o,n,v in c['groups']}
for a,z,nn,pt,sc,o,rel in c['pieces']:
    if z<=y0 or a>=end: continue
    k=next((q for q in c['groups'] if q[1] and set(nn)&set(q[1]) and o>=q[0]-1e-6 and a>y0),None)
    k=[q for q in c['groups'] if q[0]<=o+1e-6][-1] if a>y0 else None
    t0=max(0,c['base']+k[0]+k[2]-(15 if k is not c['groups'][0] else 0)) if k else 0; t1_=rel if rel is not None else 352
    b+=rc(fx(max(a,y0)),ty(t0),fx(min(z,end))-fx(max(a,y0)),ty(min(t1_,362))-ty(t0),C['FREIGHT-01'],'#fff',.5,'fill-opacity=".17"')
who={0:'BEER-01',1:'BEER-02'}
req=E['seq'][-1]['req']
beer=[]
for cl in E['claims'][:-1]:
    for a,z,nn,pt,sc,o,rel in cl['pieces']: beer.append((cl['train'],nn[0],sc,rel))
held={'WW0':('BEER-01',next(n for q,_,n,h in req if 'WW0' in q)),'TN':('BEER-01',next(n for q,_,n,h in req if 'WW0' in q)),'TW':None}
n1=next(n for q,_,n,h in req if 'WW0' in q); n2=next(n for q,_,n,h in req if 'WE0' in q)
hat='<defs><pattern id="dk1" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="#1e2f6b" fill-opacity=".1"/><path d="M0 0V6" stroke="#1e2f6b" stroke-width="1.6"/></pattern></defs>'
for s,a,z in heads:
    if s in('WW',): b+=rc(fx(a),ty(0),fx(z)-fx(a),ty(n1)-ty(0),'url(#dk1)',C['BEER-01'],1)

rl=lambda n:max(p[6] for p in E['claims'][2]['pieces'] if p[2][0]==n and p[6])
for a_,z_,n_ in ((382.6,417.6,'FE'),(417.6,521.8,'WE0')): b+=rc(fx(a_),ty(0),fx(z_)-fx(a_),ty(rl(n_))-ty(0),'url(#dk1)',C['BEER-01'],1)
line=[]; Ls=E['lines'][2]; # FREIGHT head
def pos(s,u):
    for s2,a,z in heads:
        if s2==s:
            x=0
            for q,_ in st:
                if q==s: return x+u
                x+=LEN[q]
seg=[(p[0],pos(p[1],p[3])) for p in Ls if p[1] in [h[0] for h in heads]]; seg=[p for p in seg if p[1] is not None and p[1]>=y0-1]
b+=pl([(fx(u),ty(t)) for t,u in seg],C['FREIGHT-01'],2.6)
tail=[(t,u-214.66) for t,u in seg if u-214.66>=y0]; b+=pl([(fx(u),ty(t)) for t,u in tail],C['FREIGHT-01'],1.6,'stroke-dasharray="6 4"')
b+=tx(fx(790),ty(278),'head',12.5,'end',600,C['FREIGHT-01'])+tx(fx(620),ty(330),'tail, 5.95 m behind',12.5,'end',600,C['FREIGHT-01'])
xw=fx([h for h in heads if h[0]=='WW'][0][1]); xe=fx([h for h in heads if h[0]=='WX'][0][1])
b+=tx(xw+4,ty(n1)-5,'BEER-01',12,'start',600,C['BEER-01'],'stroke="#fff" stroke-width="4" paint-order="stroke"')
b+=tx(fx(532),ty(48),'BEER-02 (order), then BEER-01 have the turnout',12.5,'start',600,C['BEER-01'])+tx(fx(532),ty(48)+15,f'and section 2 first: turnout free at {n2:.0f} s',12.5,'start',600,C['BEER-01'])
b+=arrow(fx(556),ty(172),fx(372),ty(172),GR,1)+tx(fx(562),ty(172)-3,'the head waits 44 s before the turnout;',12.5)+tx(fx(562),ty(172)+12,'braking and restarting cost 30 s more',12.5)
b+=tx(fx(612),ty(214),'green: track held for this train, from 15 s',12)+tx(fx(612),ty(214)+14,'before the head until the tail has passed',12)
fig=svg(W,474,hat+b,'Speed and track use of one freight movement')
t3=table(['Train data in this example','Beer','Long'],[
 ['Length, m (ft)','0.51 (1.7)','5.95 (19.5), 5.74 (18.8)'],['V in scale mph, order open','30','30'],['V, no order','20','20 in 6 to 10, else 30'],['V, beer car ahead of the locomotive','20','not used'],['Acceleration a, scale mph/s','2.0','0.5'],['Braking b, scale mph/s','4.0','1.0'],['Loss at start, V / 2a','7.5 s','30 s'],['Braking lead, V / 2b','3.8 s','15 s'],['Braking distance at 30, m (ft)','0.58 (1.9)','2.31 (7.6)'],['Track asked for ahead at 30, m (ft)','1.27 (4.2)','3.01 (9.9)']],'',['50%','19%','31%'])
frm=f'''<h2>How the 352 s are calculated</h2><ol>
<li><b>Speed under way:</b> v = 5.13 mm/s &times; V &times; c. V: scale mph allowed. c: smallest curve factor under the whole train: 1.0 straight, 0.85 below 1.8 m (71 in) radius, 0.7 below 0.85 m (33 in).</li>
<li><b>Free running time:</b> sum of 111 mm (4.4 in) / v over 25.3 m (83 ft) = <b>223 s</b>.</li>
<li><b>Start from rest:</b> V / 2a = 30 / (2 &times; 0.5) = <b>30 s</b>.</li>
<li><b>Each stretch ahead</b> must be free V / 2b = 15 s before the head reaches it. If not, the missing time e is added: <b>25 s</b> at section 12, <b>44 s</b> at section 2.</li>
<li><b>Speed lost by braking:</b> V / 2a &times; min(1, e / 12 s) = <b>30 s</b> more at section 2. At section 12 the train has not started yet: nothing added.</li>
<li><b>Track given back</b> when the tail is 83 mm (3.3 in) past its end. That time is the earliest start for the next train there.</li>
<li><b>Stop at a lift:</b> 30 s, added at the goal.</li></ol>'''
page('Dispatcher: How One Movement Is Timed','Each movement gets a running time from speed, curves and length, then waits for every stretch another train still holds.',
 f'<div class="r"><div style="width:{W}px"><h2>FREIGHT-01, lounge (11) to kitchen south (4), as the planner calculated it</h2>{fig}<ul style="margin-top:4px"><li><b>A turnout and the block behind it are asked for together,</b> so that no head stops on a turnout.</li><li><b>A long train covers up to five blocks.</b> Its tail frees the track, not its head: this is what other trains wait for.</li><li><b>Position is an estimate</b> between two detections. It is used for times, never to let a train go.</li><li><b>Scale mph:</b> speed &times; 87.1. 30 scale mph = 154 mm/s (0.5 ft/s), 20 = 103 mm/s (0.34 ft/s).</li></ul><p class="st">Acceleration and braking are assumptions of the simulation, not measured. The layout map uses 2.0 and 2.0 for a beer on order, 0.25 and 0.7 for long trains.</p></div><div style="width:350px">{frm}<div style="height:9px"></div>{t3}</div></div>')

# ---------------------------------------------------------------- page 3: search
F=[q for q in E['fronts'] if q]; dep=E['depth']; W=600; H=198; nl=len(F); gx=lambda i:44+i*(W-90)/(nl-1)
lo,hi=418,470; gv=lambda v:24+(min(v,hi)-lo)/(hi-lo)*(H-62)
b=''
for v in range(420,461,10): b+=ln(26,gv(v),W,gv(v),LT,.8)+tx(20,gv(v)+4,v,12,'end')
est=lambda n:n['v']+n['b']
pos_={}
for i,row in enumerate(F):
    for k,n in enumerate(row): pos_[i,k]=(gx(i),gv(est(n)))
for i,row in enumerate(F):
    for k,n in enumerate(row):
        if i: x1,y1=pos_[i-1,n['up']]; x2,y2=pos_[i,k]; b+=ln(x1,y1,x2,y2,'#c4c7cd' ,.7)
for i,row in enumerate(F):
    for k,n in enumerate(row):
        x,y=pos_[i,k]
        b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{3.3 if n["full"] else 2.2}" fill="{"#1f7a45" if n["full"] else "#8f9196"}"/>'
wn=[(i,k) for i,row in enumerate(F) for k,n in enumerate(row) if n['win']]
b+=pl([pos_[w] for w in wn],C['BEER-02'],2.6)
lab={}
seq=E['seq']; frm_=['A (1)','west (12)','loop (14)','kitchen (3)','lounge (11)']; to=['kitchen (3)','lounge loop (14)','A (1)','D (6)','kitchen (4)']
for j,w in enumerate(wn):
    x,y=pos_[w]; b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.6" fill="{C["BEER-02"]}" stroke="#fff"/>'
x,y=pos_[wn[-1]]; b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="#1f7a45" stroke="#fff"/>'
for i in range(nl):
    b+=tx(gx(i),H-8,i,13,'middle',600)
    if 1<=i<=5: q=seq[i-1]; b+=tx(gx(i),H+7,q['train'],12,'middle',600,C[q['train']])+tx(gx(i),H+21,['A to 3','12 to 14','14 to A','3 to D','11 to 4'][i-1],12,'middle')
b+=tx(gx(0),H+7,'start',12,'middle')+tx(gx(6)-30,H+7,'only dearer plans left',12)
for i,v,l in ((1,501,'501'),(6,638,'497 to 638'),(7,580,'500 to 580')): b+=tx(gx(i)+(7 if i<7 else 38),gv(999)+(4 if i<7 else -8),l,12,'start' if i<7 else 'end')
b+=f'<circle cx="200" cy="{H+37}" r="2.4" fill="#8f9196"/>'+tx(208,H+41,'part plan kept',12)+f'<circle cx="310" cy="{H+37}" r="3.6" fill="#1f7a45"/>'+tx(318,H+41,'complete and safe',12)+ln(432,H+37,452,H+37,C['BEER-02'],2.6)+tx(458,H+41,'plan taken',12)
b+=tx(0,H+41,'number of movements in the plan',12,'start',400,GR)+tx(0,10,'Cost so far + least cost still to come. Best at the top; values above 470 at the lower edge.',12,'start',400,GR)
tree=svg(W,H+46,b,'Search tree of the example')
dd=dep[:nl]
t4=table(['After movement No.']+[str(i+1) for i in range(len(dep))],[
 ['Movements timed']+[f'{q["cand"]}' for q in dep],['Refused: track under a standing train']+[q['refused'] for q in dep],['Dearer than the best plan so far']+[q['dear'] for q in dep],['Same places, same time: dropped']+[q['same'] for q in dep],['Part plans kept, at most 40']+[q['kept'] for q in dep]],'num',['215px']+['auto']*len(dep))
P_=E['parts']; a1=next(s for s in E['seq'] if s['train']=='BEER-01' and s['to']=='WT')['end']
t5=table(['Cost term','How it is calculated','Here'],[
 ['Order','(1 + age / 300 s, at most 6) &times; time of delivery','398.0'],
 ['Empty beer train','0.25 &times; time back at A + 0.006 &times; each second lost','39.4'],
 ['Long train','0.02 &times; each second lost (129 s); up to 0.32 after a long stand','2.6'],
 ['Detour','0.02 &times; penalty of the track: 90 s for 14 to 16, 12 s sidings, 100 s long trains in 6','1.8'],
 ['Idle train moved','3 per movement while a beer is on order','3.0'],
 ['Beer behind a long train','3 &times; each second waited','0'],
 ['Order not delivered','weight &times; (400 + 20 &times; movements still missing)','0'],
 ['<b>Total</b>','1 = one second of a new order','<b>444.8</b>']],'cost',['25%','62%','13%'])
S_=D['searches']
t6=table(['Three plans for one order to D','Delivered','Tries','Cost','Result'],[
 ['BEER-01, now running past A on the bypass','no plan with a delivery',f'{S_[0]["tried"]:,}',f'{S_[0]["cost"]:.0f}','rejected: + 100,000'],
 ['BEER-02 at A, locomotive first: FREIGHT-01 is head-on','no plan with a delivery',f'{S_[1]["tried"]:,}',f'{S_[1]["cost"]:.0f}','rejected: + 100,000'],
 ['<b>BEER-02 at A, car first, 20 scale mph</b>','<b>398 s</b>',f'{S_[2]["tried"]:,}','<b>444.8</b>','<b>taken</b>']],'',['44%','20%','9%','9%','18%'])
t6b=table(['Complete plans compared for this train','Cost','Difference'],[
 ['Plan taken','444.8',''],['FREIGHT-01 goes on to 5 instead of 4','444.8','equal: the first one found stays'],['BEER-02 is sent as far as 5 before FREIGHT-01 is planned','445.1','+ 0.3'],['PASS-01 changes to siding 7, BEER-01 stays in 14','540.1','+ 95.3: BEER-01 not back at A']],'',['58%','10%','32%'])
how='''<h2>One round of the search</h2><ol><li><b>Extend:</b> every part plan &times; every train &times; its 7 to 9 best movements.</li><li><b>Time</b> each one behind all earlier movements (previous page).</li><li><b>Drop</b> the impossible, the dearer and the doubles (same places, within 4 s).</li><li><b>Rank</b> by cost so far + least cost still to come: unavoidable wait of the beer, 6 per movement still missing.</li><li><b>Keep 40</b> (layout map: 120); 14 without an order.</li><li><b>Stop</b> when nothing cheaper is left, after 11 movements, or after 15,000 tries once a plan exists.</li></ol>'''
page('Dispatcher: How the Search Builds a Joint Plan','The search adds one movement of one train at a time, keeps the 40 most promising part plans and ends with the cheapest complete one.',
 f'<div class="r"><div style="width:600px"><h2>One beer, A to D: a free way for every train would cost 422, the plan costs 445</h2>{tree}<div style="margin-top:6px">{t4}</div><div style="margin-top:7px">{t6b}</div></div><div style="width:340px">{how}<h2 style="margin-top:6px">Cost of the plan taken</h2>{t5}</div></div><div style="margin-top:7px">{t6}</div><p class="st" style="margin-top:5px"><b>Which train gets the order:</b> the oldest order first; each free beer train is planned both ways round; lowest cost wins. Car first is used only if it saves more than 5 and only by a locomotive that has passed its reversing test (none has yet). <b>If no plan delivers the beer:</b> search again with 56 part plans and 15 movements, then with 70 and no laps for long trains.</p>')

# ---------------------------------------------------------------- page 4: time and distance
AX=['N1','L1','WW','WA','WT','WX','WE','E1','CM','E2','NW','S1','ARRS','SM']; X={}; a=0
for s in AX: X[s]=a; a+=LEN[s]
TOT=a; LOOP=LEN['N2']+LEN['L2']; W=960; PH=318; L0=150; R0=W-8
gx=lambda t:L0+t*(R0-L0)/420; gyy=lambda u:PH-4-u*(PH-22)/TOT
LH=44; ly=lambda u:PH+20+LH-u*LH/LOOP
def ax(s,u):
    if s=='WQ': return gyy(X['WT']+u*LEN['WT']/LEN['WQ'])
    if s in X: return gyy(X[s]+u)
    if s=='N2': return ly(LOOP-u)      # loop lane, end at the wellness room on top
    if s=='L2': return ly(LEN['L2']-u) if 0 else ly(LEN['L2']-u)
    return None
b=''
bands=[('N1','11 Lounge'),('WW','12 West of the fridge'),('WT','1 Loading lift A | 13 bypass'),('WE','2 Wellness room B'),('NW','3 Kitchen, east side'),('S1','4 Kitchen, south side'),('ARRS','5 Arrival curve'),('SM','6 South main track, D')]
for s,l in bands:
    y1,y2=gyy(X[s]+LEN[s]),gyy(X[s]); b+=rc(L0,y1,R0-L0,y2-y1,'#f1f2f4' if s!='WT' else '#fdf0d5')+tx(L0-6,(y1+y2)/2+4,l,12,'end')
b+=rc(L0,PH+20,R0-L0,LH,'#f1f2f4')+tx(L0-6,PH+20+LH/2+4,'14 Lounge loop',12,'end')
for t in range(0,421,30): b+=ln(gx(t),14,gx(t),PH+20+LH,'#dfe1e5',.8)+tx(gx(t),PH+20+LH+13,t,12,'middle' if t<420 else 'end')
b+=tx(L0-6,PH+20+LH+13,'seconds after the order',12,'end',400,GR)
# blocking: track held for each movement
def blocks(cl,lead):
    o=''; G0=cl['groups'][0]; later=E['claims'][E['claims'].index(cl)+1:]; first=not any(q['train']==cl['train'] for q in E['claims'][:E['claims'].index(cl)])
    for a,z,nn,pt,sc,off_,rel in cl['pieces']:
        if a<=cl['y0'] and not first: continue
        if rel is None: rel=next((q[6] for l in later if l['train']==cl['train'] for q in l['pieces'] if q[2]==nn and q[6]),None)
        k=[q for q in cl['groups'] if q[0]<=off_+1e-6]; k=k[-1] if k else None
        t0=max(0,cl['base']+k[0]+k[2]-(lead if k is not G0 or not cl['late0'] else 0)) if k and a>cl['y0'] else 0; t1_=rel if rel is not None else 420
        x=0
        for q,f_ in cl['steps']:
            if q==sc and x<=a+1e-6 and z<=x+LEN[q]+1e-6:
                u1,u2=(a-x,z-x) if f_ else (LEN[q]-(z-x),LEN[q]-(a-x)); y1,y2=ax(sc,u1),ax(sc,u2)
                if y1 is not None: o+=rc(gx(t0),min(y1,y2),gx(min(t1_,420))-gx(t0),abs(y1-y2),C[cl['train']],'none',0,'fill-opacity=".16"')
                break
            x+=LEN[q]
    return o
for cl,ld in zip(E['claims'],(2.5,3.75,3.75,2.5,15)): b+=blocks(cl,ld)
for i,n in enumerate(['BEER-01','BEER-02','FREIGHT-01']):
    run=[]; prev=None
    for t,s,f_,u in E['lines'][i]:
        y=ax(s,u); 
        if y is None: continue
        z='loop' if s in('N2','L2') else 'main'
        if prev and z!=prev: b+=pl(run,C[n],3.2 if n=='BEER-02' else 2.2)+ln(*run[-1],gx(t),y,C[n],1.4,'stroke-dasharray="3 3"'); run=[]
        run.append((gx(t),y)); prev=z
    b+=pl(run,C[n],3.2 if n=='BEER-02' else 2.2)
    if n=='BEER-02': x,y=run[0]; b+=ln(gx(0),y,x,y,C[n],3.2); x,y=run[-1]; b+=ln(x,y,gx(398),y,C[n],3.2)+f'<circle cx="{gx(398):.1f}" cy="{y:.1f}" r="5" fill="{RED}"/>'+tx(gx(398)-8,y-9,'398 s: can delivered',12.5,'end',600,RED)+tx(gx(383),y+16,'unloads 30 s',12,'middle')
    if n=='BEER-01': x,y=run[-1]; b+=ln(x,y,gx(420),y,C[n],2.2)
# simulated run
for i,n in ((0,'BEER-01'),(1,'BEER-02'),(2,'FREIGHT-01')):
    for t,cs,_ in D['trace']:
        if t%8==0 and t<=400:
            (s,f_),h,v,_cf=cs[i]; u=h if f_ else LEN[s]-h; y=ax(s,u)
            if y is not None: b+=f'<circle cx="{gx(t):.1f}" cy="{y:.1f}" r="1.7" fill="#fff" stroke="{INK}" stroke-width=".9"/>'
tg='stroke="#fff" stroke-width="4" paint-order="stroke"'
ya=ax('WT',32)
b+=tx(gx(15),ya-8,'loads 30 s',12,'middle',400,INK,tg)+tx(gx(30),gyy(X['S1']+190)-8,'BEER-02 with the order:',12.5,'start',600,C['BEER-02'],tg)+tx(gx(30),gyy(X['S1']+190)+7,'car first to 3, then 30 scale mph',12.5,'start',600,C['BEER-02'],tg)
b+=tx(gx(262),gyy(X['WE']+20),'FREIGHT-01 follows, waits 69 s in all',12.5,'start',600,C['FREIGHT-01'],tg)+tx(gx(170),ya+16,'BEER-01 stands at A, FREIGHT-01 passes on the bypass',12.5,'start',600,C['BEER-01'],tg)
b+=tx(gx(82),PH+20+36,'BEER-01 waits 36 s in the loop',12.5,'start',600,C['BEER-01'],tg)
def num(t,y,n): return f'<circle cx="{gx(t):.1f}" cy="{y:.1f}" r="8.5" fill="#fff" stroke="{INK}"/>'+tx(gx(t),y+4.2,n,12,'middle',600)
b+=num(66,ax('E1',30)+2,1)+num(50,ly(LEN['L2'])+2,2)+num(150,ax('WE',50)-8,3)+num(214,ax('S1',250)+4,4)+num(222,ax('CM',20)+18,5)
for p,d,_,_ in D['plans']:
    if p<=400: b+=f'<path d="M{gx(p):.1f} 12l-3.5 -8h7z" fill="{INK}"/>'
b+=tx(L0-6,10,'new plan made',12,'end',400,GR)
fig=svg(W,PH+20+LH+17,b,'Time and distance diagram of one beer')
t7=table(['No.','Train','Movement','Starts','Arrives','Waits','What the waiting is for'],[
 ['1','BEER-02','A (1) to kitchen east side (3)','30 s','125 s','0','car first: the other way FREIGHT-01 is head-on'],
 ['2','BEER-01','west of the fridge (12) to lounge loop (14)','35 s','65 s','0','clears section 12 for FREIGHT-01'],
 ['3','BEER-01','lounge loop (14) through B (2) to A (1)','65 s','156 s','36 s','BEER-02 must have left section 2 and its turnout'],
 ['4','BEER-02','kitchen (3) to D (6)','125 s','368 s','0','no train is ahead; unloads until 398 s'],
 ['5','FREIGHT-01','lounge (11), bypass (13), to kitchen south (4)','0 s','352 s','69 s','BEER-01: 25 s in section 12, 44 s until it is at A']],'',['4%','10%','31%','7%','7%','7%','34%'])
page('Dispatcher: One Beer, Second by Second','One order to the offices (D). The plan sends the beer out ahead of the freight train and lets the two others pass each other at the fridge.',
 f'{fig}<div style="margin-top:4px">{t7}</div><div class="r" style="margin-top:5px"><ul style="flex:1"><li><b>Lines:</b> planned head of each train. <b>Shaded:</b> track held for it. Two shades never overlap, except on the two tracks at the fridge.</li><li><b>Small circles:</b> the same trains in the simulated run. Delivered after <b>400 s</b>, planned 398 s. FREIGHT-01 is early: it only slowed down, the plan counted a stop.</li></ul><ul style="flex:1"><li><b>PASS-01</b> rests in the north siding (10) and is not drawn.</li><li><b>With the present right-of-way rules</b> the same case takes <b>423 s</b>: see the last dispatcher page.</li></ul></div><p class="st" style="margin-top:3px">Simulated with the control program, Phase 3, no loaded train waiting at D, stops of 30 s, exact speeds. Exact stopping at a lift adds 12 to 15 s per stop.</p>')

# ---------------------------------------------------------------- page 5: proof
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
right=f'''<h2>Part 2: the last placing must be safe</h2><p style="margin:0 0 3px">A placing is a list of who stands where. The program works out all of them once for each mix of directions:</p>{cnt}<ol style="margin-top:5px"><li>Join two placings if one movement leads from one to the other and its way is free.</li><li>Group placings that can be reached from each other, there and back.</li><li>A group is good if <b>all four</b> trains move inside it.</li><li>Safe = a good group can still be reached. Checked by going backwards from the good groups.</li></ol><h2 style="margin-top:7px">Why a simple &ldquo;can anyone move?&rdquo; is not enough</h2>{dead}<ul><li>FREIGHT-01 (5.95 m) and PASS-01 (5.74 m) are head to head in 4 and 5. The way past C has no place long enough for either; long trains do not run in reverse.</li><li>Both beer trains can still move, yet the long trains never will. The planner never ends a plan here.</li></ul>'''
low='''<div class="r" style="margin-top:7px"><div style="flex:1"><h2>Why late trains cannot break the proof</h2><ul><li>The proof uses the <b>order</b> only, no times.</li><li>Each stretch is given out in the order of the plan. If BEER-02 is late, FREIGHT-01 waits; it can never overtake it in the queue.</li><li>So no ring of trains waiting for each other can form.</li></ul></div><div style="flex:1"><h2>If the proof fails</h2><ul><li>The plan is thrown away before any train gets track from it.</li><li>The last proven plan stays in force; without one, every train holds.</li><li>The next attempt follows after 5 to 20 s.</li></ul></div><div style="flex:1"><h2>Basis and limits</h2><ul><li>All 16 mixes of directions: 5,048 to 5,460 of 5,460 placings are safe.</li><li>First calculation 0.1 to 0.25 s per mix on a desktop computer, then read from memory.</li><li>It assumes that no train passes its stop line.</li></ul></div></div>'''
page('Dispatcher: How a Plan Is Proven Free of Deadlock','Deadlock: trains that wait for each other for ever. A plan is used only if its order works without any clock and ends in a placing with a way out.',
 f'<div class="r"><div style="width:600px"><h2>Part 1: one movement after the other, while all other trains stand still</h2>{fig}</div><div style="width:340px">{right}</div></div>{low}')

# ---------------------------------------------------------------- page 6: release
b=''; W=570; bx=26; bw=292; rx=346; rw=W-rx
rows=[('Reports complete and no halt?','every train known, every detection explained',('every train holds','until an operator has settled the cause')),
('Is this train free to run?','no hand stop, no lift at work, direction known',('this train holds','the others go on')),
('Is more track needed yet?','track left &lt; 2 s of running + braking + 0.39 m',('not asked for yet','stays free for other trains')),
('Known clear, and held by no other train?','unknown counts as occupied',('waits before it','asked again in the next cycle')),
('Is it its turn?','no train with an earlier rank still needs it',('waits until that train has passed','the order of the plan stays')),
('Right of way agrees?','next page: turnouts clear, no overtaking, meets',('refused: the train holds','kept for 20 s, a new plan is made')),
('Turnouts confirmed in position?','position switches, not the command',('section set aside, train waits','it goes once they are confirmed'))]
rh=50; y=4
for i,(q,s,(r1,r2)) in enumerate(rows):
    b+=rc(bx,y,bw,37,'#fff',INK,1.2)+tx(bx+9,y+15,q,13,'start',600)+tx(bx+9,y+30,s,12,'start',400,GR)
    b+=f'<circle cx="11" cy="{y+18}" r="9.5" fill="{INK}"/>'+tx(11,y+22.3,i+1,12.5,'middle',600,'#fff')
    b+=arrow(bx+bw,y+18,rx-2,y+18,RED)+tx((bx+bw+rx)/2-1,y+13,'no',12,'middle',400,RED)+rc(rx,y,rw,37,'#fdf3f4',RED,1)+tx(rx+8,y+15,r1,12.5,'start',600)+tx(rx+8,y+30,r2,12,'start',400)
    b+=arrow(bx+60,y+37,bx+60,y+rh)+tx(bx+67,y+47.5,'yes',12,'start',400,'#1f7a45'); y+=rh
b+=rc(bx,y,W-bx,37,'#eef6f0','#1f7a45',1.4)+tx(bx+9,y+15,'Go as far as the end of the section given',13,'start',600)+tx(bx+9,y+30,'speed = lower of the limit and &radic;(2 &times; b &times; distance left); stop line 0.28 m before the next turnout',12)
b+=f'<circle cx="11" cy="{y+18}" r="9.5" fill="#1f7a45"/>'+tx(11,y+22.3,8,12.5,'middle',600,'#fff')
flow=svg(W,y+40,b,'Checks before each section is given')
t8=table(['A new plan is made','When'],[['Without any change','every 20 s'],['Order placed or stage finished, train late or stopped by hand, section blocked, refusal','at once, but at least 1.5 s after the last plan'],['No proven plan in force','every 5 s'],['Turn of a long train to run a lap','every 900 s at most; none starts while a beer is on order, unless it has stood for 1,500 s']],'',['50%','50%'])
t9=table(['What goes wrong','What the program does'],[
['Train late: 1.3 &times; the distance due + 0.42 m (17 in)','plans as if it stood for 60 s; others go first where possible'],
['Not detected: 2.0 &times; the distance due + 0.83 m (33 in)','every train holds; an operator must say where it is'],
['Seen where it has no permission','every train holds, then a plan from the new place'],
['Section given turns unknown or occupied','train stops before it, or on the turnout'],
['Refused for a head-on meet for 15 s','the other train is held, so the first can go'],
['No plan for 120 s','plans without the right-of-way rules, so trains close up as far as those allow'],
['Error in the planner itself','every train holds, with the reason shown']],'',['46%','54%'])
t10=table(['Time for one plan, desktop PC','Typical','Longest'],[['Layout map, one order, 64 runs','9 ms','0.6 s'],['All 720 runs, up to 30 orders/h','32 ms','8.4 s'],['Control program','0.1 s','4.4 s'],['Raspberry Pi 5 (will run it)','not known','not known']],'',['60%','20%','20%'])
t11=table(['Beer delivery time, simulated','Median','90 %','Longest'],[['One order to B, 31 beers','106 s','109 s','146 s'],['One order to D, loaded train there, 33','31 s','31 s','266 s'],['Four orders at once, 192 beers','356 s','663 s','1,068 s']],'',['52%','15%','18%','15%'])
page('Dispatcher: How Each Step Is Released, and What Can Refuse It','A plan moves nothing. Each section is asked for one at a time, at most two ahead, and every check can stop the train.',
 f'<div class="r"><div style="width:{W}px"><h2>Checks for each train, in the order of the plan, in every cycle</h2>{flow}</div><div style="width:370px">{t8}<div style="height:6px"></div>{t9}</div></div><div class="r" style="margin-top:7px"><div style="width:300px">{t10}</div><div style="width:310px">{t11}</div><div style="width:310px"><h2>Limits known today</h2><ul><li><b>No automatic stop at the section end yet.</b> Without it 7 of 8 runs were unsafe at 30 % speed error, 2 of 8 at 10 %, none at exact speed.</li><li><b>An order stays with its train.</b> With four orders the train at D is sometimes sent to B; the order for D then waits 10 min.</li><li><b>Two beer trains carry 20 to 23 beers/h</b> at most.</li></ul></div></div><p class="st" style="margin-top:4px"><b>After step 8:</b> command gate (dry run: prints, sends nothing), then the EX-CSB1 command station, the only unit that drives trains. The planner is not connected to either. The emergency stop does not pass through this program. Delivery times: layout map, Phase 3, stops of 30 s, without right-of-way rules and exact stopping.</p>')
# ---------------------------------------------------------------- page 7: right of way
Q=json.load(open(HERE+'row.json')); W=960; PH=246; L0=150; R0=W-8; LH=40; gx=lambda t:L0+t*(R0-L0)/430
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
 ['<b>2</b>','62 s','BEER-02: from 2 to b; BEER-01: from 12 to 14','head-on, no free passing track between them: both hold','BEER-01 stands 21 s, then the beer 18 s'],
 ['<b>3</b>','124 s','FREIGHT-01: from 11 to 12','no overtaking behind BEER-01, then head-on','stands 25 s more, until 149 s'],
 ['<b>4</b>','355 s','FREIGHT-01: from 4 to 5','a meet once decided is kept until both are clear','no entry for 39 s; no loss for the beer']],'',['4%','7%','27%','32%','30%'])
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
io.open(HERE+'73-dispatcher.html','w',encoding='utf-8',newline='\n').write('\n'.join(pages))
print('pages',len(pages))
