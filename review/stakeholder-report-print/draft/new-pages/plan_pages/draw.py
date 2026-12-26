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
        ('All three phases as drawn (map version 42); no layout is chosen yet. Not constructed. Trains run both ways round.','Lengths are scaled from the drawing, estimated tolerance ±15 %, subject to field verification.'))
def phase(q,ans,new,old,later,lab,F,foot,k=.8):
    p=Plan(2,128,k); g=p.draw(track(later,'#e3e4e7',4)+track(old,DARK,4.5)+track(new,GREEN,8)+(hatch(p) if 'WW' in new else ''))+lab(p)
    x=700
    for i,(n,a,b) in enumerate(F): y=165+i*122; g+=T(x,y,n,32,1,GREEN if i<2 else INK)+T(x,y+28,a,18)+ML(x,y+51,b,17,0,GR)
    return page(q,ans,g,foot)
def l2():
    lab=lambda p:p.t(847,247,'Wellness|room')+p.t(720,410,'Kitchen')+p.t(276,490,'Offices')+p.tag(836,130,'A')+p.tag(866,205,'B',r=12)+p.t(735,150,'Loading at A',18,1,INK,'end')+p.t(735,215,'Unloading at B',18,1,INK,'end')+p.lead(740,143,816,133)+p.lead(740,208,850,205)+p.t(770,345,'4 prepared turnouts',17,0,GR)+p.lead(760,327,760,302,GR)+p.lead(862,336,885,292,GR)
    return phase('What does Phase 1 add?','One loop through the wellness room, and already a complete beer delivery.',PH1,[],PH2+PH3,lab,
        (('16 m','of track (52 ft)','Windermere Line'),('6 turnouts','track switches','2 in use, 4 prepared for Phase 2'),('2 wall openings','with hatches, in the wellness room','approval outstanding')),
        ('As drawn; no layout is chosen yet. Green: new in this phase. Pale grey: later phases. White boxes: wall hatches.','Prepared turnout: laid now, so that finished track is not reopened. Its signal toward missing track stays red.'))
def l3():
    lab=lambda p:p.t(847,247,'Wellness|room')+p.t(800,400,'Kitchen')+p.t(276,490,'Offices')+p.tag(836,130,'A')+p.tag(866,205,'B',r=12)+f'<g transform="translate({p.ox-74*p.k:.1f} {p.oy-120*p.k:.1f}) scale({p.k})">'+track(['WB'],GREEN,4,'stroke-dasharray="7 7"')+'</g>'+p.t(616,385,'Siding at C,|proposed to|be left out',17,0,INK,'start',21)+p.lead(612,392,553,400)
    return phase('What does Phase 2 add?','A second loop, around the kitchen, that connects to the first one.',PH2,PH1,PH3,lab,
        (('28 m','of new track (92 ft)','Nelson Line; 44 m (144 ft) in total'),('6 turnouts','more, 12 in total *','8 in use, 4 prepared for Phase 3'),('Longer trains','20 box cars in place of 6','and the way to the offices is prepared')),
        ('As drawn; no layout is chosen yet. Green: new in this phase. Dark grey: Phase 1. Pale grey: Phase 3.','* With the siding at C. Without it, as the Layout Study recommends, 2 turnouts fewer.','Two more beer stops in the kitchen are possible, but not planned: see Decisions Required.'))
def l4():
    lab=lambda p:p.t(847,247,'Wellness|room')+p.t(720,390,'Kitchen')+p.t(276,490,'Offices')+p.tag(836,130,'A')+p.tag(866,205,'B',r=12)+p.tag(302,404,'D',r=12)+p.t(322,428,'Unloading at D',18,1,INK,'start')+p.t(325,347,'two passing sidings',17,0,GR)+p.t(540,285,'Fort Langley wye',17,0,GR)
    return phase('What does Phase 3 add?','A long line past the offices, with a second place where beer is unloaded.',PH3,PH1+PH2,[],lab,
        (('50 m','of new track (164 ft)','BC Rail Port Line; 94 m (308 ft) in total'),('4 turnouts','more, 16 in total *','all in use'),('1 more beer stop','D, at the offices','for 2 beer trains and 2 long trains')),
        ('As drawn; no layout is chosen yet. Green: new in this phase. Dark grey: Phases 1 and 2. Wye: a junction to turn trains.','* With the siding at C. Without it, as the Layout Study recommends, 2 turnouts fewer.'))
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
    rows=[('Phase 1','*Windermere Line|233 km (145 mi)','From Golden along the Columbia River, past|Radium Hot Springs and Canal Flats, to Fort Steele','Mainly coal to the coast,|some mixed freight (CPKC)'),
          ('Phase 2','*Nelson Line|222 km (138 mi)','From Cranbrook past Creston, then along|Kootenay Lake to Nelson','Freight only, as the Kootenay Valley|Railway of CPKC (to be confirmed)'),
          ('Phase 3','*BC Rail Port Line|approx. 40 km (25 mi)','From Langley through Surrey and Delta|to the port at Roberts Bank','Coal and container trains;|owned by the province')]
    return page('Which real railways are the lines named after?','Three lines in British Columbia, one for each phase.',table([(0,'','start'),(110,'Line and actual length','start'),(330,'Route','start'),(720,'Today','start')],rows,140,18,24,24),
        ('Other names on the layout come from the same lines: Creston and Nelson, and Fort Langley.','CPKC: Canadian Pacific Kansas City, the successor of Canadian Pacific.'))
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
    rows=[('Turn a train round','no','yes, up to 1.2 m (3 ft 11 in) long'),('Two trains pass each other','no, its sidings are only|275 mm (11 in) long','yes, trains up to 475 mm (19 in)'),
          ('Load and unload a can','no','yes, at table height, with a|stand-in for the unloader'),('Pass a wall hatch','no','yes, with a mock-up')]
    return page('What can the larger table prove?','It can try turning, passing and beer handling before anything is mounted overhead.',table([(8,'Test','start'),(330,'Today’s table','start'),(640,'With the second table','start')],rows,135,20,25,20),
        ('Turning also proves the exchange of the rail polarity: see Reversing Sections. Clockwise trains turn forward, the others back up once.','Calculated from the plan. The beer train is assumed to be 450 mm (18 in) long, not measured.'))
def b3():
    rows=[('8','Turnouts','track switches; 4 right-hand, 4 left-hand'),('7','Turnout controllers','one per turnout; the eighth turnout stays locked for later use'),('11','Occupancy detectors','sense a train by the current it draws'),('12 lengths','Flexible track, 900 mm (36 in) each','for approximately 10 m (33 ft), with a little spare'),('1','Plywood sheet with legs','1.22 x 2.44 m (4 x 8 ft), with a clear edge strip against falling cars')]
    rows=[(a,'*'+b,c) for a,b,c in rows]
    return page('What must be purchased for the second table?','Mainly eight turnouts and seven controllers. Nothing has been ordered.',table([(8,'Quantity','start'),(130,'Item','start'),(480,'Remark','start')],rows,145,19,23,18),
        ('Quantities are estimates; prices are not shown here. Not yet counted: signals, barrier arms, controllers of the loading and','unloading places, supply for the turning section.'))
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
    rows=[('Unloader too large','as drawn, it does not fit on the table','test with a stand-in'),('Unloading place too short','by 17 mm (0.7 in) for the beer train','measure the train'),
          ('Turning track','the polarity of its rails must change before the overcurrent|protection switches the track off','bench test; if needed, a longer|section of 3.8 m (12 ft 6 in)'),('Not designed yet','signals, train rules and power of the turning track','design before purchase'),('Space in the room','access is needed along both long sides','choose the place')]
    return page('What else is unsolved on the larger test table?','Five points, all to be settled before anything is purchased.',table([(8,'Point','start'),(235,'Finding','start'),(720,'Next step','start')],rows,130,18,23,18),
        ('Findings are calculated from the plan. The table and the trains have not been measured.',))
# ---- 67-wye
WY=rd(R+'/flat/wye.html'); SV={i:re.search(r'<svg class="o" id="%s".*?</svg>'%i,WY,re.S)[0] for i in ('oa','ob')}
def rails(i): return ''.join(m for m in re.findall(r'<path[^>]*?/?>(?:</path>)?',SV[i]) if len(m)>400)
def w1():
    g=13; o=''; 
    def arc(cx,cy,r,a0,a1,c,w=5,x=''):
        p=lambda a:(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a))); (x0,y0),(x1,y1)=p(a0),p(a1); return f'<path d="M{x0:.1f} {y0:.1f}A{r} {r} 0 {1 if abs(a1-a0)>180 else 0} {1 if a1>a0 else 0} {x1:.1f} {y1:.1f}" fill="none" stroke="{c}" stroke-width="{w}" {x}/>'
    for i in (0,1):
        x0=i*530; cx=x0+305; cy=305; R0=118; sx=x0+12; o+=T(x0,122,('Without a reversing section','With a reversing section')[i],21,1)
        jx=cx-R0-46; a=138; out,inn=(RED,INK) if i==0 else (BLUE,BLUE); d='' if i==0 else 'stroke-dasharray="13 7"'
        # stem
        o+=f'<path d="M{sx} {cy-g}H{jx}" stroke="{RED}" stroke-width="5"/><path d="M{sx} {cy+g}H{jx}" stroke="{INK}" stroke-width="5"/>'
        px,py=cx+(R0+g)*math.cos(math.radians(a)),(R0+g)*math.sin(math.radians(a)); qx,qy=cx+(R0-g)*math.cos(math.radians(a)),(R0-g)*math.sin(math.radians(a))
        o+=f'<path d="M{jx} {cy-g}C{jx+30} {cy-g} {px-22:.1f} {cy-py+20:.1f} {px:.1f} {cy-py:.1f}" fill="none" stroke="{RED}" stroke-width="5"/>'
        o+=f'<path d="M{jx} {cy+g}C{jx+30} {cy+g} {px-22:.1f} {cy+py-20:.1f} {px:.1f} {cy+py:.1f}" fill="none" stroke="{INK}" stroke-width="5"/>'
        o+=f'<path d="M{qx:.1f} {cy-qy:.1f}C{qx-14:.1f} {cy-qy+14:.1f} {jx+58:.1f} {cy-6} {jx+48:.1f} {cy}" fill="none" stroke="{INK}" stroke-width="5"/>'
        o+=f'<path d="M{qx:.1f} {cy+qy:.1f}C{qx-14:.1f} {cy+qy-14:.1f} {jx+58:.1f} {cy+6} {jx+48:.1f} {cy}" fill="none" stroke="{RED}" stroke-width="5"/>'
        b=a-(0 if i==0 else 8)
        o+=arc(cx,cy,R0+g,-b,b,out,5,d)+arc(cx,cy,R0-g,-b,b,inn,5,d)
        if i==0:
            o+=f'<circle cx="{px-1:.0f}" cy="{cy+py:.0f}" r="20" fill="none" stroke="{RED}" stroke-width="3"/>'+lead(px-14,cy+py+16,px-40,cy+py+52,RED)+ML(x0,cy+py+74,'Short circuit: the red rail|meets the black rail',19,1,RED,lh=24)
            o+=T(cx,cy+6,'loop',18,0,GR,'middle')+ML(sx,cy-42,'track',18,0,GR)
        else:
            for s in (-1,1):
                ang=math.radians(a-4); mx,my=cx+R0*math.cos(ang),cy+s*R0*math.sin(ang); o+=lead(mx-22,my,mx-62,my+s*30,INK)
            o+=T(x0+30,cy-R0-4,'both rails cut',18,1)+T(x0+30,cy+R0+24,'both rails cut',18,1)+ML(cx,cy-18,'own supply,|which can change|its polarity',18,1,BLUE,'middle')
    o+=ML(0,540,'A train that goes round the loop|comes back facing the other way.',19,lh=26)+ML(530,540,'The loop first matches the rails where the train|enters, then those where it leaves.',19,lh=26)
    return page('Why does a turning track cause a short circuit?','Where the track turns back on itself, the left rail meets the right rail.',o,
        ('The two rails carry the train power, like the two poles of a battery. Polarity: which rail is connected to which pole.','Principle. The same happens at the two places where trains turn. Proposed, not constructed or tested.'))
def w2():
    B=T(0,122,'To prevent the short circuit',18,1,BLUE)
    r1=[('Both rails cut at each end|of the section','Without the cuts, the two rails are joined at all times.'),('Section longer than any train','A train across two cuts at once would need two polarities. The section|is 11.4 m (37 ft) or more, the longest train 5.1 m (17 ft).'),
        ('Automatic change of polarity','It reacts to the first wheel on a cut, within 5 ms. Otherwise the|protection of the next section switches off all trains there.'),('Whole way reserved for one train','Two trains at the two ends could need opposite polarity.')]
    r2=[('Power check before the|signal clears','A train would stall on a section without power.'),('Own train detector','A second train could enter while the first is inside.')]
    o=B+table([(8,'','start'),(330,'','start')],r1,134,18,22,12,hd=0)
    n=134+sum((max(a.count('|'),b.count('|'))+1)*22+18 for a,b in r1)+34
    o+=T(0,n,'To keep the trains moving and apart',18,1,BLUE)+table([(8,'','start'),(330,'','start')],r2,n+12,18,22,12,hd=0)
    return page('What prevents a short circuit while a train turns?','Four provisions prevent it. Two more keep the trains moving and apart.',o,
        ('Software cannot replace the cuts: they must be made when the track is laid. The reservation is made by software only.','5 ms: from the program of the command station, to be proven by a bench test. Lengths are scaled from the plan.','Designed on paper, none is installed.'))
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
    g+=p.t(760,350,'Lounge triangle',19,1,INK,'middle',22)+p.t(560,254,'Fort Langley wye',19,1,INK,'middle',22)
    g+=p.t(872,376,'other end',17,0,GR,'end')+p.lead(868,360,884,305,GR)+p.t(622,520,'other end',17,0,GR,'start')+p.lead(618,514,568,478,GR)
    x=p.X(100); y=p.Y(170); g+=f'<rect x="{x:.0f}" y="{y:.0f}" width="{5.1*36.1*1.05:.0f}" height="11" rx="3" fill="{INK}"/>'+T(x,y-10,'Longest train, 5.1 m (17 ft), same scale',17)
    return page('Where can a train turn round?','At two junctions, because the track beyond each one is longer than any train.',g,
        ('Coloured: reversing sections, whose polarity can be changed. Double bars: both rails cut. A train goes through and comes back the other way.','The wellness section can be used from Phase 2, in Phase 1 only with some track of Phase 2; the office section from Phase 3.','Triangle and wye: three joined turnouts. Proposed, not constructed or tested; lengths are scaled from the plan.'))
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
    pos=[g1-42,g3-52,end+62]; S=[('1','Enter','The section (blue) matches|the track before it.'),('2','Change','The whole train is inside. At the|cut ahead, the polarity changes.'),('3','Leave','The train heads back the way it|came, locomotive still in front.')]
    o=''; k=.98; bx=(612,125,310,205)
    for i,(num,a,b) in enumerate(S):
        x=i*344
        s=f'<svg x="{x}" y="185" width="{bx[2]*k:.0f}" height="{bx[3]*k:.0f}" viewBox="{bx[0]} {bx[1]} {bx[2]} {bx[3]}"><path d="{WP}" fill="none" stroke="{WALL}" stroke-width="2.5"/>'
        s+=''.join(pl(p,LINE,4) for z in q for t,p in q[z] if t!='W' and z not in('TB','TS'))+''.join(pl(p,BLUE,7) for z in q for t,p in q[z] if t=='W')+tick(n,tr,'W-G1',1.1)+tick(n,tr,'W-G2',1.1)+tick(n,tr,'W-G3',1.1)+tick(n,tr,'W-G4',1.1)
        t=along(max(0,pos[i]-L),pos[i]); s+=('' if i==2 else pl(t,'#fff',15))+pl(t,INK,11)
        b2=t[-1]; a2=next(z for z in reversed(t) if math.dist(z,b2)>5); an=math.degrees(math.atan2(b2[1]-a2[1],b2[0]-a2[0])); s+=f'<path transform="translate({b2[0]:.1f} {b2[1]:.1f}) rotate({an:.0f})" d="M0 -10L16 0L0 10z" fill="{INK}"/>'
        if i==0: s+='<path d="M784 262V206Q784 188 802 188H836Q852 188 852 204V252" fill="none" stroke="#2f3034" stroke-width="3" stroke-dasharray="6 5"/><path d="M845 248h14l-7 13z" fill="#2f3034"/>'
        o+=s+'</svg>'+f'<circle cx="{x+17}" cy="138" r="17" fill="{INK}"/>'+T(x+17,145,num,20,1,'#fff','middle')+T(x+44,146,a,22,1)+ML(x,428,b,19,lh=26)
    o+=f'<path d="M0 514h34" stroke="{BLUE}" stroke-width="7"/>'+T(44,520,'reversing section',18)+f'<rect x="344" y="508" width="34" height="11" rx="2" fill="{INK}"/>'+T(388,520,'longest train, to scale',18)
    return page('How does a train turn?','It goes once round the loop beyond the junction and comes back the way it came.',o,
        ('Example: the wellness section, which starts at the lounge triangle. The office section works in the same way.','The change is automatic. It happens when the first wheel reaches the cut at the exit. Not constructed or tested.'))
def r3():
    p=Plan(62,120,1.05); m,tr,n=secmap(True,{'W':LINE,'P':LINE,'O':LINE},{'W':4,'P':4,'O':4},False)
    g=p.draw(m+pl(tr['TB'],'#fff',13)+pl(tr['TB'],BLUE,9)+pl(tr['TS'],'#fff',13)+pl(tr['TS'],BLUE,9))+p.t(842,215,'Wellness|room')+p.t(276,515,'Offices and boardroom')+p.t(690,180,'Lounge')+p.t(720,440,'Kitchen')
    g+=p.t(858,365,'Short link, 1.7 m (5 ft 7 in)',19,1,BLUE,'end')+p.t(858,386,'Phase 2, two turnouts',17,0,INK,'end')+p.t(858,406,'being simulated',17,0,INK,'end')+p.lead(862,357,877,320,BLUE)
    g+=p.t(622,520,'Arrival link, 1.5 m (4 ft 11 in)',19,1,BLUE,'start')+p.t(622,541,'Phase 3, two turnouts, not decided',17,0,INK,'start')+p.lead(616,514,574,480,BLUE)
    g+=p.t(100,160,'Without the links',19,1,INK,'start')+p.t(100,184,'Only trains that run clockwise turn forward.|The others must back up for up to 7.6 m (25 ft).',17,0,INK,'start',22)
    g+=p.t(100,250,'With both links',19,1,INK,'start')+p.t(100,274,'Every train turns forward, whichever way it runs.',17,0,INK,'start')
    return page('What would let every train turn without backing up?','Two short added tracks (blue). Neither is part of the plan yet.',g,
        ('With both links Phase 3 has 20 turnouts, not 16. The space for them has not been measured.','The arrival link brings the beer no measurable gain. A second use of the short link: see Layout Study.'))
def r4():
    return page('How do several trains share one section?','A train reserves its whole way before it enters, and beer goes first.',bul((('Whole way at once:','a train enters only if its way is clear up to a place where it can stand.|No long train waits in the wellness room.'),('Beer first:','the train with the oldest beer order goes before all others.'),('Same polarity:','two trains use the two ends of a section together only if both|need the same polarity. Otherwise the later one waits.'),('No blockage:','a long train that needs both sections reserves them together, always|in the same order. So two trains never wait for each other.')),215,165),
        ('Tested only in a simplified computer model of Phase 3, with both added links and trains in every mix of directions:','no two trains on one track, and no permanent blockage.'))
def r5():
    rows=[('How fast the polarity changes','within 5 ms, before the overcurrent protection|of the next section switches off','bench test'),('Current when a train is switched on','a short peak could trigger a change by mistake','bench test; a gradual start|is recommended'),
          ('Long passenger cars in the curves','a radius of 0.91 m (36 in) is advised;|some curves as drawn are tighter','trial with real cars'),('Signals and power check','the rules at the two junctions do not exist yet','design')]
    return page('What must be tested before trains can turn?','Three things, and one more must be designed.',table([(8,'Subject','start'),(350,'Why it matters','start'),(760,'What settles it','start')],rows,130,19,24,20),
        ('For the owners: where the rails are cut (before any track is laid), the two added links, and turning in Phase 1. See Decisions Required.','All lengths are subject to field verification.'))
def r6():
    rows=[('W1','lounge triangle, west curve','0.79 m (2 ft 7 in)','Nelson Line','1 *'),('W2','lounge triangle, east curve','0.79 m (2 ft 7 in)','Windermere Line','1 *'),('W3','south of the wellness room, to the lounge','0.97 m (3 ft 2 in)','Windermere Line','1 *'),('W4','south of the wellness room, to the kitchen','0.97 m (3 ft 2 in)','Nelson Line','2'),
          ('P1','Fort Langley wye, straight track','1.11 m (3 ft 8 in)','main track','3'),('P2','Fort Langley wye, curved track','1.11 m (3 ft 8 in)','track of the wye','3'),('P3','arrival, curve from the kitchen','0.83 m (2 ft 9 in) **','main track','3'),('P4','arrival link, only if constructed','0.75 m (2 ft 6 in)','track of the wye','3')]
    return page('How far from the turnout is each cut?','Between 0.75 m and 1.11 m (2 ft 6 in and 3 ft 8 in), measured along the track.',table([(8,'Cut','start'),(80,'Place','start'),(470,'From the turnout','start'),(680,'Rails match those of','start'),(890,'Cut in Phase','start')],rows,118,18,22,13.5),
        ('* Cut in Phase 1 and joined by a wire until Phase 2. After that, nothing may be connected across a cut. ** 0.60 m (2 ft) with the arrival link.','Each cut goes through both rails, opposite each other, approx. 1 mm (0.04 in) wide and filled so that it cannot close.','Measured from the end of the turnout where the two tracks are one. From the plan: mark them on the real shelf after measuring.'))
# ---- 15-overview
def o1():
    M='<defs><marker id="pa" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="14" markerHeight="14" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="%s"/></marker></defs>'%INK
    def box(x,y,w,hh,t,l,c=INK): return f'<rect x="{x}" y="{y}" width="{w}" height="{hh}" rx="6" fill="#fff" stroke="{c}" stroke-width="2"/>'+T(x+w/2,y+36,t,22,1,c,'middle')+ML(x+w/2,y+66,l,18,0,INK,'middle',23)
    ar=lambda d:f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="2.2" marker-end="url(#pa)"/>'
    o=M+box(330,112,340,84,'1. Order','card reader or screen')+box(330,250,340,108,'2. Main computer','plans every movement|and gives the commands',BLUE)
    for x,t,l in ((2,'3. Trains and track','carry the beer; power and|commands run through the rails'),(345,'4. Turnouts','set the way of the train and|report where the trains are'),(688,'5. Fridge and lifts','load the can at the fridge|and lower it to the recipient')): o+=box(x,440,310,112,t,l)
    o+=ar('M500 197V247')+ar('M500 359V437')+ar('M420 359V400H155V437')+ar('M580 359V400H845V437')
    return page('What are the main parts?','Five: an order goes to the main computer, which directs the trains, the turnouts and the lifts.',o,
        ('Turnout: a track switch. Turnouts and lifts report back; the next step starts only after the report.','Main computer: part of R.O.N.A.L.D., the central control system. Emergency stops are planned with their own wiring, independent of it.'))
def o2():
    C=[('Exists',INK,('Test table with track|and 4 turnouts','Order station: reader and|lights work on the bench','Operator screen (KITT|LINK), incomplete','Loading lift at A,|without a brake','Status board for the|test table')),
       ('Purchased or ordered',INK,('4 locomotives, cars and|track for Phase 1','2 command stations|with 2 track supplies','Train detectors (4 of 19),|tag readers (15 of 17)','Motors and switches|for 8 turnouts','Lift controller boards;|motor and small parts|for the fridge')),
       ('Designed on paper only',BLUE,('Turnout huts (controllers)|and signals','Unloader and wall lift|at B, body of the fridge','2 wall hatches','All emergency stops','Network link from the|turnouts to the computer')),
       ('Not selected or designed',RED,('24 V supplies for the|machines, brakes','Cable link from the|computer to the lifts','Order by phone,|a future option'))]
    o=''
    for i,(t,c,L) in enumerate(C):
        x=i*254; o+=f'<path d="M{x} 146H{x+232}" stroke="{c}" stroke-width="3"/>'+T(x,134,t,20,1,c); y=182
        for l in L: o+=dot(x+5,y-6,c)+ML(x+19,y,l,18,lh=23); y+=23*l.count('|')+23+21
    y=560; o+=f'<rect x="0" y="{y-32}" width="1000" height="82" rx="6" fill="#f7f7fa"/>'+T(18,y,'Main computer',20,1)+ML(190,y,'A fault (120 V on the test track) destroyed it and the command station in December 2026.|The replacement is approved; no order is on record.',18,lh=25)
    return page('What exists today?','A small test table and many Phase 1 parts. The full-size layout is a preliminary design.',o,
        ('Command station: supplies the track and sends the train commands. Tag reader: identifies a passing train. Lift boards: not tested.','All equipment stays without power until the conditions in Re-Energizing the Test Track are met.'))
def b6a():
    k=3.4; y=430; o=''; X=250; d=61*k; r=33*k
    for i in (0,1):
        cx=X+i*d; o+=f'<path d="M{cx-34} {y+4}h68" stroke="{GR}" stroke-width="7"/>'+''.join(f'<rect x="{cx+s*8.3*k-4:.0f}" y="{y-6}" width="8" height="8" fill="{INK}"/><circle cx="{cx+s*8.3*k:.0f}" cy="{y-22}" r="15" fill="{GR}"/>' for s in (-1,1))+f'<rect x="{cx-62}" y="{y-56}" width="124" height="20" fill="{GR}"/>'
        o+=f'<circle cx="{cx:.1f}" cy="{y-56-r:.1f}" r="{r:.1f}" fill="#f6b73c" fill-opacity=".85" stroke="#9a6206" stroke-width="2"/>'+T(cx+(-14 if i==0 else 14),y-50-r,'can',22,1,INK,'middle')
    m=X+d/2; o+=f'<path d="M{m-8.5:.1f} {y-56-r-46:.0f}V{y-56-r+46:.0f}M{m+8.5:.1f} {y-56-r-46:.0f}V{y-56-r+46:.0f}" stroke="{RED}" stroke-width="2.5" stroke-dasharray="6 4"/>'+lead(m,y-56-r-50,m,140,RED)+T(m,130,'overlap 5 mm (0.2 in)',20,1,RED,'middle')
    yy=y+50; o+=f'<path d="M{X} {y+14}V{yy+8}M{X+d} {y+14}V{yy+8}M{X} {yy}H{X+d}" stroke="{INK}" stroke-width="1.6" fill="none"/>'+T(m,yy+30,'track spacing as drawn, 61 mm (2.4 in)',18,0,INK,'middle')
    for i,(a,b) in enumerate((('Can on the car','66 mm (2.6 in) wide. Assumed,|not measured.'),('Today’s table, 51 mm (2 in)','A car with a can would even touch|a locomotive on the next track.'),('The full-size layout','is drawn with the same 61 mm,|so the same check applies there.'))):
        z=190+i*112; o+=dot(600,z-7,BLUE)+T(618,z,a,20,1)+ML(618,z+27,b,19,lh=25)
    return page('Can two loaded beer cars pass each other?','Not as drawn: the two cans would collide.',o,
        ('Two beer cars side by side, seen along the track. Solved by a measured car and can, and then a wider track spacing.','Calculated from the plan. Nothing has been measured.'))
def r7():
    o=''; k=.355
    S=[(PH1,PH1,'Phase 1','6 box cars',[(760.5,287,34)],'At the lounge triangle',BLUE,'Backs up 4.0 to 4.4 m|(13 to 14 ft), away from|both lifts. Needs 3.2 m|(10 ft 6 in) of Phase 2 track.','1.5 to 2.5 min'),
       (PH2,PH1+PH2,'Phase 2','20 box cars',[(872,312,30)],'Over the short link',BLUE,'Forward only. Without the|link, one of the two directions|backs up 7.6 m (25 ft).|The link is being simulated.','1.5 to 2 min'),
       (PH3,PH1+PH2+PH3,'Phase 3','20 box cars',[(872,312,30),(556,312,34)],'Also at the Fort Langley wye',BLUE,'There only clockwise trains|turn forward, the others with|the arrival link.','as in Phase 2')]
    for i,(new,tr,h,sub,C,a,c,b,t) in enumerate(S):
        x=i*345; p=Plan(x+2,130,k); g=track(tr,DARK,8)+''.join(f'<circle cx="{u}" cy="{v}" r="{r}" fill="none" stroke="{BLUE}" stroke-width="9"/>' for u,v,r in C)
        o+=T(x,112,h,21,1)+T(x+84,112,sub,18,0,GR)+p.draw(g,5)+T(x,338,a,20,1,BLUE)+ML(x,366,b,18,lh=24)+T(x,490,t,24,1)+T(x,514,'for one turn, estimated',17,0,GR)
    return page('Where does the freight train turn in each phase?','On a junction near the wellness room, later also near the offices.',o,
        ('It must turn round to run the other way, because its locomotives stay in front. It turns only when no beer has to wait for it.','A beer train need not turn: both lifts accept it from either side. Not decided; see Decisions Required.','Proposed design, not constructed or tested.'))
def r6a():
    p=Plan(62,120,1.05); m,tr,n=secmap(True,{'W':GREEN,'P':BLUE,'O':LINE},{'W':7,'P':7,'O':4})
    g=p.draw(m)+p.t(842,215,'Wellness|room')+p.t(720,420,'Kitchen')+p.t(276,515,'Offices and boardroom')
    L={'W-G1':(716,250),'W-G2':(806,250),'W-G3':(838,332),'W-G4':(930,322),'P-G1':(560,250),'P-G2':(528,336),'P-G3':(640,520),'P-G4':(520,500)}
    for g_,(x,y) in L.items():
        a,d,_=n.g[g_]; b=F.cut(tr[a],d)[1][0]; c=GREEN if g_[0]=='W' else BLUE; g+=p.lead(x,y,b[0],b[1],c)+f'<rect x="{p.X(x)-19:.1f}" y="{p.Y(y)-13:.1f}" width="38" height="26" rx="4" fill="{c}"/>'+T(p.X(x),p.Y(y)+6.5,g_[0]+g_[-1],18,1,'#fff','middle')
    g+=p.t(100,165,'W: ends of the wellness section',19,1,GREEN,'start')+p.t(100,195,'P: ends of the office section (Port Line)',19,1,BLUE,'start')+p.t(100,225,'P4 only if the arrival link is constructed',18,0,INK,'start')
    return page('Where are both rails cut?','At seven or eight places: every end of the two reversing sections.',g,
        ('For the installer. The next page gives the distance of each cut from its turnout.','Plan with both added links. Proposed; the places must be confirmed before Phase 1 track is laid.'))
CH={'20-layout':[l1,l2,l3,l4,l5,l6],'21-test-table':[b1,b2,b3,b4,b5,b6a,b6],'67-wye':[w1,w2],'68-turning':[r1,r2,r3,r7,r4,r5,r6a,r6],'15-overview':[o1,o2]}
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
