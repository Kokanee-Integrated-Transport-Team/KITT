"""Draws the turnout pages 3 onward (additions, hut, wiring, block lights), one question per page, and puts them into chapters/50-turnout.html.
Pictures: pics/ (made by render.py). Looks follow layout-study/pages/draw.py. python -I draw.py"""
import base64,io,json,os,re
D=os.path.dirname(os.path.abspath(__file__)); CH=os.path.join(D,'..','chapters','50-turnout.html')
J=json.load(open(D+'/pics/points.json')); BLUE,RED,INK,GR,LINE='#0000dd','#c8102e','#2f3034','#6c6d6f','#d4d5da'
FONT="D-DIN,Bahnschrift,'Segoe UI',sans-serif"
def T(x,y,s,fs=18,b=0,c=INK,a='start',x_=''): return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs}" font-weight="{600 if b else 400}" fill="{c}" text-anchor="{a}" {x_}>{s}</text>\n'
HALO='style="paint-order:stroke;stroke:#fff;stroke-width:5px;stroke-linejoin:round"'
def page(q,ans,body,foot=()): return T(0,26,q.upper(),26,0,GR)+T(0,62,ans,20,1)+body+''.join(T(0,704-23*(len(foot)-1-i),s,17,0,GR) for i,s in enumerate(foot))
def img(n,x,y,k=1):
    b=base64.b64encode(open(f'{D}/pics/{n}.jpg','rb').read()).decode(); j=J[n]
    return f'<image x="{x}" y="{y}" width="{j["w"]*k:.0f}" height="{j["h"]*k:.0f}" href="data:image/jpeg;base64,{b}"/>\n'+f'<rect x="{x-1}" y="{y+j["h"]*k-34:.0f}" width="{j["w"]*k+2:.0f}" height="36" fill="url(#fb)"/><rect x="{x+j["w"]*k-34:.0f}" y="{y-1}" width="36" height="{j["h"]*k+2:.0f}" fill="url(#fr)"/>\n'
def dot(q,e,c=BLUE): return line(f'M{q[0]:.1f} {q[1]:.1f}L{e[0]} {e[1]}','#fff',4.5)+line(f'M{q[0]:.1f} {q[1]:.1f}L{e[0]} {e[1]}',c,1.6)+f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="4" fill="{c}" stroke="#fff" stroke-width="1.6"/>'
def pt(n,k,x,y,s=1): p=J[n]['p'][k]; return x+p[0]*s,y+p[1]*s
def line(d,c=LINE,w=1.5,x=''): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" {x}/>\n'
def call(q,to,l,a='start',c=INK,ends=None):
    """leader from the part q to the label at to; first line bold"""
    e=ends or to; y0=to[1]
    return line(f'M{q[0]:.1f} {q[1]:.1f}L{e[0]:.1f} {e[1]:.1f}','#fff',4.5)+line(f'M{q[0]:.1f} {q[1]:.1f}L{e[0]:.1f} {e[1]:.1f}',c,1.6)+f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="4" fill="{c}" stroke="#fff" stroke-width="1.6"/>'+''.join(T(to[0]+(6 if a=='start' else -6 if a=='end' else 0),y0+(6 if a!='middle' else (-8-22*(len(l)-1) if e[1]>=y0 and q[1]>y0 else 20))+22*i,t,18 if i==0 else 17,i==0,c if i==0 else INK,a,HALO) for i,t in enumerate(l))
def table(cols,head,rows,y=132,fs=18,lh=23,pad=25,key=None):
    o=''.join(T(x,y,h,17,0,GR) for x,h in zip(cols,head)); y+=16
    for r in rows:
        c=[s.split('|') for s in r]; n=max(map(len,c)); o+=line(f'M0 {y}H1000')
        for j,(x,L) in enumerate(zip(cols,c)): o+=''.join(T(x,y+pad+lh*i,t,fs,j==0 or j==key) for i,t in enumerate(L))
        y+=lh*n+pad-3
    assert y<640,(head,y); return o
def rc(x,y,w,h,st=GR,f='#fff',sw=1.6): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{f}" stroke="{st}" stroke-width="{sw}"/>\n'
def box(x,y,w,h,l,st=GR,f='#fff',c=INK): n=len(l); return rc(x,y,w,h,st,f)+''.join(T(x+w/2,y+h/2+6-11*(n-1)+22*i,t,18 if i==0 else 17,i==0,c,'middle') for i,t in enumerate(l))
def arrow(d,c=GR,w=2): return line(d,c,w,'marker-end="url(#ah)"')
PG=[]
def add(f): PG.append(f); return f

@add
def added():
    a,b=(-14,205),(360,150); q=lambda k:pt('new',k,*b); o=img('now',*a,.85)+img('new',*b)
    o+=T(0,122,'Today',20,1)+T(350,122,'Proposed',20,1)+T(446,122,'blue: added',18,0,BLUE)
    p=lambda k:pt('now',k,*a,.85)
    o+=call(p('servo'),(140,215),['servo (motor)'],'middle')+call(p('wire'),(215,300),['steel wire'])
    o+=call(q('sw1'),(560,484),['2 position switches'],'middle',BLUE)+dot(q('sw2'),(560,468))
    o+=call(q('b1'),(405,420),['light beam'],'middle',BLUE)+call(q('b3'),(880,322),['2 light beams'],'middle',BLUE)+dot(q('b2'),(880,328))
    o+=call(q('frog'),(780,552),['frog with its own feed'],'middle',BLUE)+call(q('slot'),(770,240),['cable slot to the hut'],'middle',BLUE)
    return page('What is added to the existing turnout?','Two position switches, three light beams and a feed to the frog. The servo stays as installed.',o,
        ('Frog: the metal piece where the rails cross. Which rail must feed it depends on the route.','Not to scale. Today: servo installed on the test track, not yet connected. Proposed: designed on paper only.'))
@add
def additions():
    return page('What does each addition prevent?','A derailment on points that are not set, points that move under a train, and a short circuit.',
        table((0,245,640),('Addition','What it does','What it prevents'),(
        ('2 position switches','Report that the points have reached|the end of their travel','Derailment on points that moved only|part way: loose wire, debris, jammed servo'),
        ('3 light beams','Detect cars at each end of the turnout,|also cars that draw no current','Points moving under a train or|under a car left behind'),
        ('Frog relay 1','Connects the frog to the correct rail,|switched directly by the position switches','A short circuit at the frog, which stops|every train on that supply'),
        ('Frog relay 2','Takes power off the frog|during every move','A short circuit in mid-travel, and|worn contacts in relay 1'),
        ('Turnout hut','Checks before each move and verifies|the position afterwards','Points moved by a late or|incorrect command'))),
        ('Points: the movable rails. Relay: an electrically operated switch. The servo itself does not report its position.','Known gap: a single car standing between the beams is not detected if it draws no current.'))
@add
def where():
    x,y=70,120; q=lambda k:pt('closed',k,x,y); o=img('closed',x,y)
    def dim(a,b,dx,dy): a,b=q(a),q(b); return line(f'M{a[0]+dx:.1f} {a[1]+dy:.1f}L{b[0]+dx:.1f} {b[1]+dy:.1f}',BLUE,2.4)+''.join(f'<circle cx="{p[0]+dx:.1f}" cy="{p[1]+dy:.1f}" r="4" fill="{BLUE}"/>' for p in (a,b))
    o+=dim('l0','l1',0,-2)+dim('w0','w1',0,-2)+dim('h0','h1',0,0)
    o+=T(284,160,'250 mm (10 in) long',19,1,BLUE,'end',HALO)+T(770,238,'50 mm (2 in) wide',19,1,BLUE,'start',HALO)+line('M728 262L766 240',BLUE)+T(770,390,'100 mm (4 in) high',19,1,BLUE,'start',HALO)+line('M698 384H766',BLUE)
    o+=call(q('trench'),(330,560),['lamp cables in a trench'],'middle')+call(q('track'),(150,470),['track'],'middle')
    return page('Where does a turnout hut stand?','Beside the single track, in the space that a second track would take.',o,
        ('Turnout hut: the enclosure of the turnout controller, one per turnout, styled as a signal tower. The street lamps are decorative.','Nominal sizes, designed for a track spacing of 61 mm (2.4 in). Not constructed; the fit is to be verified on site.'))
@add
def inside():
    x,y=40,120; q=lambda k:pt('open',k,x,y); o=img('open',x,y)
    for k,to,l,a in (('ctl',(250,132),['Controller'],'middle'),('timer',(478,132),['Keep-alive timer'],'middle'),('mon',(660,154),['Voltage monitor'],'middle'),('can',(830,132),['Network interface'],'middle'),
        ('dcc',(890,330),['Track inputs'],'start'),('lamp',(890,415),['Lamp drivers'],'start'),('fuse',(890,500),['Fuses'],'start')): o+=call(q(k),to,l,a)
    for k,to,l in (('frog',(150,570),['Frog relays']),('servo',(320,570),['Servo relay']),('ka',(478,570),['Keep-alive relay']),('sup',(680,570),['5 V supplies'])): o+=call(q(k),to,l,'middle')
    return page('What is in a turnout hut?','One controller, and separate parts that stop a move if the controller fails.',o,
        ('Seen with the long wall removed. The next pages state what each part does.','All cables leave through plugs in the floor. Paper design, not constructed.'))
@add
def move():
    S=(('1','Block is clear','main computer',1),('2','Beams clear, signals red','turnout hut',1),('3','Frog off','no short circuit',0),('4','Servo moves the points','approx. 1 s, assumed',0),('5','New position is proven','position switch',1),('6','Servo off','a spring holds the points',0),('7','Frog on','a train may proceed',0))
    o='';w,h=226,118; P=[(i*258,150) for i in range(4)]+[(i*258,340) for i in range(3)]
    for (n,a,b,c),(x,y) in zip(S,P): o+=rc(x,y,w,h,BLUE if c else GR,'#eeeefc' if c else '#fff',2 if c else 1.6)+T(x+16,y+36,n,24,1,BLUE if c else GR)+T(x+16,y+70,a,19,1)+T(x+16,y+97,b,18)
    for i in range(3): o+=arrow(f'M{i*258+w+4} 209H{i*258+252}')
    for i in range(2): o+=arrow(f'M{i*258+w+4} 399H{i*258+252}')
    o+=arrow(f'M{3*258+113} 272V304H113V334')
    o+=T(0,122,'Blue: a check that must pass',18,0,BLUE)
    o+=T(0,520,'If a beam is broken during the move:',20,1,RED)+T(0,550,'The servo and the frog are switched off, and the position counts as unknown. No train may proceed.',18)
    o+=T(0,592,'If the hut refuses a command:',20,1,RED)+T(0,622,'The command is discarded. It is never stored and carried out later.',18)
    return page('How does a turnout move safely?','In seven steps, three of them checks. If a check fails, no train may proceed.',o,
        ('Points: the movable rails. Frog: the metal piece where the rails cross. Designed on paper, not programmed or tested.',))
@add
def ctlfail():
    return page('What if the controller in a hut fails?','Signals go dark, servo and frog lose power, and a spring holds the points where they are.',
        table((0,245,640),('Part','What it does','What it prevents'),(
        ('One controller|per turnout','Has its own program and memory','One fault that disables or moves|several turnouts'),
        ('Keep-alive timer|and relay','Switch off servo, signals and frog if the|program is silent for approximately 0.1 s','A signal left at green, or a frog left live,|when the program locks up'),
        ('Voltage monitor','Switches off the same loads below|approximately 4.55 V of the 5 V supply','Incorrect moves by a controller|at low voltage'),
        ('Servo relay','Powers the servo only during a move','Points that move without a command,|for example at start-up'),
        ('2 lamp drivers','Keep every lamp off until commanded','A lamp lit without a command|after a restart'))),
        ('0.1 s is a design value; 4.55 V is from the datasheet. Relay: an electrically operated switch.','Designed on paper, not tested.'))
@add
def cabfail():
    return page('What if a cable or a supply fails?','The fault is intended to stay in one circuit, and a missing report counts as a fault.',
        table((0,245,640),('Part','What it does','What it prevents'),(
        ('3 separate|5 V supplies','Feed the controller, the servo with the|lamps, and the tag readers','A controller restart when the servo jams|and draws its highest current'),
        ('6 resettable fuses','Protect each type of 5 V cable that leaves|the hut; they reset after cooling','An overheated cable, or loss of the hut.|The supply itself limits only above 2.5 A'),
        ('2 track inputs,|isolated','Read commands from the rails, and confirm|that the next track is energized','Track voltage, approx. 15 V, in the controller;|a green signal into dead track'),
        ('Network interface,|isolated','Reports status to the main computer.|It cannot issue commands','A fault that spreads from hut to hut;|trains that run on outdated status'),
        ('Separate driver for|the street lamps','Keeps the decorative lamps apart|from the signals','A street lamp fault that changes|a signal'))),
        ('Isolated: the signal crosses a gap without an electrical connection. Tag readers identify the trains.','Designed on paper, not tested.'))
@add
def wired():
    R=((['Servo'],'Power during a move, and the position to go to','3 conductors, supplied with the servo'),(['2 position switches'],'Which end of travel the points have reached','4 x 0.20 mm² (24 AWG)'),(['Frog and rails'],'Track power to the frog, through the two frog relays','3 x 0.82 mm² (18 AWG)'),(['3 light beams'],'Whether a car stands at an end of the turnout','8 x 0.20 mm² (24 AWG)'))
    o=rc(800,130,200,470,BLUE,'#eeeefc',2)+T(900,360,'Turnout hut',20,1,BLUE,'middle')
    for i,(a,b,c) in enumerate(R):
        y=130+i*122; w=5 if i==2 else 3; o+=box(0,y,210,104,a)+line(f'M210 {y+52}H800',INK,w)+T(505,y+38,b,18,0,INK,'middle')+T(505,y+80,c,18,0,GR,'middle')
    return page('What is wired from the turnout to the hut?','Four things: the servo, the position switches, the frog and the light beams.',o,
        ('Sizes are per conductor. AWG: North American wire size.','Signals, block lights, detectors and tag readers have their own cables. Designed on paper.'))
@add
def power():
    o=box(0,290,190,100,['12 V supply','2 A fuse per hut'])+line('M190 340H250M250 180V500M250 180H290M250 340H290M250 500H290',INK,2.5)
    for y in (180,340,500): o+=box(290,y-36,120,72,['5 V','1.5 A'])
    o+=line('M410 180H700M410 340H700',INK,2.5)+box(700,144,300,72,['Controller','network, light beams, block light 5'])+box(700,304,300,72,['Tag readers','own fuse, 0.75 A'])
    o+=line('M410 500H640M640 440V560M640 440H700M640 560H700',INK,2.5)+box(450,458,160,84,['Keep-alive','relay'],BLUE,'#eeeefc',BLUE)
    o+=box(700,404,300,72,['Servo','through the servo relay'])+box(700,524,300,72,['Signals, block lights','and frog relays'])
    o+=T(530,574,'opens if the',18,0,BLUE,'middle')+T(530,597,'program stops',18,0,BLUE,'middle')
    return page('How is a hut powered?','One 12 V feed is split into three 5 V supplies, so that a jammed servo cannot restart the controller.',o,
        ('One 12 V supply serves two huts. Cable: 0.82 mm² (18 AWG) up to 17 m (56 ft), 1.3 mm² (16 AWG) up to 27 m (89 ft),','for a voltage drop of 8 % at most at 1.34 A, calculated. Designed on paper.'))
@add
def owners():
    return page('What do the owners decide about the huts?','Four choices. The current design is recommended for each.',
        table((0,215,610),('Question','Current design, recommended','Alternative'),(
        ('How many huts?','One per turnout: most faults then|affect one turnout only','One per two turnouts: fewer huts, but one fault|affects both, and over 80 connections are|needed where the board has 68'),
        ('Which controller?','Arduino Mega, a programmable board:|52 to 60 of its 68 connections are used','Arduino Nano: a smaller hut, but extra chips|and separate enclosures for the tag readers'),
        ('How do block lights|3 and 4 get data?','Through the rails: no added cable','A separate cable, or leave the two lights out.|Light 2 could then not announce a train'),
        ('Which lamp plug?','One plug with 20 contacts and a|terminal board outside the hut','Four plugs, one per lamp cable:|easier to trace, no terminal board'))),
        ('See also the section Decisions Required.','Counts of connections are from the paper design.'))
@add
def tests():
    return page('What is settled by a test or a measurement?','Five items. The design continues with the first option until the result is known.',
        table((0,165,455,790),('Item','Current design','Alternative','Settled by'),(
        ('4 relays','Soldered to the board','Plug-in relays: easier to replace,|but 10 A at the frog, not 16 A','Short-circuit test'),
        ('Servo supply','1.5 A for servo and lamps','2 A, if the jammed servo draws|more than 0.9 A','Current measurement'),
        ('Hut location','Beside the track, cables down|through the shelf','Below the shelf: concealed, but less|accessible and with longer cables','Site measurement'),
        ('12 V supplies','In the control enclosure','Below the shelf near the huts: shorter|cables, but receptacles at high level','Site measurement'),
        ('Circuit board','Wired by hand','Manufactured board: identical|in every hut','The first hut, once|it is proven'))),
        ('Servo supply: the other loads take 0.5 A, calculated without the street lamps.',))
@add
def fixes():
    return page('What must be corrected before the first hut is constructed?','Seven small items, found when the drawings were checked on paper.',
        table((0,225,615),('Item','Finding','Correction'),(
        ('Light beam cable','A broken conductor can read as clear','One resistor at each beam input, so that|it reads as occupied'),
        ('Light beam plug','6 contacts for 8 conductors','Plug with 8 contacts'),
        ('Position switches','A switch that stays pressed reads as set','Program to check both at every move'),
        ('Keep-alive timer','Can close its relay during a restart','One resistor and two connections'),
        ('Servo relay check','Reads a spare contact, not the supply','Measure the servo supply itself'),
        ('Lamp fuse','0.5 A is too high for the thin conductors','0.25 A; the load is approximately 0.1 A'),
        ('Floor of the hut','15 plugs drawn, 16 needed; the slot of|10 mm (3/8 in) is too narrow to grip them','Add one plug and widen the slot'))),
        ('Resistor: a small part that gives an open circuit a defined reading.',))
LAMP={'P':('#dfeaff','#7f9bd0'),'1':('#ff2a36','#b0101c'),'2':('#ff2a36','#b0101c'),'3':('#ffffff','#6c6d6f'),'4':('#ffc21a','#b98900'),'5':('#ffc21a','#b98900')}
@add
def lights():
    x,y=120,236; o=img('front',x,y); X=dict(zip('P12345',(82,249,416,583,750,917)))
    L={'P':('Power','cool white','hut has power and','its program runs'),'1':('Train detected','red','detector senses','current in the track'),'2':('Confirmed','red','same signal,','checked by the hut'),'3':('Train planned','white','a train may','be in the block'),'4':('Computer lost','yellow, flashing','main computer silent','or track power off'),'5':('Hut stopped','yellow, flashing','the program in the','hut is not running')}
    for k,l in L.items():
        q=pt('front',k,x,y); q=(q[0],q[1]-24); o+=line(f'M{q[0]:.1f} {q[1]:.1f}L{X[k]} 232',INK,1.5)+T(X[k],130,l[0],19,1,INK,'middle')+T(X[k],154,l[1],17,0,GR,'middle')+T(X[k],184,l[2],17,0,INK,'middle')+T(X[k],206,l[3],17,0,INK,'middle')+line(f'M{X[k]-70} 220H{X[k]+70}',LINE)+line(f'M{X[k]} 220V232',INK,1.5)
    o+=T(690,462,'Sign: block, line and mile',18)+line('M618 456H684',INK,1.5)
    return page('What do the block lights show?','Whether a train is in the block, and whether the lights themselves can be trusted.',o,
        ('Block: one section of track. Each block has one fixture. It informs people and does not control trains.','Width 60 mm (2 3/8 in), height 50 or 75 mm (2 or 3 in), nominal. Designed, not constructed.'))
@add
def read():
    S=(('No train known','1o 2o 3o 4o 5o'),('Train in the block','1* 2* 3* 4o 5o'),('Train approaching','1o 2f 3f 4o 5o'),('Status unknown','1? 2p 3p 4o 5o'),('Computer silent or track off','1? 2? 3? 4f 5o'),('Hut stopped','1? 2? 3? 4o 5f'),('No power at the hut','1o 2o 3o 4o 5o'))
    X=dict(zip('P12345',(330,410,480,550,640,710))); o=''.join(T(X[k],130,k,18,1,INK,'middle') for k in X)+T(790,130,'What it tells people',17,0,GR); y=148
    M=('a single car can be missed','block is occupied','a train is about to enter','block may be occupied','do not rely on 1 to 3','do not rely on 1 to 3','do not rely on any light')
    for i,(n,s) in enumerate(S):
        bad=i>3; o+=line(f'M0 {y}H1000')+T(0,y+37,n,19,1); P='P*' if i<5 else 'Po'
        for k,m in [P]+s.split():
            f,e=LAMP[k]; cx,cy=X[k],y+31
            if m=='?': o+=T(cx,cy+7,'any' if i==3 else 'ignore',17,0,GR,'middle'); continue
            o+=f'<circle cx="{cx}" cy="{cy}" r="14" fill="{f if m!="o" else "#55575b"}" stroke="{e if m!="o" else "#3f4043"}" stroke-width="2"/>'
            if m in 'fp': o+=''.join(line(f'M{cx+17*u:.0f} {cy+17*v:.0f}L{cx+23*u:.0f} {cy+23*v:.0f}',INK,2.2) for u,v in ((.7,.7),(-.7,.7),(.7,-.7),(-.7,-.7)))
            if m=='p': o+=T(cx,cy+6,'s',17,1,INK,'middle')
        o+=T(790,y+37,M[i],18,bad,RED if bad else INK); y+=62
    y+=30; lg=lambda x,m,t:(f'<circle cx="{x}" cy="{y}" r="11" fill="{"#55575b" if m=="o" else "#fff"}" stroke="#3f4043" stroke-width="2"/>'+(''.join(line(f'M{x+14*u:.0f} {y+14*v:.0f}L{x+19*u:.0f} {y+19*v:.0f}',INK,2.2) for u,v in ((.7,.7),(-.7,.7),(.7,-.7),(-.7,-.7))) if m in 'fp' else '')+(T(x,y+5,'s',16,1,INK,'middle') if m=='p' else '')+T(x+26,y+6,t,17))
    o+=lg(14,'*','lit')+lg(120,'o','dark')+lg(240,'f','flashing')+lg(390,'p','short pulse every 2 s')
    return page('How are the block lights read?','First look at P: if it is dark, or light 4 or 5 flashes, do not rely on the other lights.',o,
        ('Light 1 may flash once per second in a clear block: the detector tests itself. Proposed, not tested.',))
@add
def rear():
    x,y=200,106; q=lambda k:pt('rear',k,x,y); o=img('rear',x,y)
    o+=call(q('mast'),(330,372),['All conductors run','inside the mast'],'end')+call(q('res'),(690,410),['5 resistors','limit the current of the lights'])
    o+=call(q('rib'),(690,505),['Cable from the turnout hut','power, and lights 2 to 5'],'start',BLUE)+call(q('pair'),(288,515),['Cable from the detector','light 1 only'],'end',BLUE)
    return page('How is a block light wired?','Two thin cables come up through the shelf: one from the hut, one from the occupancy detector.',o,
        ('Light 1 is switched by the detector and light 5 by the keep-alive relay, so neither depends on the program in the hut.','Rear view, cut open, foot rotated. Conductors: 0.08 mm² (28 AWG), in the mast 0.05 mm² (30 AWG). Designed, not tested.'))

FADE='<defs><linearGradient id="fb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient><linearGradient id="fr"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient></defs>'
DEFS='<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#6c6d6f"/></marker></defs>'
def sec(o,t,n):
    d=(DEFS if 'url(#ah)' in o else '')+(FADE if 'url(#fb)' in o else '')
    o=f'<title>{t}</title>{d}\n<rect width="1000" height="715" fill="#fff"/>\n{o}'
    for k in ('ah','fb','fr'): o=o.replace(f'id="{k}"',f'id="t{k}{n}"').replace(f'url(#{k})',f'url(#t{k}{n})')
    return f'<section class="wide" style="height:7.15in"><svg viewBox="0 0 1000 715" style="display:block;width:10in;height:7.15in" xmlns="http://www.w3.org/2000/svg" font-family="{FONT}" fill="{INK}">{o}</svg></section>\n'
A,Z='<!-- turnout pages by turnout-draw/draw.py -->\n','<!-- end of turnout-draw pages -->'
new=''
for i,f in enumerate(PG):
    o=f(); t=re.search('>([^<]+)</text>',o)[1]; s=[v for v in re.findall(r'font-size="([\d.]+)"',o) if float(v)*.96<15]; assert not s,(t,s); assert not re.search('[—!]',re.sub('<[^>]+>','',o)),t
    print(i+3,len(re.sub('<[^>]+>',' ',o).split()),'words',t); new+=sec(o,t,i)
h=io.open(CH,encoding='utf-8').read()
if A in h: a,b=h.index(A),h.index(Z)+len(Z)
else:
    R=[re.search(r'<section[^>]*><img src="fig/%s\.png"[^>]*></section>'%n,h) for n in ('turnout-moved','turnout-hut','turnout-hut-wires','block-lights')]; assert all(R); a,b=R[0].start(),R[-1].end(); assert h[a:b].count('<section')==4
for a,c,d,e in (('Turnout Actuation','servo (position-controlled motor) and sensors, existing and proposed','Additions to the Turnout','sensors and frog feed, and what each one prevents'),
    ('Turnout Hut','internal components and the hazard each one addresses','Turnout Hut','location, contents, sequence of a move and response to faults'),
    ('Wiring and Open Decisions','field wiring, power distribution and decisions outstanding','Wiring and Open Items','cables, power, decisions, tests and corrections'),
    ('Block Lights','indicators that show whether a block, one section of track, is occupied','Block Lights','lights that show whether a block, one section of track, is occupied')):
    u,v=f'<b>{a}</b></td><td>{c}</td>',f'<b>{d}</b></td><td>{e}</td>'; assert (u in h)!=(v in h),a; h=h.replace(u,v)
if A in h: a,b=h.index(A),h.index(Z)+len(Z)
else: a=h.index(R[0][0]); b=h.index(R[-1][0])+len(R[-1][0])
io.open(CH,'w',encoding='utf-8',newline='\n').write(h[:a]+A+new+Z+h[b:]); print('chapter',len(h)//1024,'KB before')
