"""Two report pages on one controller for two turnouts. Numbers: ../prices.json, known prices only. Writes page-1.html, page-2.html and one-controller.html (both)."""
import io,json,os
D=os.path.dirname(os.path.abspath(__file__)); R=json.load(io.open(D+'/../prices.json',encoding='utf-8')); O=R['options']
INK,GR,LINE,GREEN,RED,BLUE,OR='#2f3034','#6c6d6f','#b4b6bb','#12863c','#c8102e','#0000dd','#c05f00'; FONT="D-DIN,Bahnschrift,'Segoe UI',sans-serif"
T=lambda x,y,s,fs=18,b=0,c=INK,a='start':f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs}" font-weight="{600 if b else 400}" fill="{c}" text-anchor="{a}">{s}</text>\n'
L=lambda d,c=INK,w=2,da='':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"'+(f' stroke-dasharray="{da}"' if da else '')+'/>\n'
B=lambda x,y,w,h,s=INK,f='#fff',k=1.8:f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" rx="4" fill="{f}" stroke="{s}" stroke-width="{k}"/>\n'
def page(t,ans,body): return f'<section class="wide" style="height:7.15in"><svg viewBox="0 0 1000 715" style="display:block;width:10in;height:7.15in" xmlns="http://www.w3.org/2000/svg" font-family="{FONT}" fill="{INK}"><title>{t.upper()}</title>\n<rect width="1000" height="715" fill="#fff"/>\n'+T(0,26,t.upper(),26,0,GR)+T(0,62,ans,20,1)+body+'</svg></section>\n'
def turnout(x,y): return L(f'M{x-20} {y}L{x+20} {y-9}',INK,3.4)+f'<circle cx="{x}" cy="{y-5}" r="4.5" fill="{INK}"/>\n'
def track(x,y,w): return L(f'M{x} {y}H{x+w}',LINE,3.4)
C=[(262,'a','One controller','for each turnout',INK),(450,'b_end','One controller','for both turnouts',BLUE),(652,'c','One controller and','a dependent board',INK),(872,'d','Smaller controller','for each turnout',INK)]
def p1():
    o='<rect x="172" y="88" width="180" height="500" rx="6" fill="#eef6f0"/>\n'
    for x,k,a,b,c in C: o+=T(x,114,a,18,1,c,'middle')+T(x,136,b,18,1,c,'middle')
    y=208
    for x,k,*_ in C:
        o+=track(x-80,y,160)+turnout(x-50,y)+turnout(x+50,y)
        if k in 'a': o+=''.join(B(x+d-24,y-56,48,28,INK,'#fff')+L(f'M{x+d} {y-28}V{y-10}',OR,3) for d in(-50,50))
        if k=='b_end': o+=B(x-74,y-56,48,28,BLUE,'#eef0ff')+L(f'M{x-50} {y-28}V{y-10}',OR,3)+L(f'M{x-26} {y-42}H{x+50}V{y-10}',OR,7)
        if k=='c': o+=B(x-74,y-56,48,28,INK)+B(x+32,y-52,36,24,GR,'#f3f3f4')+''.join(L(f'M{x+d} {y-28}V{y-10}',OR,3) for d in(-50,50))+L(f'M{x-26} {y-41}H{x+32}',OR,4)
        if k=='d': o+=''.join(B(x+d-15,y-50,30,22,INK)+L(f'M{x+d} {y-28}V{y-10}',OR,3) for d in(-50,50))
    kn=lambda k:'$%d'%round(sum(q['mid'] for q in O[k]['2 m siding']['parts'] if q['class']=='KNOWN PRICE'))   # only prices found in the project records; the estimates of prices.json are never printed (STYLE.md rule 15)
    def row(y,a,v,h=2):
        o=''.join(T(0,y+21*i,t,18) for i,t in enumerate(a))
        for c,cell in zip(C,v): o+=''.join(T(c[0],y+21*i,t,18 if len(cell)>3 or cell[2][:1]!='$' else 22,cell[0],cell[1],'middle') for i,t in enumerate(cell[2:]))
        return o+L(f'M0 {y+21*(h-1)+13}H1000','#dfe0e3',1)
    o+=row(258,('Longest distance','between turnouts'),((0,INK,'any'),(0,INK,'approx. 3 m (10 ft),','after a bench test'),(0,INK,'at least','8 m (26 ft)'),(0,INK,'any')))
    o+=row(316,('Conductors between','the two turnouts'),((0,INK,'none'),(0,INK,'45, through every','shelf joint'),(0,INK,'12, through every','shelf joint'),(0,INK,'none')))
    o+=row(374,('A stopped','controller affects'),((0,INK,'1 turnout'),(0,INK,'2 turnouts'),(0,INK,'2 turnouts'),(0,INK,'1 turnout')))
    o+=row(432,('Two independent','position reports'),((1,GREEN,'yes'),(1,RED,'no'),(1,RED,'no'),(1,GREEN,'yes')))
    o+=row(490,('Parts with a','known price'),tuple((1,c[4],kn(c[1])) for c in C))
    o+=row(548,('Price not','known yet'),((0,INK,'enclosures, plugs,','cables, small parts'),(0,INK,'the same, and 45','long conductors'),(0,INK,'the same, and','a new board'),(0,INK,'the same, and','fail-safe parts')))
    o+=T(0,622,'Recommended: one controller for each turnout, at every length. See Decisions Required.',20,1,GREEN)
    o+=T(0,660,'Controller: the small computer at a turnout. Known price: read in the project records, for the two turnouts of one siding, Canadian dollars before tax.',16,0,GR)+T(0,682,'One 12 V supply, $27, is included. Turnouts, motors, switches and signals are the same in all options and not included.',16,0,GR)+T(0,704,'Distances: calculated from the voltage lost in the cables, with an assumed motor current of 1 A. Paper study, nothing is constructed.',16,0,GR)
    return page('Can one controller run a whole siding?','Yes, up to approximately 3 m (10 ft), but a safety check is lost, and a saving is not proven.',o)
def p2():
    o=''; W=[(0,'As decided: two controllers',GREEN,'Each reports its own turnout.','One faulty controller cannot','confirm the whole route.'),(345,'One controller for both',RED,'Both reports come from one source.','One faulty controller can','confirm both wrongly.'),(690,'One controller, second reading',BLUE,'The next controller reads the same','position switches by its own wires.','Both answers must agree.')]
    for i,(x,t,c,*l) in enumerate(W):
        o+=T(x,108,t,20,1,c); y=262; m=x+155; o+=track(x+10,y,290)+turnout(m-80,y)+turnout(m+80,y)+B(m-72,126,144,30,INK,'#f3f3f4')+T(m,147,'main computer',17,0,INK,'middle')
        cb=lambda cx,s,col,w=104:B(cx-w/2,196,w,30,col)+T(cx,217,s,17,0,INK,'middle')
        if i==0:
            for d in(-80,80): o+=cb(m+d,'controller',INK)+L(f'M{m+d} 226V{y-10}',OR,3)+L(f'M{m+d} 196L{m+d*.5} 156',GREEN,3)
        if i==1: o+=cb(m,'controller',INK)+L(f'M{m-40} 226L{m-80} {y-10}M{m+40} 226L{m+80} {y-10}',OR,3)+L(f'M{m-9} 196V156M{m+9} 196V156',RED,3)
        if i==2: o+=cb(m-90,'controller',INK)+cb(m+85,'next controller',BLUE,132)+L(f'M{m-105} 226L{m-84} {y-10}M{m-60} 226L{m+72} {y-10}',OR,3)+L(f'M{m+60} 226L{m-72} {y-10}M{m+105} 226L{m+84} {y-10}',BLUE,2.4,'6 4')+L(f'M{m-85} 196L{m-40} 156',GREEN,3)+L(f'M{m+85} 196L{m+40} 156',GREEN,3)
        o+=''.join(T(x,298+23*j,s,18) for j,s in enumerate(l))
    o+=L('M0 384H1000','#dfe0e3',1)+T(0,424,'What the second reading does not restore',21,1)
    for j,(a,b,c) in enumerate((('Moving points:','one faulty controller could move either turnout, also under a train.',''),('Position switch:','if one stays pressed, both readings are wrong. This applies to every option.','The program must therefore check both switches at every move.'))):
        o+=f'<circle cx="5" cy="{454+36*j}" r="4" fill="{INK}"/>'+f'<text x="20" y="{460+36*j}" font-size="19"><tspan font-weight="600">{a}</tspan> {b}</text>\n'+(T(20,484+36*j,c,19) if c else '')
    o+=T(0,574,'Recommended: two controllers. The second reading is useful with them as well.',20,1,GREEN)
    o+=T(0,598,'Today no other controller checks what one reports about its own turnout.',18)
    o+=T(0,682,'One controller for both turnouts would change two safety rules: one controller for each turnout, and two confirmations from',16,0,GR)+T(0,704,'two controllers. See Decisions Required. Position switches: two at each turnout, they report where the points stand. Paper study.',16,0,GR)
    return page('What is lost, and what can replace it?','The second, independent report that the points (movable rails) are set. A second reading replaces most of it.',o)
P=[p1(),p2()]
for i,s in enumerate(P,1): io.open(f'{D}/page-{i}.html','w',encoding='utf-8',newline='\n').write(s)
io.open(D+'/one-controller.html','w',encoding='utf-8',newline='\n').write('<!-- made by layout-study/one-mega/pages/draw.py; numbers from ../prices.json -->\n'+''.join(P))
for f in ('new-pages','chapters'): io.open(D+'/../../../report/draft/'+f+'/51-one-controller.html','w',encoding='utf-8',newline='\n').write(''.join(P))   # into the report, after the turnout pages
