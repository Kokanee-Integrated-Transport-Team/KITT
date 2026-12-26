"""Draws the KITT LINK pages (chapters 72b, 72c) and the code pages (73): one question per page, look of layout-study/pages/draw.py.
Screen pictures: panels/pictures/run7 (the program itself, demonstration data), cropped into fig/kl-*.png.
python -X utf8 -I kitt-link-and-code_draw.py : writes new-pages/71-, 72- and chapters/72b-, 72c-, 73-."""
import io,json,os,re,struct,zlib
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(D); O=os.path.normpath(os.path.join(R,'..','..')); PIC=O+'/panels/pictures/run7/'
INK,GR,LINE,BLUE,RED='#2f3034','#6c6d6f','#dcdde1','#0000dd','#c8102e'
FONT="D-DIN,Bahnschrift,'Segoe UI',sans-serif"
esc=lambda s:s.replace('&','&amp;')
def T(x,y,s,fs=18,b=0,c=INK,a='start'): return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs}" font-weight="{600 if b else 400}" fill="{c}" text-anchor="{a}">{esc(s)}</text>\n'
def head(q,ans): return T(0,26,q.upper().replace('CIRKITT','cirKITT'),26,0,GR)+T(0,62,ans,20,1)
def note(*l): return ''.join(T(0,704-23*(len(l)-1-i),s,17,0,GR) for i,s in enumerate(l))
def page(q,ans,body,foot=()):
    return f'<section class="wide" style="height:7.15in"><svg viewBox="0 0 1000 715" style="display:block;width:10in;height:7.15in" xmlns="http://www.w3.org/2000/svg" font-family="{FONT}" fill="{INK}"><title>{esc(q)}</title>\n<rect width="1000" height="715" fill="#fff"/>\n'+head(q,ans)+body+note(*foot)+'</svg></section>'
def bullets(x,y,L,step=40,fs=19):
    o=''
    for l in L:
        l=[l] if isinstance(l,str) else l
        o+=f'<circle cx="{x+4}" cy="{y-6}" r="4" fill="{INK}"/>'+''.join(T(x+22,y+24*i,t,fs) for i,t in enumerate(l)); y+=step+24*(len(l)-1)
    return o
def rows(cols,H,G,y,h=44):
    """cols: x of each column; H: header or None; G: list of (heading, rows); first cell bold; a cell that starts with ! is blue and bold"""
    o=''
    if H: o+=''.join(T(x,y,t,17,0,GR) for x,t in zip(cols,H)); y+=14
    for t,L in G:
        if t: o+=T(0,y+22,t,18,1,GR); y+=36
        for r in L:
            n=max(len(c) if isinstance(c,list) else 1 for c in r); hh=h+23*(n-1); o+=f'<path d="M0 {y}H1000" stroke="{LINE}"/>'
            for i,(x,c) in enumerate(zip(cols,r)):
                for j,s in enumerate(c if isinstance(c,list) else [c]):
                    m=s.startswith('!'); o+=T(x,y+h/2+7+23*j,s.lstrip('!'),19 if i==0 else 18,i==0 or m,BLUE if m else INK)
            y+=hh
        o+=f'<path d="M0 {y}H1000" stroke="{LINE}"/>'; y+=26
    return o
def crop(src,name,x,y,w,h):
    b=open(PIC+src+'.png','rb').read(); W,Hh,bd,ct=struct.unpack('>IIBB',b[16:26]); assert bd==8 and b[28]==0; n={2:3,6:4}[ct]; p=8; z=b''
    while p<len(b):
        l=struct.unpack('>I',b[p:p+4])[0]
        if b[p+4:p+8]==b'IDAT': z+=b[p+8:p+8+l]
        p+=l+12
    r=zlib.decompress(z); s=W*n; prev=bytearray(s); out=b''
    for j in range(y+h):
        f=r[j*(s+1)]; a=bytearray(r[j*(s+1)+1:(j+1)*(s+1)])
        for i in range(s) if f else ():
            L=a[i-n] if i>=n else 0; U=prev[i]
            if f==1: q=L
            elif f==2: q=U
            elif f==3: q=(L+U)>>1
            else:
                C=prev[i-n] if i>=n else 0; pa,pb,pc=abs(U-C),abs(L-C),abs(L+U-2*C); q=L if pa<=pb and pa<=pc else U if pb<=pc else C
            a[i]=(a[i]+q)&255
        prev=a
        if j>=y: out+=b'\0'+bytes(a[x*n:(x+w)*n])
    ch=lambda t,d:struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d))
    open(R+f'/fig/{name}.png','wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',w,h,8,ct,0,0,0))+ch(b'IDAT',zlib.compress(out,9))+ch(b'IEND',b''))
    return name,w,h
def shot(c,x,y,k,alt): n,w,h=c; return f'<image href="fig/{n}.png" x="{x}" y="{y}" width="{w*k:.1f}" height="{h*k:.1f}"><title>{esc(alt)}</title></image><rect x="{x}" y="{y}" width="{w*k:.1f}" height="{h*k:.1f}" fill="none" stroke="#9a9ba0" stroke-width="1.2"/>\n'
def chip(x,y,s,w): return f'<rect x="{x-w/2:.1f}" y="{y-17}" width="{w}" height="34" rx="6" fill="{BLUE}"/>'+T(x,y+6.5,s,19,1,'#fff','middle')
DEMO='Picture taken from the program itself, with demonstration data. The names and events shown are examples.'

def k1():
    k,x0,y0=.4,180,120; o=shot(crop('monitor-everyone','kl-monitor',0,0,1600,900),x0,y0,k,'KITT LINK, Monitor panel')
    for x,y,w,h in ((3,3,1594,62),(3,68,1594,38),(8,110,790,378),(802,110,790,378),(8,494,1584,374)):
        o+=f'<rect x="{x0+x*k:.1f}" y="{y0+y*k:.1f}" width="{w*k:.1f}" height="{h*k:.1f}" fill="none" stroke="{BLUE}" stroke-width="2.4"/>'
    def lab(x,y,l,a,px,py):
        e=x+(8 if a=='end' else -8); return f'<path d="M{e} {y-6}L{px} {py}" stroke="{BLUE}" stroke-width="1.6"/>'+''.join(T(x,y+22*i,t,19 if i==0 else 17,i==0,BLUE if i==0 else INK,a) for i,t in enumerate(l))
    X=x0+1600*k
    o+=lab(158,130,['Warnings','and number of','alarms'],'end',x0,y0+34*k)+lab(158,232,['Test track','with its trains'],'end',x0+3,y0+300*k)+lab(158,400,['Messages','to and from the','control boards'],'end',x0+3,y0+680*k)
    o+=lab(X+22,130,['Nine panels','to choose from'],'start',X,y0+88*k)+lab(X+22,232,['Every sensor','and its state'],'start',X-3,y0+300*k)
    return page('KITT LINK: What Does the Operator See?','One window that shows the trains, the sensors and every warning.',o,('KITT LINK is the screen program on the main computer. Today it shows the test track; the picture gives the arrangement only.',DEMO))
def k2():
    o=''
    for x,t,c,L in ((0,'It can',BLUE,('take and cancel beer orders','mute the sound of a locomotive','stop a test lap that is running',['start a test lap, with a password;','locked at present'],['record that a track section was checked by eye,','with a password'])),
                    (520,'It never',RED,('moves a train on its own, without an operator','moves a turnout','switches track power on or off','replaces an emergency stop',['proves that track power is off:','that is verified at the track']))):
        o+=T(x,140,t,24,1,c)+f'<path d="M{x} 156H{x+460}" stroke="{c}" stroke-width="2.5"/>'+bullets(x,200,L,50,20)
    return page('KITT LINK: What Can the Screen Do, and What Not?','It takes orders and shows the state of the railway. It is not a safety device.',o,
        ('Emergency stops are planned as hardwired buttons that work without this screen.','Test laps stay locked until turnout positions are confirmed automatically and two short circuits in the test track are corrected.','Readings can be old or missing. The screen then shows them as unknown, never as clear.'))
def k3():
    return page('KITT LINK: Who May Do What?','Everyone may look, order and stop a test lap. Changes need a password.',
        rows((0,190,720),('','May','Password expires'),[('',[
            ('Everyone',['look, place and cancel orders, mute the sound,','stop a test lap that is running'],'no password needed'),
            ('Administrator',['also: change names, beer totals and locomotives,','switch a beer stop on or off, release a halt'],'after 15 min without use'),
            ('Developer',['also: open the test panel and the wiring tool,','start a test lap (locked at present)'],['after 10 min without use,','or after 60 min']),
            ('Remote connection',['only look, and stop a test lap'],'does not apply')])],150,58),
        ('Halt: the program holds every automatic movement because it cannot tell where a train is.','Every change by an administrator is logged. If it cannot be logged, it is not made.'))
def k4():
    return page('KITT LINK: Which Panels Are Open to Everyone?','Nine panels. Alarms and Run mode are new, and Orders has new functions.',
        rows((0,170,860),None,[('',[
            ('Monitor','the test track with its trains, sensors and messages',''),
            ('Alarms','why the railway stopped, every fault, and what to do','!new'),
            ('Sensors','every sensor: its reading, its age and where it is wired',''),
            ('System','power and data connections, coloured by their state',''),
            ('Schedule','timed and automatic jobs, and the train each one uses',''),
            ('Statistics','beers ordered, deliveries and test laps',''),
            ('Orders','order a beer, choose the place, see the queue and the clock','!extended'),
            ('Run mode','whether an operator must attend, and the tests still open','!new'),
            ('Console','the same information as text, and the password entry','')])],100,52),
        ('The new parts were approved and added to the main program on December 25, 2026.','They have not been tried on the control computer yet.'))
def k5():
    return page('KITT LINK: What Else Belongs to It?','Four panels that need a password, and three small windows.',
        rows((0,240,720),('','What it is for','Who may open it'),[('',[
            ('Users and totals','names, beer totals and backups','administrator'),
            ('Roster','change the list of locomotives and their priority','administrator'),
            ('Test and routes','start and stop the attended test lap','developer'),
            ('cirKITT Designer','draw the wiring and check it on paper','developer')]),
          ('',[
            ('Throttle','drive one locomotive by hand; a trial, sends nothing yet','everyone'),
            ('Roster window','look at the list of locomotives','everyone'),
            ('Sensor window','see where each sensor is used','everyone')])],112,48),
        ('Throttle: the speed control of a locomotive. Full control with it needs a password.','The System panel of the page before is a draft and must not be used for wiring.'))
def k6():
    o=shot(crop('orders-small','kl-orders',8,108,862,285),0,100,1.158,'KITT LINK, Orders panel')
    o+=bullets(0,490,['To order: choose the place, type a name, choose 1 to 24 beers, press Order.','The clock on the left shows how long a delivery has been under way. Below it: the same trip at full scale (1:87).','Special guests come first, then first come, first served.'],40,19)
    return page('KITT LINK: How Is a Beer Ordered?','By name, on the Orders panel. Orders wait in the queue until the delivery equipment exists.',o,('B is the wall lift in the wellness room (tag ELEV-UNLOAD-01). “Not built yet” is what the screen really shows today.',DEMO.replace('events','the running delivery')))
def k7():
    o=shot(crop('alarms-small','kl-stop',0,64,800,220),0,100,1.25,'KITT LINK, stop message')
    o+=bullets(0,430,['The red bar stays on every panel until the stop has ended and has been acknowledged.','Acknowledge records that somebody has seen the message. It resets nothing.','Reset and restart are possible only at the machine.'],42,20)
    return page('KITT LINK: What Does It Say After a Stop?','What stopped, why, and the first step to take.',o,
        ('Works today: a short circuit on the track, a train that cannot be located, a stop that was not confirmed.','Not connected yet: lifts, hatches, stop buttons, and the call to the operator (lamps, sounder, message).',DEMO))
def k8():
    o=T(0,112,'Every fault, the worst first',20,1,BLUE)+shot(crop('alarms-small','kl-alarms',12,366,964,104),0,126,1.037,'KITT LINK, list of alarms')
    o+=T(0,288,'For the selected fault: what to do',20,1,BLUE)+shot(crop('alarms-picked','kl-alarm-detail',12,686,870,67),0,302,1.149,'KITT LINK, what to do')
    o+=bullets(0,430,['Critical faults are red, warnings amber.','A fault leaves the list only when the source reports that it is gone, never by time.','If a source falls silent, its fault stays in the list.'],42,20)
    return page('KITT LINK: Where Are Faults Listed?','On the Alarms panel, which is required before the first live run.',o,
        ('In the picture: Track A is the main output of the command station, not the lift at A. Overload: a short circuit or too much current.','Occupancy unknown: no reliable report whether a train stands in that track section.',DEMO))
def k9():
    o=shot(crop('runmode','kl-runmode',8,156,500,102),0,100,1.5,'KITT LINK, run mode')
    o+=T(0,316,'Proposed tests before normal operation, all open',20,1,BLUE)
    L=('Hand detection at loading lift A','Hand detection at wall lift B','Lift and track interlocks at A and B','A can lying on the track is detected','Stop when the computer falls silent'),('Every emergency stop button','Welded relays and stuck switches','Call to the operator','Then: signature of the owner')
    return page('KITT LINK: When May Trains Run Unattended?','Not yet. An operator attends every run until all tests are passed and signed.',o+bullets(0,358,L[0],40,20)+bullets(520,358,L[1],40,20),
        ('The screen cannot unlock normal operation; it only shows the state of the tests.','Detection of a can on the track is not designed yet.','Welded relay: an electrically operated switch whose contact has fused shut and no longer opens.'))
def k10():
    o=shot(crop('runmode-demo','kl-estop',8,516,494,284),0,100,1.27,'KITT LINK, emergency stop buttons')
    o+=''.join(T(670,132+i*96,a,20,1,c)+T(670,158+i*96,b,18)+T(670,181+i*96,d,18) for i,(a,c,b,d) in enumerate((('Green','#1a7f37','The button is released','and its wire is intact.'),('Red',RED,'A button is pressed','or its wire is broken.'),('Amber','#b45309','No valid report. It is','never shown as ready.'))))
    o+=bullets(0,530,['Indication only: the buttons are to be hardwired and to work without KITT LINK.','Today every line reads “source not built”, because no button is installed yet.'],42,20)
    return page('KITT LINK: Is Every Emergency Stop Ready?','The Run mode panel will show the state of all ten planned buttons.',o,('The two buttons at B (wall lift and unloader) share one circuit, so both lines turn red together.','ES, MS: tags of the buttons. Track lift: the loading lift at A.',DEMO))
def k11():
    return page('KITT LINK: What Do the New Panels Still Wait For?','The equipment. The screens are written; most of what they report on is not constructed.',
        rows((0,200,560),('','Data available now','Still missing'),[('',[
            ('Alarms',['short circuits, boards that do not report,','track sections unknown, computer too hot'],['lifts, fridge, turnout huts,','light beams at the turnouts']),
            ('Stop message',['faults on the test track'],['stop buttons, hatches, lifts,','lamps, sounder and message']),
            ('Orders',['place, queue and clock'],['the lifts, the distance travelled, and']+['what happens to a can nobody collects']),
            ('Run mode',['that an operator must attend'],['the acceptance tests and their signature'])])],150,70),
        ('The programs passed their automatic tests. They have not been tried on the control computer yet.','Also planned: a graphical control view, speed and stop requests from the screen, and a test mode for the lifts.'))
def k12():
    return page('KITT LINK: What Is Still to Be Decided?','Five points on the new panels. Each has a proposal, which is already in the program.',
        rows((0,470),('','Proposal'),[('',[
            ('Who may acknowledge an alarm?',['everyone at the control computer;','not over a remote connection']),
            ('Which faults are critical?',['track overload, halt, stop not confirmed,','restart of the command station, computer too hot']),
            ('Is a sound to announce a critical alarm?',['none so far']),
            ('How long is the list of past alarms kept?',['90 days']),
            ('Which tests come before unattended operation?',['eight tests: see “When May Trains Run Unattended?”'])])],150,62),
        ('Halt: the program holds every automatic movement because it cannot tell where a train is.',))

def full():
    s=io.open(R+'/before-redraw/72c-kitt-link-full.html',encoding='utf-8').read()
    g=re.search(r'<g data-tracks="true".*?</g>\s*<path data-gap[^>]*>\s*</g>',s,re.S)[0]; g=re.sub(r'\s*<path data-gap[^>]*>','',g)
    C={1:'#1a9bd7',2:'#0000dd',3:'#f08a1c'}
    for u,v in (('#1F6F78',C[1]),('#4A5563',C[2]),('#8A5A2B',C[3])): g=g.replace(u,v).replace(u.lower(),v)
    k,ox,oy=1.22,18,62; X=lambda x:ox+x*k; Y=lambda y:oy+y*k
    o=f'<g transform="translate({ox} {oy}) scale({k})">{g}</g>'
    for l,x,y,t in (('A',645,37,'loading at the fridge'),('B',747,134,''),('C',364,311,'unloading, optional'),('D',110,331,'unloading')):
        o+=f'<rect x="{X(x)-13:.1f}" y="{Y(y)-13:.1f}" width="26" height="26" rx="3" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'+T(X(x),Y(y)+6.5,l,18,1,INK,'middle')
        if t: o+=T(X(x)+22,Y(y)+6,t,18)
    o+=T(X(747)-22,Y(134)+6,'unloading',18,0,INK,'end')
    for x,y,p,c,n in ((671,172,'Phase 1',1,'wellness room and lounge'),(575,290,'Phase 2',2,'kitchen'),(160,252.5,'Phase 3',3,'offices')): o+=T(X(x),Y(y),p,22,1,C[c],'middle')+T(X(x),Y(y)+22,n,18,0,INK,'middle')
    x,y=X(420),Y(206); o+=f'<g fill="{INK}"><rect x="{x}" y="{y-9}" width="30" height="18" rx="3" stroke="#fff" stroke-width="2"/><rect x="{x+33}" y="{y-9}" width="34" height="18" rx="6" stroke="#fff" stroke-width="2"/></g>'+T(x+34,y-20,'example train',18,1,INK,'middle')
    return page('KITT LINK: What Does It Show of the Full Layout?','A plan of all three phases. No live readings and no commands yet.',o,
        ('Simplified from the screen, not to scale. As drawn, the layout has 16 track sections and 16 turnouts.','The siding at C is drawn, although the Layout Study recommends leaving it out.','None of this track is constructed, so no section is ever shown as clear, and no program can run a train on this plan.'))

def code():
    def box(x,y,w,h,t,l,ok,st):
        c=BLUE if ok else GR
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{"#f3f4fd" if ok else "#fff"}" stroke="{c}" stroke-width="2" {"" if ok else "stroke-dasharray=%s7 5%s"%(chr(34),chr(34))}/>'+T(x+14,y+25,t,20,1)+T(x+w-14,y+25,st,17,1,c,'end')+T(x+14,y+48,l,17)
    o=f'<rect x="1" y="112" width="500" height="508" rx="6" fill="none" stroke="{INK}" stroke-width="2.4"/>'+T(16,139,'Main computer (Raspberry Pi)',20,1)
    for i,b in enumerate((('KITT LINK screens','show what the boards report',1,'written'),('Safety logic','decides what movement is permitted',1,'written'),('Train control, test track','tests its own logic; live runs are locked out',1,'written'),('Beer orders','queue of orders',1,'written'),('Users, backup, wiring tool','administration and checks on paper',1,'written'),('Train planner, full layout','approved as a dry run: sends nothing to a train',0,'being added'),('Delivery sequence','from fridge to recipient',0,'not written'))): o+=box(16,151+i*67,470,60,*b)
    for y,h,b,ok in ((154,66,('Command station','additions for the test lap',1,'written'),1),(270,66,('Sensor board, test track','train detector, tag reader, lamps',1,'written'),1),(386,66,('Turnout huts','move and confirm the turnouts',0,'not written'),0),(502,66,('Lift and fridge boards','first trial versions',0,'not finished'),0)):
        c=BLUE if ok else GR; ym=y+33
        o+=box(620,y,378,h,*b)+f'<path d="M514 {ym}H606" stroke="{c}" stroke-width="2.5" {"" if ok else "stroke-dasharray=%s7 5%s"%(chr(34),chr(34))}/><path d="M604 {ym-7}l12 7l-12 7zM516 {ym-7}l-12 7l12 7z" fill="{c}"/>'
        o+=T(560,ym-13,'cable' if ok else 'planned',17,0,GR,'middle')
    return page('Software: What Is Written, and What Is Not?','The programs for the test track are written. Those for the full layout and the delivery are not finished.',o,
        ('No train is operated by this software at present.','The command station itself runs an existing open-source program for model railways, DCC-EX.'))
F=json.load(open(O+'/code-count/after-pr287/figures.json',encoding='utf-8'))
def size():
    N={'MO':'Screens and monitoring','HW':'Wiring and hardware design','TC':'Train control','SA':'Safety and interlocks','BE':'Beer orders and records','AD':'Users, backup, installation','FW':'Programs on the boards'}
    G=sorted(F['groups'].items(),key=lambda k:-k[1]['total']); assert set(N)==set(F['groups'])
    k,x0,y0=18,290,170; o=f'<rect x="{x0}" y="104" width="22" height="16" fill="{BLUE}"/>'+T(x0+30,118,'program',18)+f'<rect x="{x0+130}" y="104" width="22" height="16" fill="#b9baf5"/>'+T(x0+160,118,'automatic tests of the program',18)
    for i,(g,v) in enumerate(G):
        y=y0+i*62; p=v['pct_total']; a=p*v['product']/v['total']
        o+=T(x0-16,y+7,N[g],20,1,INK,'end')+f'<rect x="{x0}" y="{y-18}" width="{a*k:.1f}" height="36" fill="{BLUE}"/><rect x="{x0+a*k:.1f}" y="{y-18}" width="{(p-a)*k:.1f}" height="36" fill="#b9baf5"/>'+T(x0+p*k+12,y+7,f'{p:.0f} %',20,1)
    o+=f'<path d="M{x0} {y0-30}V{y0+6*62+30}" stroke="{INK}" stroke-width="1.5"/>'
    s=F['groups']['SA']; assert 1.8<s['test']/s['product']<2.05
    return page('Software: How Much Is There?',f'Approximately {round(F["total"],-3):,} lines of code. Almost half of them ({F["test"]/F["total"]*100:.0f} %) test the other half.',o,
        ('Safety and interlocks: approximately two lines of test for every line of program. Shares are rounded.','Counted in the main program on December 25, 2026, without blank lines, comments, documents and third-party software.'))
def write(L,*names):
    h='\n'.join(L)+'\n'
    for bad in ('\u2014','!</'): assert bad not in h,bad
    for n in names: io.open(R+'/'+n,'w',encoding='utf-8',newline='\n').write(h)
write([f() for f in (k1,k2,k3,k4,k5,k6,k7,k8,k9,k10,k11)],'new-pages/71-kitt-link.html','chapters/72b-kitt-link.html')
write([full()],'new-pages/72-kitt-link-full.html','chapters/72c-kitt-link-full.html')
write([code(),size()],'chapters/73-code.html')
