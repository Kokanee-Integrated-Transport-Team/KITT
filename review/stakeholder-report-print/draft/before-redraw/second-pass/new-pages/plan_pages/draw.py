"""Draws the redrawn plan pages (one question per page) and writes them into the report chapters:
20-layout (page 2 on), 21-test-table, 67-wye, 68-turning, 15-overview (page 1). python -I draw.py: writes out/*.html only.   ... take: also into chapters/ and new-pages/.
Track lines: map-live/index.html and turning/final_check.py. Test table lines: before-redraw/21-test-table.html. Rails: flat/wye.html."""
import io,math,os,re,sys
sys.dont_write_bytecode=True
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.normpath(D+'/../..'); O=os.path.normpath(R+'/../..')
rd=lambda f:io.open(f,encoding='utf-8').read()
GREEN,RED,BLUE,INK,GR,LINE,WALL,DARK='#12863c','#c8102e','#0000dd','#2f3034','#6c6d6f','#b4b6bb','#dfe0e3','#55575c'
FONT="D-DIN,Bahnschrift,'Segoe UI',sans-serif"
def T(x,y,s,fs=18,b=0,c=INK,a='start'): return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs}" font-weight="{600 if b else 400}" fill="{c}" text-anchor="{a}">{s}</text>\n'
def ML(x,y,s,fs=18,b=0,c=INK,a='start',lh=23): return ''.join(T(x,y+lh*i,t,fs,b,c,a) for i,t in enumerate(s.split('|')))
def head(q,ans): return T(0,26,q.upper(),26,0,GR)+T(0,62,ans,20,1)
def note(*l): return ''.join(T(0,704-23*(len(l)-1-i),s,17,0,GR) for i,s in enumerate(l))
def page(q,ans,body,foot=()): return q,head(q,ans)+body+note(*foot)
def sec(q,o): return f'<section class="wide" style="height:7.15in"><svg viewBox="0 0 1000 715" style="display:block;width:10in;height:7.15in" xmlns="http://www.w3.org/2000/svg" font-family="{FONT}" fill="{INK}"><title>{q}</title>\n<rect width="1000" height="715" fill="#fff"/>\n{o}</svg></section>\n'
def dot(x,y,c=INK): return f'<circle cx="{x}" cy="{y}" r="4" fill="{c}"/>'
def lead(x1,y1,x2,y2,c=INK): return f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{c}" stroke-width="1.5" fill="none"/>'
def tag(x,y,s,c=INK,r=13,dash=''): return f'<rect x="{x-r:.1f}" y="{y-r:.1f}" width="{2*r}" height="{2*r}" rx="3" fill="#fff" stroke="{c}" stroke-width="1.8" {dash}/>'+T(x,y+r*.5,s,r*1.4,1,c,'middle')
def table(cols,rows,y,fs=18,lh=22,pad=13,bold0=1,hd=1):
    """cols: (x, title, anchor); rows: cells, | = new line, *..* at the start = bold; y: first line"""
    o=''.join(ML(x,y,t,17,0,GR,a,20) for x,t,a in cols) if hd else ''; y+=(12+20*max(t.count('|') for _,t,_ in cols)) if hd else 0
    for r in rows:
        n=max(c.count('|') for c in r)+1; h=n*lh+2*pad-6; o+=f'<path d="M0 {y}H1000" stroke="#dcdde1"/>'
        for i,((x,_,a),c) in enumerate(zip(cols,r)):
            b=(i==0 and bold0) or c.startswith('*'); o+=ML(x,y+pad+lh*.62,c.lstrip('*'),fs,b,INK,a,lh)
        y+=h
    return o+f'<path d="M0 {y}H1000" stroke="#dcdde1"/>'
def bul(B,x=230,y=160,lh=27,gap=45):
    o=''
    for a,b in B:
        o+=dot(5,y-7)+T(26,y,a,20,1)+ML(x,y,b,20,lh=lh); y+=lh*b.count('|')+lh+gap-10
    return o
# ---------------------------------------------------------------- the plan
h=rd(O+'/map-live/index.html'); P={k:v for k,v in re.findall(r"\b([A-Z][A-Z0-9]{0,4}):'(M[^']+)'",h)}
WP='M478 554.5H74.5V120H907.2V495.1H601V484M601 455V348.8M74.5 405H478V554.5M800.1 120V277.3H907.2'
PH1='L2 WW WA WT WQ WX WE N2'.split(); PH2='L1 L3 N1 WTOP WJ WC WLOW S1 NW E2 CM E1'.split(); PH3='WYE NA NB NM NS UT SM SS ARRS'.split()
def track(ks,c,w,x=''): return ''.join(f'<path d="{P[k]}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>\n' for k in ks)
class Plan:
    """a plan at scale k with its upper left corner at (ox, oy); X, Y: map place to page place"""
    def __init__(s,ox,oy,k): s.ox,s.oy,s.k=ox,oy,k
    def X(s,x): return (x-74)*s.k+s.ox
    def Y(s,y): return (y-120)*s.k+s.oy
    def draw(s,inner,wall=2.6): return f'<g transform="translate({s.ox-74*s.k:.1f} {s.oy-120*s.k:.1f}) scale({s.k:.4f})"><path d="{WP}" fill="none" stroke="{WALL}" stroke-width="{wall}"/>{inner}</g>\n'
    def t(s,x,y,l,fs=16,b=0,c='#7b7d82',a='middle',lh=19): return ML(s.X(x),s.Y(y),l,fs,b,c,a,lh)
    def tag(s,x,y,l,c=INK,r=13,dash=''): return tag(s.X(x),s.Y(y),l,c,r,dash)
    def lead(s,x1,y1,x2,y2,c=INK): return lead(s.X(x1),s.Y(y1),s.X(x2),s.Y(y2),c)
def hatch(p): return ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{z}" rx="1" fill="#fff" stroke="{INK}" stroke-width="1.8"/>' for x,y,w,z in ((796,135,8,25),(879,273,25,8)))
# ---- 20-layout
def l1():
    p=Plan(62,116,1.05); g=p.draw(track(PH1+PH2+PH3,DARK,4.5))
    g+=p.t(842,238,'Wellness|room')+p.t(745,410,'Kitchen')+p.t(276,515,'Offices and boardroom')+p.t(325,346,'Workstations')+p.t(540,200,'Lounge')
    g+=p.tag(836,133,'A',GREEN)+p.tag(872,212,'B',BLUE)+p.tag(302,404,'D',BLUE)+p.tag(594,402,'C',GR,12,'stroke-dasharray="4 3"')
    g+=p.t(742,142,'Loading,|beside the fridge',18,1,GREEN,'end',22)+p.lead(747,141,821,135,GREEN)
    g+=p.t(742,215,'Unloading,|wellness room',18,1,BLUE,'end',22)+p.lead(747,214,857,212,BLUE)
    g+=p.t(320,431,'Unloading, offices',18,1,BLUE,'start')
    g+=p.t(612,398,'optional|later stop',16,0,GR,'start')
    g+=p.t(750,268,'Windermere Line',18,1,INK,'end')+p.t(740,489,'Nelson Line',18,1,INK)+p.t(320,286,'BC Rail Port Line',18,1,INK)
    y=p.Y(541); a=p.X(640); g+=f'<path d="M{a} {y}h{5*36.1*1.05:.1f}M{a} {y-5}v10M{a+5*36.1*1.05:.1f} {y-5}v10" stroke="{INK}" stroke-width="1.4"/>'+T(a+94,y-9,'approx. 5 m (16 ft)',16,0,INK,'middle')
    return page('Where does the railway go?','From the fridge in the wellness room, around the kitchen, to the offices.',g,
        ('Plan view, all three phases. Preliminary design, not constructed. Trains run both ways round.','Lengths are scaled from the drawing, estimated tolerance ±15 %, subject to field verification.'))
def phase(q,ans,new,old,later,lab,F,foot,k=.8):
    p=Plan(2,128,k); g=p.draw(track(later,'#e3e4e7',4)+track(old,DARK,4.5)+track(new,GREEN,8)+(hatch(p) if 'WW' in new else ''))+lab(p)
    x=700
    for i,(n,a,b) in enumerate(F): y=165+i*122; g+=T(x,y,n,32,1,GREEN if i<2 else INK)+T(x,y+28,a,18)+ML(x,y+51,b,17,0,GR)
    return page(q,ans,g,foot)
def l2():
    lab=lambda p:p.t(847,247,'Wellness|room')+p.t(720,410,'Kitchen')+p.t(276,490,'Offices')+p.tag(836,130,'A')+p.tag(866,205,'B',r=12)+p.t(735,150,'Loading at A',18,1,INK,'end')+p.t(735,215,'Unloading at B',18,1,INK,'end')+p.lead(740,143,816,133)+p.lead(740,208,850,205)+p.t(770,345,'4 prepared turnouts',17,0,GR)+p.lead(760,327,760,302,GR)+p.lead(862,336,885,292,GR)
    return phase('What does Phase 1 add?','One loop through the wellness room, and already a complete beer delivery.',PH1,[],PH2+PH3,lab,
        (('16 m','of track (52 ft)','Windermere Line'),('6 turnouts','track switches','2 in use, 4 prepared for Phase 2'),('2 wall openings','with hatches, in the wellness room','approval outstanding')),
        ('Green: new in this phase. Pale grey: later phases. White boxes: wall hatches.','Prepared turnout: laid now, so that finished track is not reopened. Its signal towards missing track stays red.'))
def l3():
    lab=lambda p:p.t(847,247,'Wellness|room')+p.t(800,400,'Kitchen')+p.t(276,490,'Offices')+p.tag(836,130,'A')+p.tag(866,205,'B',r=12)+f'<g transform="translate({p.ox-74*p.k:.1f} {p.oy-120*p.k:.1f}) scale({p.k})">'+track(['WB'],GREEN,4,'stroke-dasharray="7 7"')+'</g>'+p.t(616,385,'Siding at C,|proposed to|be left out',17,0,INK,'start',21)+p.lead(612,392,553,400)
    return phase('What does Phase 2 add?','A second loop, around the kitchen, that connects to the first one.',PH2,PH1,PH3,lab,
        (('28 m','of new track (92 ft)','Nelson Line; 44 m (144 ft) in total'),('6 turnouts','more, 12 in total','8 in use, 4 prepared for Phase 3'),('No new stop','for beer is required','C, Creston and Nelson are optional')),
        ('Green: new in this phase. Dark grey: Phase 1. Pale grey: Phase 3.','The figures still include the siding at C, with 2 turnouts. Reason to leave it out: see Layout Study.','Creston and Nelson: two optional sidings on the east side of the kitchen, with 4 more turnouts, not included.'))
def l4():
    lab=lambda p:p.t(847,247,'Wellness|room')+p.t(720,390,'Kitchen')+p.t(276,490,'Offices')+p.tag(836,130,'A')+p.tag(866,205,'B',r=12)+p.tag(302,404,'D',r=12)+p.t(322,428,'Unloading at D',18,1,INK,'start')+p.t(325,347,'two passing sidings',17,0,GR)+p.t(540,285,'Fort Langley wye',17,0,GR)
    return phase('What does Phase 3 add?','A long line past the offices, with a second place where beer is unloaded.',PH3,PH1+PH2,[],lab,
        (('50 m','of new track (164 ft)','BC Rail Port Line; 94 m (308 ft) in total'),('4 turnouts','more, 16 in total','all in use'),('6 routes','to choose from for each train','1 in Phase 1, 2 in Phase 2')),
        ('Green: new in this phase. Dark grey: Phases 1 and 2. Wye: a junction where a train can turn round.','The totals still include the siding at C, with 2 turnouts, which the Layout Study recommends leaving out.'))
def l5():
    x0,k=250,92; o=''; y=150
    def row(y,n,v,l,c,r): return T(x0-16,y+7,n,19,1,INK,'end')+f'<rect x="{x0}" y="{y-15}" width="{v*k:.1f}" height="30" fill="{c}" rx="2"/>'+T(x0+(5.1 if v==4.9 else v)*k+12,y+7,l,18)+T(x0+v*k+12+88,y+7,r,17,0,GR)
    o+=T(0,y-32,'Trains',18,0,GR); 
    for n,v,l,r in (('Freight train',5.1,'5.1 m (17 ft)',''),('Passenger train',4.9,'4.9 m (16 ft)',''),('Beer train',.45,'450 mm (18 in)','')): o+=row(y,n,v,l,BLUE,r); y+=42
    y+=50; o+=T(0,y-32,'Sidings, clear length',18,0,GR)
    for n,v,l,r in (('North office siding',6.4,'6.4 m (21 ft)',''),('South office siding',6.1,'6.1 m (20 ft)',''),('Siding at A',1.2,'1.2 m (4 ft)',''),('Siding at C',1.2,'1.2 m (4 ft)','proposed to be left out'),('Creston, optional',.7,'700 mm (28 in)',''),('Nelson, optional',.6,'600 mm (24 in)','')): o+=row(y,n,v,l,LINE,r); y+=42
    o+=f'<path d="M{x0+5.1*k} 126V{y-184}" stroke="{BLUE}" stroke-width="1.5" stroke-dasharray="5 4"/>'
    return page('Which trains fit into which siding?','Long trains fit only into the two office sidings; a beer train fits into every siding.',o,
        ('Siding: a second track beside the main track, where one train lets another pass. Lengths are estimates, not measured.','Phase 1 runs a shorter freight train, 1.8 m (6 ft). In Phase 2 the long one can stand on the south side of the kitchen.','North siding: up to 2 locomotives and 25 box cars. South siding: 24 box cars.'))
def l6():
    rows=[('Windermere Line|233 km (145 mi)','From Golden along the Columbia|River, past Radium Hot Springs|and Canal Flats, to Fort Steele','Long coal trains of|Canadian Pacific','Mainly coal to the coast,|some mixed freight (CPKC)'),
          ('Nelson Line|222 km (138 mi)','From Cranbrook past Creston,|then along Kootenay Lake to|Nelson; until about 1931 by barge','Lead and zinc freight|for the smelter in Trail','Freight only, as the Kootenay|Valley Railway of CPKC|(to be confirmed)'),
          ('BC Rail Port Line|approx. 40 km (25 mi)','From Langley through Surrey|and Delta to the port at|Roberts Bank','Coal trains of three|railways, on BC Rail track','Owned by the province;|coal trains, and container|trains since 1997')]
    return page('Which real railways are the lines named after?','Three lines in British Columbia; each phase of the layout carries the name of one.',table([(0,'Line and actual length','start'),(215,'Route','start'),(505,'Mid 1990s','start'),(745,'Today','start')],rows,150,18,23,20),
        ('CPKC: Canadian Pacific Kansas City, the successor of Canadian Pacific.',))
# ---- 21-test-table
OLD=rd(R+'/before-redraw/21-test-table.html'); E=re.findall(r'<(?:path|rect|circle)[^>]*>',OLD); dd=lambda i:re.search(r' d="([^"]*)"',E[i])[1]
TODAY=list(range(14,27)); EAST=[13]; NEW=list(range(27,51))+[53,54,55,56]; RV=86
def tp(ix,c,w,x=''): return ''.join(f'<path d="{dd(i)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" {x}/>' for i in ix)
def tt(ox,oy,k,inner): return f'<g transform="translate({ox-46*k:.1f} {oy-114*k:.1f}) scale({k})">{inner}</g>'
def sheet(x,fill='#fafafb'): return f'<rect x="{x}" y="114" width="474.3" height="237.1" fill="{fill}" stroke="{LINE}" stroke-width="1.5"/>'
def b1():
    k=1.05; ox,oy=2,196; X=lambda x:(x-46)*k+ox; Y=lambda y:(y-114)*k+oy
    g=tt(ox,oy,k,sheet(46)+sheet(520.3)+tp(EAST,GR,2,'stroke-dasharray="2 5"')+tp(TODAY,DARK,4)+tp(NEW,BLUE,4.5)+tp([RV],BLUE,4.5)+f'<rect x="621" y="332" width="8" height="19" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    y=170; g+=f'<path d="M{X(46)} {y}H{X(520.3)-6}M{X(520.3)+6} {y}H{X(994.5)}" stroke="{GR}" stroke-width="1.3"/>'
    for x,s,c in ((283,'Today’s table, 2.44 m (8 ft)',INK),(757,'New second table, 2.44 m (8 ft)',BLUE)): g+=T(X(x),y-14,s,19,1,c,'middle')
    g+=T(X(283),Y(238),'One oval with two short sidings',18,0,INK,'middle')
    def c(x,y,l,a='middle'): return ML(x,y,l,18,1,BLUE,a,22)
    g+=c(X(738),Y(158),'Loading, in a siding|where trains pass')+c(X(610),Y(320),'Unloading')+c(X(692),Y(236),'Turning track','start')
    g+=c(X(945),Y(208),'Track for|locomotive|settings','end')
    g+=ML(X(585),Y(351)+34,'Mock-up of a|wall hatch',17,0,INK,'middle',21)+lead(X(604),Y(351)+18,X(623),Y(351)+3)
    g+=ML(X(345),Y(351)+34,'Dotted: curve that is removed',17,0,GR,'middle')+lead(X(400),Y(351)+18,X(470),Y(304),GR)
    return page('What is added to the test table?','A second table with a turning track, a loading place and an unloading place. Not yet approved.',g,
        ('Plan view, to scale. Both tables are 1.22 m (4 ft) deep; together they are 4.88 m (16 ft) long.','Proposed, not constructed. Dimensions are from the plan and must be verified on the table.'))
def b2():
    rows=[('Turn a train round','no','yes, up to 1.2 m (3 ft 11 in) long'),('Exchange the rail polarity,|needed for turning','no','yes, on one separate section'),('Two trains pass at a siding','no, only 275 mm (11 in)|of clear siding','yes, each up to 475 mm (19 in);|650 mm (26 in) of clear siding'),
          ('Load and unload a can','no','yes, at table height, with a|stand-in for the unloader'),('Pass a wall hatch','no','yes, a mock-up'),('Laps','one, 5.85 m (19 ft 3 in)','two, 6.5 m (21 ft 3 in)|and 10.8 m (35 ft 6 in)')]
    return page('What can the larger table prove?','It can try turning, passing and beer handling before anything is mounted overhead.',table([(8,'Test','start'),(360,'Today’s table','start'),(640,'With the second table','start')],rows,135,19,23,15),
        ('Clockwise trains turn forward; the others must back up once.','Calculated from the plan. The beer train is assumed to be 450 mm (18 in) long, not measured.'))
def b3():
    rows=[('8','Turnouts','track switches; 4 right-hand, 4 left-hand'),('7','Turnout controllers','one per turnout; the eighth turnout stays locked for later use'),('11','Occupancy detectors','sense a train by the current it draws'),('10 m (33 ft)','Flexible track','12 lengths of 900 mm (36 in)'),('1','Plywood sheet with legs','1.22 x 2.44 m (4 x 8 ft), with a clear edge strip against falling cars')]
    rows=[(a,'*'+b,c) for a,b,c in rows]
    return page('What must be purchased for the second table?','Mainly eight turnouts with their controllers. Nothing has been ordered.',table([(8,'Quantity','start'),(170,'Item','start'),(440,'Remark','start')],rows,145,19,23,18),
        ('Estimate. Not yet counted: signals, barrier arms, controllers of the two stations, supply for the turning section.',))
def b4():
    k=.58; o=''; f=lambda ox,oy,inner:tt(ox,oy,k,inner); cl='<clipPath id="ttc{0}"><rect x="{1}" y="100" width="{2}" height="270"/></clipPath>'
    S=[('1','Second table completed','beside the oval, which stays in use'),('2','Tables bolted together','rails cut at the joint between the tables'),('3','East curve replaced last','with the two turnouts that lead to it')]
    for i,(n,a,b) in enumerate(S):
        y=112+i*178; x=0; ga=34 if i==0 else 0
        o+=f'<circle cx="20" cy="{y+48}" r="19" fill="{BLUE}"/>'+T(20,y+55,n,21,1,'#fff','middle')+T(54,y+55,a,20,1)+T(54,y+83,b,17,0,GR)
        old=sheet(46)+tp(TODAY,DARK,5)+(tp(EAST,DARK,5) if i<2 else ''); nw=sheet(520.3)+tp(NEW+[RV],BLUE if i==0 else DARK if i==1 else DARK,5)
        c=f'<clipPath id="ttc{i}"><rect x="520.3" y="100" width="480" height="270"/></clipPath><clipPath id="ttd{i}"><rect x="380" y="100" width="142" height="270"/></clipPath>'
        o+=f(400,y,c+old)+f(400+ga-(0),y,f'<g clip-path="url(#ttc{i})">{nw}</g>')
        if i==1: o+=f(400,y,f'<path d="M520.3 104V361" stroke="{BLUE}" stroke-width="6"/>')
        if i==2: o+=f(400,y,f'<g clip-path="url(#ttd{i})">'+tp([27,28,29,30,31,32,33,38,53],BLUE,6)+f'</g><g clip-path="url(#ttc{i})">'+tp([33],BLUE,6)+'</g>')
    return page('In which order is the second table constructed?','The new table first, today’s oval last, so that testing stops for the shortest time.',o,
        ('Blue: the work of that step. All other track on today’s table stays, unless measurement shows that its sidings must be wider.',))
def checks(L,y=165,gap=62):
    return ''.join(f'<rect x="1" y="{y+i*gap-20}" width="24" height="24" rx="3" fill="none" stroke="{GR}" stroke-width="2"/>'+T(44,y+i*gap,a,20,1)+T(390,y+i*gap,b,19) for i,(a,b) in enumerate(L))
def b5():
    return page('What must be true before the expansion starts?','Six conditions. None is recorded as met, and the track is without power.',checks((('Power permitted again','see Re-Energizing the Test Track'),('Table and trains measured','the plan is then calculated again'),('Two short circuits corrected','both in the south track sections of the oval'),('One full lap recorded','on today’s oval'),('Two trains follow each other','automatically, on today’s oval'),('Every stop function shown','on today’s oval'))),
        ('Until then the track plan is not changed. The expansion itself also needs approval.',))
def b6():
    rows=[('Loaded cars collide','two can cars collide on tracks 61 mm (2.4 in) apart; at|today’s 51 mm (2 in) a can car touches a locomotive','car width, assumed 66 mm (2.6 in), and|then the track spacing'),('Unloader does not fit','the unloader as drawn is too large for the table','test with a stand-in only'),('Unloading place too short','by 17 mm (0.7 in) for the beer train','train length to be measured'),
          ('Polarity exchange','it must act before the overcurrent protection trips','bench test; the separate section may grow|to the far loop, 3.8 m (12 ft 6 in)'),('Not designed','signals, train rules and power of the turning track','design'),('Space','access is needed along both long sides','location to be confirmed')]
    return page('What is still unsolved on the larger test table?','Two loaded cars would collide on neighbouring tracks as drawn; five more points are open.',table([(8,'Point','start'),(235,'Finding','start'),(660,'What settles it','start')],rows,130,18,22,14),
        ('Findings are calculated from the plan. The table, the trains and a loaded car have not been measured.',))
# ---- 67-wye
WY=rd(R+'/flat/wye.html'); SV={i:re.search(r'<svg class="o" id="%s".*?</svg>'%i,WY,re.S)[0] for i in ('oa','ob')}
def rails(i): return ''.join(m for m in re.findall(r'<path[^>]*?/?>(?:</path>)?',SV[i]) if len(m)>400)
def w1():
    k=1.33; o=''
    for x,t,i in ((0,'Without a separate section',"oa"),(520,'With a separate section',"ob")):
        o+=T(x,128,t,21,1)+f'<g transform="translate({x-20} {116}) scale({k})">'+rails(i)+'</g>'
    X=lambda x:x*k-20; Y=lambda y:y*k+116
    o+=f'<circle cx="{X(169.5):.0f}" cy="{Y(187):.0f}" r="24" fill="none" stroke="{RED}" stroke-width="3"/>'+lead(X(169.5)+24,Y(187),X(169.5)+62,Y(187),RED)+ML(X(169.5)+70,Y(187)-5,'Short circuit: the red rail|meets the black rail',18,1,RED)
    Z=lambda x:x*k+500
    o+=lead(Z(169.5),Y(60),Z(169.5),Y(42),INK)+T(Z(169.5),Y(36),'both rails cut',18,1,INK,'middle')
    o+=lead(Z(163),Y(108),Z(222),Y(150),INK)+T(Z(226),Y(156),'both rails cut',18,1)
    o+=ML(Z(24),Y(135),'Blue: own supply,|its polarity can|be exchanged',18,1,BLUE)
    o+=ML(0,482,'A train that turns comes back with|its left and right wheels exchanged.',19,lh=26)+ML(520,482,'The blue rails take the polarity that|the train needs, so both ends fit.',19,lh=26)
    return page('Why does a turning track cause a short circuit?','Where the track turns back on itself, the left rail meets the right rail.',o,
        ('The two rails carry the train power, like the two poles of a battery. Polarity: which rail is connected to which pole.','Proposed, not constructed or tested.'))
def w2():
    rows=[('Cuts in both rails','separate the section from all other track','a permanent short circuit'),('Own supply, exchanges|polarity by itself','reacts to the first wheel that bridges a cut|with the wrong polarity, within 5 ms','the protection of the next section trips|and stops all trains there'),('Section longer than|any train','holds the whole train between the cuts: 11.4 m|(37 ft) or more, longest train 5.1 m (17 ft)','a train bridges two cuts at once,|and no polarity is right'),
          ('Power check','confirms that the section is energized|before its signal clears','a train enters dead track and stalls'),('Reservation','one train’s whole way is reserved; all trains|at the cuts need the same polarity','two trains need opposite polarity|at the same time'),('Occupancy detector','reports a train in the section, one detector|for each side of a cut','a second train enters')]
    return page('What prevents a short circuit while a train turns?','Six provisions together. All are designed on paper, none is installed.',table([(8,'Provision','start'),(240,'What it does','start'),(655,'What it prevents','start')],rows,128,18,22,14),
        ('Software cannot replace the cuts: they must be made when the track is laid.','5 ms: from the program of the command station, to be proven by a bench test. Lengths are scaled from the plan.'))
# ---- 68-turning
sys.path.insert(0,O+'/turning')
import final_check as F
F.raw=lambda path:P
F_=lambda ts:(lambda tr:(tr,F.Net(tr,F.GTS if ts else F.GAPS)))(F.track(O+'/map-live/index.html',3,ts,ts))
pd=lambda p:'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in p[::5]+[p[-1]])
WIN=['WW','WA','WT','WX','WE','WQ']; PORT=['NB','NM','NS','UT','SM','SS','ARRS']
FAR={'W-G1':1,'W-G2':1,'W-G3':0,'W-G4':0,'P-G1':0,'P-G2':0,'P-G3':1,'P-G4':1}
def parts(tr,n):
    q={k:[('W' if k in WIN else 'P' if k in PORT else 'O',p)] for k,p in tr.items() if k!='WB'}
    for g,f in FAR.items():
        if g in n.g:
            a,d,_=n.g[g]; u,v=F.cut(tr[a],d); c=g[0]; q[a]=[('O' if f else c,u),(c if f else 'O',v)]
    return q
def pl(p,c,w,x=''): return f'<path d="{pd(p)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="butt" stroke-linejoin="round" {x}/>'
def tick(n,tr,g,s=1.3,c=INK):
    a,d,_=n.g[g]; b=F.cut(tr[a],d)[1]; x,y=b[0]; q=next(z for z in b if math.dist(z,b[0])>1); e=math.dist(q,b[0]); u,v=(q[0]-x)/e,(q[1]-y)/e; h=7*s
    return f'<path d="M{x-u*2.6*s-v*h:.1f} {y-v*2.6*s+u*h:.1f}L{x-u*2.6*s+v*h:.1f} {y-v*2.6*s-u*h:.1f}M{x+u*2.6*s-v*h:.1f} {y+v*2.6*s+u*h:.1f}L{x+u*2.6*s+v*h:.1f} {y+v*2.6*s-u*h:.1f}" stroke="{c}" stroke-width="{2*s}"/><path d="M{x-v*h:.1f} {y+u*h:.1f}L{x+v*h:.1f} {y-u*h:.1f}" stroke="#fff" stroke-width="{2.6*s}"/>'
def secmap(ts,col,w,ticks=True):
    tr,n=F_(ts); q=parts(tr,n); o=''.join(pl(p,col[c],w[c]) for k in q for c,p in q[k] if c=='O')+''.join(pl(p,col[c],w[c]) for k in q for c,p in q[k] if c!='O'); return o+(''.join(tick(n,tr,g) for g in n.g) if ticks else ''),tr,n
def r1():
    p=Plan(62,120,1.05); m,tr,n=secmap(False,{'W':GREEN,'P':BLUE,'O':LINE},{'W':8,'P':8,'O':4})
    g=p.draw(m)+p.t(842,225,'Wellness|room')+p.t(800,420,'Kitchen')+p.t(276,515,'Offices and boardroom')+p.t(650,160,'Lounge')
    g+=p.t(748,195,'Wellness section,|11.4 m (37 ft)',19,1,GREEN,'end',24)+p.t(325,336,'Office section,|approx. 30 m (98 ft)',19,1,BLUE,'middle',24)
    for x,y,r in ((760.5,287,36),(556,312,40)): g+=f'<circle cx="{p.X(x):.0f}" cy="{p.Y(y):.0f}" r="{r*1.05:.0f}" fill="none" stroke="{INK}" stroke-width="2"/>'
    g+=p.t(760,350,'Junction 1:|lounge triangle',18,1,INK,'middle',22)+p.t(560,238,'Junction 2:|Fort Langley wye',18,1,INK,'middle',22)
    x=p.X(100); y=p.Y(170); g+=f'<rect x="{x:.0f}" y="{y:.0f}" width="{5.1*36.1*1.05:.0f}" height="11" rx="3" fill="{INK}"/>'+T(x,y-10,'Longest train, 5.1 m (17 ft), same scale',17)
    return page('Where can a train turn round?','At two junctions, because the track beyond each one is longer than any train.',g,
        ('Turning: a train leaves the coloured section by the other arm of the junction and then runs the opposite way round.','Coloured: separate track sections whose polarity can be exchanged, with both rails cut at their ends (double bars).','Junction 1 can be used from Phase 2, junction 2 from Phase 3. Proposed, not constructed or tested; lengths are scaled from the plan.'))
def r2():
    tr,n=F_(True); q=parts(tr,n); W=n.w; way=[(k.strip('-'),k[0]!='-') for k in 'WTOP N1 L1 WW WA WT WX WE N2 N2b -L3 -N1 -WTOP'.split()]
    def along(a,b):
        o=[]; s=0
        for k,f in way:
            z=tr[k] if f else tr[k][::-1]; L=W[k]; lo,hi=max(a-s,0),min(b-s,L)
            if hi>lo+.01:
                u=F.cut(z,lo)[1] if lo>0 else z; o+=F.cut(u,hi-lo)[0] if hi-lo<F.ln(u)-.01 else u
            s+=L
        return o
    def at(k): 
        s=0
        for a,f in way:
            if a==k: return s
            s+=W[a]
    L=5.1*F.M; g3=at('N2')+n.g['W-G3'][1]; g1=at('L1')+n.g['W-G1'][1]; end=g3+(W['N2']-n.g['W-G3'][1])+W['N2b']+W['L3']+8
    pos=[g1-42,g3-13,end+62]; S=[('1','Enter','The section has the polarity|of the track before it.'),('2','Exchange','The whole train is inside.|The polarity is exchanged.'),('3','Leave','The train heads back the way it|came, locomotive still in front.')]
    o=''; k=.98; bx=(612,125,310,205)
    for i,(num,a,b) in enumerate(S):
        x=i*344; c=GREEN if i==0 else BLUE
        s=f'<svg x="{x}" y="185" width="{bx[2]*k:.0f}" height="{bx[3]*k:.0f}" viewBox="{bx[0]} {bx[1]} {bx[2]} {bx[3]}"><path d="{WP}" fill="none" stroke="{WALL}" stroke-width="2.5"/>'
        s+=''.join(pl(p,LINE,4) for z in q for t,p in q[z] if t!='W' and z not in('TB','TS'))+''.join(pl(p,c,7) for z in q for t,p in q[z] if t=='W')+tick(n,tr,'W-G1',1.1)+tick(n,tr,'W-G2',1.1)+tick(n,tr,'W-G3',1.1)+tick(n,tr,'W-G4',1.1)
        t=along(max(0,pos[i]-L),pos[i]); s+=('' if i==2 else pl(t,'#fff',15))+pl(t,INK,11)
        b2=t[-1]; a2=next(z for z in reversed(t) if math.dist(z,b2)>5); an=math.degrees(math.atan2(b2[1]-a2[1],b2[0]-a2[0])); s+=f'<path transform="translate({b2[0]:.1f} {b2[1]:.1f}) rotate({an:.0f})" d="M0 -10L16 0L0 10z" fill="{INK}"/>'
        o+=s+'</svg>'+f'<circle cx="{x+17}" cy="138" r="17" fill="{INK}"/>'+T(x+17,145,num,20,1,'#fff','middle')+T(x+44,146,a,22,1)+ML(x,428,b,19,lh=26)
    o+=f'<path d="M0 514h34" stroke="{GREEN}" stroke-width="7"/>'+T(44,520,'polarity that fits the entry',18)+f'<path d="M344 514h34" stroke="{BLUE}" stroke-width="7"/>'+T(388,520,'polarity that fits the exit',18)+f'<rect x="688" y="508" width="34" height="11" rx="2" fill="{INK}"/>'+T(732,520,'longest train, to scale',18)
    return page('How does a train turn?','It runs through the separate section and leaves by the other arm of the junction.',o,
        ('Example: the lounge triangle. The Fort Langley wye works in the same way. Which trains can turn: see the next page.','The exchange is automatic. It happens when the first wheel reaches the cut at the exit. Not constructed or tested.'))
def r3():
    p=Plan(62,120,1.05); m,tr,n=secmap(True,{'W':LINE,'P':LINE,'O':LINE},{'W':4,'P':4,'O':4},False)
    g=p.draw(m+pl(tr['TB'],'#fff',13)+pl(tr['TB'],BLUE,9)+pl(tr['TS'],'#fff',13)+pl(tr['TS'],BLUE,9))+p.t(842,215,'Wellness|room')+p.t(276,515,'Offices and boardroom')+p.t(690,180,'Lounge')
    g+=p.t(858,365,'Short link, 1.7 m (5 ft 7 in)',19,1,BLUE,'end')+p.t(858,386,'Phase 2, two turnouts',17,0,INK,'end')+p.t(858,406,'being simulated',17,0,INK,'end')+p.lead(862,357,877,320,BLUE)
    g+=p.t(622,520,'Arrival link, 1.5 m (4 ft 11 in)',19,1,BLUE,'start')+p.t(622,541,'Phase 3, two turnouts, not decided',17,0,INK,'start')+p.lead(616,514,574,480,BLUE)
    g+=p.t(100,160,'Without them',19,1,INK,'start')+p.t(100,184,'only clockwise trains turn forward; the others|must back up, up to 7.6 m (25 ft) cars first',17,0,INK,'start',22)
    g+=p.t(100,250,'With them',19,1,INK,'start')+p.t(100,274,'every train turns forward, whichever way it runs',17,0,INK,'start')
    return page('Which two short tracks would let every train turn both ways?','One beside the wellness room and one in the arrival area. Neither is part of the plan yet.',g,
        ('With both links Phase 3 has 20 turnouts, not 16. Space for them has not been measured. In the decision list they are TB and TS.','The arrival link brings the beer no measurable gain. Prices and further use of the short link: see Layout Study.'))
def r4():
    return page('How do several trains share one section?','A train reserves its whole way before it enters, and beer goes first.',bul((('Whole way at once:','a train enters only if its way is free up to a place where it can stand.|No long train waits in the wellness room.'),('One polarity:','all trains at the ends of one section must need the same polarity.|Otherwise the later train waits.'),('Beer first:','the oldest order goes before all other trains.'),('Long trains:','reserve both sections together, always in the same order,|so that two trains cannot block each other.')),245,165),
        ('Tested in a simplified computer model only: Phase 3 with both short links, 16 mixes of directions, 192 h of model time.','Result: no two trains on one track and no permanent blockage.'))
def r5():
    rows=[('Places of the rail cuts','cutting laid track 2.3 m (7 ft 6 in) up is to be avoided','approval by both owners'),('The two short links','they need space, turnouts and budget','simulation, measurement, owners’ decision'),('Turning in Phase 1','a plain loop turns no train; the lounge triangle and|3.2 m (10 ft 6 in) of Phase 2 track would be needed','owners’ decision'),
          ('Speed of the exchange','it must be complete within 5 ms, before the|overcurrent protection of the next section trips','bench test'),('Switch-on current','the short peak when a locomotive is energized|could trigger an unwanted exchange','bench test; a gradual start is recommended'),
          ('Curves','a radius of 0.91 m (36 in) is advised for passenger|cars; some curves as drawn are tighter','trial with real cars'),('Signals and power check','rules at the junctions are not designed','design')]
    return page('What must be settled before trains can turn?','The places of the rail cuts come first: they are needed before any track is laid.',table([(8,'Point','start'),(225,'Reason','start'),(655,'What settles it','start')],rows,122,17.5,21,13.5),
        ('All lengths are subject to field verification.',))
def r6():
    rows=[('W-G1','lounge triangle, west curve','0.79 m (2 ft 7 in)','Nelson Line','1, bridged by a wire'),('W-G2','lounge triangle, east curve','0.79 m (2 ft 7 in)','Windermere Line','1, bridged by a wire'),('W-G3','south of the wellness room, to the lounge','0.97 m (3 ft 2 in)','Windermere Line','1, bridged by a wire'),('W-G4','south of the wellness room, to the kitchen','0.97 m (3 ft 2 in)','Nelson Line','2'),
          ('P-G1','Fort Langley wye, straight track','1.11 m (3 ft 8 in)','main track','3'),('P-G2','Fort Langley wye, curved track','1.11 m (3 ft 8 in)','wye track','3'),('P-G3','arrival, curve from the kitchen','0.83 m (2 ft 9 in)','main track','3'),('P-G4','arrival link, only if it is constructed','0.75 m (2 ft 6 in)','wye track','3')]
    return page('For installation: where are both rails cut?','At four places around the wellness section (W) and three or four around the office section (P).',table([(8,'Tag','start'),(100,'Place','start'),(490,'Distance from the|turnout','start'),(660,'Polarity to match','start'),(830,'Cut in Phase','start')],rows,118,18,22,13.5),
        ('Each cut goes through both rails, opposite each other, approximately 1 mm (0.04 in) wide and filled.','Distance: along the track, from the single-track end of the turnout. P-G3 moves to 0.60 m (2 ft) if the arrival link is constructed.','Distances are from the plan. Mark them on the real shelf after measuring. Nothing may be fed across a cut.'))
# ---- 15-overview
def o1():
    M='<defs><marker id="pa" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="14" markerHeight="14" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="%s"/></marker></defs>'%INK
    def box(x,y,w,hh,t,l,c=INK): return f'<rect x="{x}" y="{y}" width="{w}" height="{hh}" rx="6" fill="#fff" stroke="{c}" stroke-width="2"/>'+T(x+w/2,y+36,t,22,1,c,'middle')+ML(x+w/2,y+66,l,18,0,INK,'middle',23)
    ar=lambda d:f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="2.2" marker-end="url(#pa)"/>'
    o=M+box(330,112,340,84,'1. Order','card reader or screen')+box(330,250,340,108,'2. Main computer','plans every movement|and gives the commands',BLUE)
    for x,t,l in ((2,'3. Trains and track','carry the beer; power and|commands run through the rails'),(345,'4. Turnouts','set the way of the train and|report where the trains are'),(688,'5. Fridge and lifts','load the can at the fridge|and lower it to the recipient')): o+=box(x,440,310,112,t,l)
    o+=ar('M500 197V247')+ar('M500 359V437')+ar('M420 359V400H155V437')+ar('M580 359V400H845V437')
    return page('What are the main parts?','Five: an order starts the main computer, which directs the trains, the turnouts and the lifts.',o,
        ('Turnout: a track switch. Turnouts and lifts report back; the next step starts only after the report.','Main computer: part of R.O.N.A.L.D., the central control system. Emergency stops are planned with their own wiring, independent of it.'))
def o2():
    C=[('Exists',INK,('Test table with track|and 4 turnouts','Order station, works|on the bench','Operator screen (KITT|LINK), incomplete','Loading lift at A,|without a brake','Status board for the|test table')),
       ('Purchased or ordered',INK,('4 locomotives, cars and|track for Phase 1','2 command stations|with 2 track supplies','4 of 16 train detectors,|15 of 16 tag readers','Motors and switches|for 8 turnouts','Lift controller boards,|fridge parts')),
       ('Designed on paper only',BLUE,('Turnout controllers|and signals','Unloader and wall lift|at B, fridge','2 wall hatches','All emergency stops','Network link from the|turnouts to the computer')),
       ('Not selected or designed',RED,('24 V supplies for lifts|and hatches','Cable link from the|computer to the lifts','Order by phone,|a future option'))]
    o=''
    for i,(t,c,L) in enumerate(C):
        x=i*254; o+=f'<path d="M{x} 146H{x+232}" stroke="{c}" stroke-width="3"/>'+T(x,134,t,20,1,c); y=182
        for l in L: o+=dot(x+5,y-6,c)+ML(x+19,y,l,18,lh=23); y+=23*l.count('|')+23+21
    y=560; o+=f'<rect x="0" y="{y-32}" width="1000" height="82" rx="6" fill="#f7f7fa"/>'+T(18,y,'Main computer',20,1)+ML(190,y,'The first one was destroyed in December 2026, together with the first command station.|The replacement is approved; no order is on record.',18,lh=25)
    return page('What exists today?','A small test table and many Phase 1 parts. The full-size layout is a preliminary design.',o,
        ('Command station: supplies the track and sends the train commands. Lift boards: reported ordered, not tested.','All equipment stays without power until the conditions in Re-Energizing the Test Track are met.'))
CH={'20-layout':[l1,l2,l3,l4,l5,l6],'21-test-table':[b1,b2,b3,b4,b5,b6],'67-wye':[w1,w2],'68-turning':[r1,r2,r3,r4,r5,r6],'15-overview':[o1,o2]}
if __name__=='__main__':
    os.makedirs(D+'/out',exist_ok=True); BUILT={}
    for f,L in CH.items():
        s=''
        for i,fn in enumerate(L):
            q,o=fn(); sm=[z for z in re.findall(r'font-size="([\d.]+)"',o) if float(z)<15.5]; assert not sm,(f,i,sm); s+=sec(q,o); print(f,i+1,len(re.sub('<[^>]+>',' ',o).split()),'words',q)
        assert '—' not in s and '!' not in re.sub('<[^>]+>','',s); BUILT[f]=s; io.open(f'{D}/out/{f}.html','w',encoding='utf-8',newline='\n').write(s)
    if 'take' in sys.argv:
        for f in sys.argv[sys.argv.index('take')+1:] or CH:
            c=f'{R}/chapters/{f}.html'; S=re.findall(r'<section.*?</section>\s*',rd(c),re.S); mark='<!-- plan_pages -->\n'; new=mark+BUILT[f]+mark
            t=rd(c)
            if mark in t: t=re.sub(re.escape(mark)+'.*'+re.escape(mark),lambda m:new,t,flags=re.S)
            elif f=='20-layout': i=t.index('<section class="wide"'); t=t[:i]+new
            elif f=='15-overview': i=t.index('<section class="page'); t=new+t[i:]
            else: t=new
            io.open(c,'w',encoding='utf-8',newline='\n').write(t)
            twin={'21-test-table':'21-test-table.html','68-turning':'46b-turning.html'}.get(f)
            if twin: io.open(f'{R}/new-pages/{twin}','w',encoding='utf-8',newline='\n').write(t)
            print('taken',f)
