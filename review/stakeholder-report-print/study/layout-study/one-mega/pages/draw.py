"""Two report pages on one controller for two turnouts. Numbers: ../prices.json. Writes page-1.html, page-2.html and one-controller.html (both)."""
import io,json,os
D=os.path.dirname(os.path.abspath(__file__)); R=json.load(io.open(D+'/../prices.json',encoding='utf-8')); O=R['options']
INK,GR,LINE,GREEN,RED,BLUE,OR='#2f3034','#6c6d6f','#b4b6bb','#12863c','#c8102e','#0000dd','#c05f00'; FONT="D-DIN,Bahnschrift,'Segoe UI',sans-serif"
T=lambda x,y,s,fs=18,b=0,c=INK,a='start':f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs}" font-weight="{600 if b else 400}" fill="{c}" text-anchor="{a}">{s}</text>\n'
L=lambda d,c=INK,w=2,da='':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"'+(f' stroke-dasharray="{da}"' if da else '')+'/>\n'
B=lambda x,y,w,h,s=INK,f='#fff',k=1.8:f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" rx="4" fill="{f}" stroke="{s}" stroke-width="{k}"/>\n'
def page(t,ans,body): return f'<section class="wide" style="height:7.15in"><svg viewBox="0 0 1000 715" style="display:block;width:10in;height:7.15in" xmlns="http://www.w3.org/2000/svg" font-family="{FONT}" fill="{INK}"><title>{t.upper()}</title>\n<rect width="1000" height="715" fill="#fff"/>\n'+T(0,26,t.upper(),26,0,GR)+T(0,62,ans,20,1)+body+'</svg></section>\n'
def turnout(x,y): return L(f'M{x-20} {y}L{x+20} {y-9}',INK,3.4)+f'<circle cx="{x}" cy="{y-5}" r="4.5" fill="{INK}"/>\n'
def track(x,y,w): return L(f'M{x} {y}H{x+w}',LINE,3.4)
usd=lambda v:'$%d'%(round(v/10)*10)
C=[(262,'a','One controller','for each turnout',INK),(450,'b_end','One controller','for both turnouts',BLUE),(652,'c','One controller and','a dependent board',INK),(872,'d','Smaller controller','for each turnout',INK)]
def p1():
    o='<rect x="172" y="88" width="180" height="532" rx="6" fill="#eef6f0"/>\n'
    for x,k,a,b,c in C: o+=T(x,114,a,18,1,c,'middle')+T(x,136,b,18,1,c,'middle')
    y=212
    for x,k,*_ in C:
        o+=track(x-80,y,160)+turnout(x-50,y)+turnout(x+50,y)
        if k in 'a': o+=''.join(B(x+d-24,y-56,48,28,INK,'#fff')+L(f'M{x+d} {y-28}V{y-10}',OR,3) for d in(-50,50))
        if k=='b_end': o+=B(x-74,y-56,48,28,BLUE,'#eef0ff')+L(f'M{x-50} {y-28}V{y-10}',OR,3)+L(f'M{x-26} {y-42}H{x+50}V{y-10}',OR,7)
        if k=='c': o+=B(x-74,y-56,48,28,INK)+B(x+32,y-52,36,24,GR,'#f3f3f4')+''.join(L(f'M{x+d} {y-28}V{y-10}',OR,3) for d in(-50,50))+L(f'M{x-26} {y-41}H{x+32}',OR,4)
        if k=='d': o+=''.join(B(x+d-15,y-50,30,22,INK)+L(f'M{x+d} {y-28}V{y-10}',OR,3) for d in(-50,50))
    N={'2 m siding':('2 m (7 ft)',),'3 m siding':('3 m (10 ft)',),'8 m siding':('8 m (26 ft)',)}
    o+=T(0,262,'Price of the controls of one siding, by distance between its two turnouts',18,0,GR); y=262
    rows=[]
    for k,(n,) in N.items(): rows.append((n,[('not feasible',RED,1) if (c[1]=='b_end' and k[0]=='8') else (usd(O[c[1]][k]['control_mid']),INK,1) for c in C]))
    for n,v in rows:
        y+=36; o+=T(0,y,n,19)+''.join(T(c[0],y,s,21,b,cl,'middle') for c,(s,cl,b) in zip(C,v)); o+=L(f'M0 {y+11}H1000','#dfe0e3',1)
    def row(y,a,v,h=2):
        o=''.join(T(0,y+21*i,t,18) for i,t in enumerate(a))
        for c,cell in zip(C,v): o+=''.join(T(c[0],y+21*i,t,18,cell[0],cell[1],'middle') for i,t in enumerate(cell[2:]))
        return o+L(f'M0 {y+21*(h-1)+13}H1000','#dfe0e3',1)
    o+=row(406,('Conductors between','the two turnouts'),((0,INK,'none'),(0,INK,'45, through every','shelf joint'),(0,INK,'12, through every','shelf joint'),(0,INK,'none')))
    o+=row(464,('A stopped','controller affects'),((0,INK,'1 turnout'),(0,INK,'2 turnouts'),(0,INK,'2 turnouts'),(0,INK,'1 turnout')))
    o+=row(522,('Two independent','position reports'),((1,GREEN,'yes'),(1,RED,'no'),(1,RED,'no'),(1,GREEN,'yes')))
    o+=row(580,('Status','of the design'),((0,INK,'on paper,','furthest advanced'),(0,INK,'new wiring,','bench test needed'),(0,INK,'new board','to be designed'),(0,INK,'other program,','no reserve')))
    o+=T(0,650,'Recommended: one controller for each turnout, at every length.',20,1,GREEN)
    o+=T(0,678,'Controller: the small computer at a turnout. Prices in Canadian dollars: electronics, enclosures, supply and cables, before tax. Mostly from',16,0,GR)+T(0,699,'project records; cables, plugs and enclosures are estimates. Turnouts, motors, switches and signals, approximately $140, are the same in all options.',16,0,GR)
    return page('Can one controller run a whole siding?','Yes, up to approximately 3 m (10 ft), but it saves only $70 to $100 per siding and gives up a safety check.',o)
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
    sr=R['second_reading']; o+=L('M0 364H1000','#dfe0e3',1)
    o+=T(0,394,'What the second reading does not restore',20,1)
    for j,(a,b) in enumerate((('Moving points:','one faulty controller could move either turnout, also under a train.'),('Position switch:','if one stays pressed, both readings are wrong. This applies to every option; the program must check it at every move.'))): o+=f'<circle cx="5" cy="{417+26*j}" r="3" fill="{INK}"/>'+f'<text x="16" y="{423+26*j}" font-size="18"><tspan font-weight="600">{a}</tspan> {b}</text>\n'
    o+=B(0,472,1000,190,INK,'#fafafa',1.6)+T(18,502,'Decision required: may one controller confirm both turnouts of a pair?',21,1)
    near=[w for w in R['whole_layout'] if w['rule']=='near neighbours' and w['option']=='b_end'][0]
    P=[('(a)','No, as the safety rules now require.','One controller for each turnout, at every length. Recommended.',GREEN),
       ('(b)','Yes, only for turnouts up to 1 m (3 ft) apart, with the second reading.',f'Saves approximately {usd(R["close_pairs_saving_after_second_reading_mid"])} in total. Two such pairs exist, only if the siding at C is constructed.',INK),
       ('(c)','Yes, also for sidings of 2 to 3 m (7 to 10 ft), with the second reading.','Saves $70 to $100 per siding, less the second reading. Not recommended: long leads.',INK)]
    for j,(k,a,b,c) in enumerate(P): y=530+46*j; o+=T(18,y,k,18,1,c)+T(52,y,a,18,1,c)+T(52,y+21,b,18)
    o+=T(0,690,f'(b) and (c) change two safety rules: one controller for each turnout, and two confirmations from two controllers.',16,0,GR)+T(0,709,f'The second reading, approximately ${sr["one_turnout_low_mid_high"][1]:.0f} per turnout (estimate), is also recommended with (a), where no one checks a controller at its own turnout.',16,0,GR)
    return page('What is lost, and what can replace it?','The second, independent report that the points (movable rails) are set. A second reading replaces most of it.',o)
P=[p1(),p2()]
for i,s in enumerate(P,1): io.open(f'{D}/page-{i}.html','w',encoding='utf-8',newline='\n').write(s)
io.open(D+'/one-controller.html','w',encoding='utf-8',newline='\n').write('<!-- made by layout-study/one-mega/pages/draw.py; numbers from ../prices.json -->\n'+''.join(P))
