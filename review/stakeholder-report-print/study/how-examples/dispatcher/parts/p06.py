# ---------------------------------------------------------------- page 6: time and distance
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
b+=tx(gx(15),ya-8,'loads 30 s',12,'middle',400,INK,tg)+tx(gx(30),gyy(X['S1']+190)-8,'BEER-02 with the order:',12.5,'start',600,C['BEER-02'],tg)+tx(gx(30),gyy(X['S1']+190)+7,'car first, 20 scale mph all the way',12.5,'start',600,C['BEER-02'],tg)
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
 ['4','BEER-02','kitchen (3) to D (6)','125 s','368 s','0','none ahead: passes 3 without a stop; unloads until 398 s'],
 ['5','FREIGHT-01','lounge (11), bypass (13), to kitchen south (4)','0 s','352 s','69 s','BEER-01: 25 s in section 12, 44 s until it is at A']],'',['4%','10%','31%','7%','7%','7%','34%'])
page('Dispatcher: One Beer, Second by Second','One order to the offices (D). The plan sends the beer out ahead of the freight train and lets the two others pass each other at the fridge.',
 f'{fig}<div style="margin-top:4px">{t7}</div><div class="r" style="margin-top:5px"><ul style="flex:1"><li><b>Lines:</b> planned head of each train. <b>Shaded:</b> track held for it. Two shades never overlap, except on the two tracks at the fridge.</li><li><b>Small circles:</b> the same trains in the simulated run. Delivered after <b>400 s</b>, planned 398 s. FREIGHT-01 is early: it only slowed down, the plan counted a full stop.</li></ul><ul style="flex:1"><li><b>PASS-01</b> rests in the north siding (10) and is not drawn.</li><li><b>With the present right-of-way rules</b> the same case takes <b>423 s</b>: see How Right of Way Refuses a Proven Plan.</li></ul></div><p class="st" style="margin-top:3px">Simulated with the control program, Phase 3, no loaded train waiting at D, stops of 30 s, exact speeds, turnouts and detectors without delay. Exact stopping at a lift adds 12 to 15 s per stop.</p>')

