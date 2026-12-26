"""Draws the eleven layout study pages: page-1.html to page-11.html (one <section> each), page-N.png, and the report chapter all.html.
All numbers: numbers.json (made by make_numbers.py). Track lines: map-live/index.html.
python -I draw.py: pages only.   ... png 1 5: also pictures.   ... overview: page pictures on one sheet."""
import io,json,os,re,shutil,subprocess,sys
from decimal import Decimal,ROUND_HALF_UP,ROUND_HALF_DOWN
D=os.path.dirname(os.path.abspath(__file__)); O=os.path.normpath(os.path.join(D,'..','..')); R=O+'/report/draft'
N=json.load(io.open(D+'/numbers.json',encoding='utf-8')); PC,EX,LY,BH=N['pieces'],N['extras'],N['layouts'],N['by_hand']
h=io.open(O+'/map-live/index.html',encoding='utf-8').read()
P={k:v for k,v in re.findall(r"\b([A-Z][A-Z0-9]{0,4}):'(M[^']+)'",h)}
P['CO']='M608 296 H612 C627 296 637 308 652 308 H869.4 A22 22 0 0 1 891.4 330'; P['S2']='M891.4 440 V458.6 A20.2 20.2 0 0 1 871.2 478.8 H616 C603 478.8 599 469.8 586 469.8'
P['TB']='M852 296 A39.4 39.4 0 0 1 891.4 335.4'; P['N2W']='M796 296 H852'; P['CMB']='M891.4 335.4 V384'
W=re.search(r'<g[^>]*>(?:(?!</g>).)*M74\.5 554\.5(?:(?!</g>).)*</g>',h,re.S)[0]
PH1='L2 WW WA WT WQ WX WE N2'.split(); PH2='L1 L3 N1 WTOP WJ WC WLOW S1 NW E2 CM E1'.split(); PH3='WYE NA NB NM NS UT SM SS ARRS'.split()
MAIN=[k for k in PH1+PH2+PH3 if k not in ('WQ','NS','SS')]
GREEN,RED,BLUE,INK,GR,LINE,WALL='#12863c','#c8102e','#0000dd','#2f3034','#6c6d6f','#b4b6bb','#dfe0e3'
FONT="D-DIN,Bahnschrift,'Segoe UI',sans-serif"
def hu(v,n=0): return str(Decimal(str(v)).quantize(Decimal(1).scaleb(-n),ROUND_HALF_UP))
def usd(v): return f'${int(Decimal(str(v/10)).quantize(Decimal(1),ROUND_HALF_DOWN))*10:,}'   # half down, so that the difference of two layouts equals the price of the piece
def price(d): return usd(d['price']['value'])
def T(x,y,s,fs=18,b=0,c=INK,a='start'): return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs}" font-weight="{600 if b else 400}" fill="{c}" text-anchor="{a}">{s}</text>\n'
def track(ks,c,w,x=''): return ''.join(f'<path d="{P[k]}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" {x}/>\n' for k in ks)
def tag(x,y,s,r=12): return f'<rect x="{x-r:.1f}" y="{y-r:.1f}" width="{2*r}" height="{2*r}" rx="3" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'+T(x,y+r*.5,s,r*1.42,1,INK,'middle')
def plan(ox,oy,k,inner,wall=2.6): return f'<g transform="translate({ox-74*k:.1f} {oy-120*k:.1f}) scale({k:.4f})"><g fill="none" stroke="{WALL}">{re.sub("stroke(-width)?=.[^ >]*","",W).replace("<path",f"<path stroke-width={chr(34)}{wall}{chr(34)}")}</g>{inner}</g>\n'
def head(q,ans): return T(0,26,q.upper(),26,0,GR)+T(0,62,ans,20,1)
def note(*l): return ''.join(T(0,704-23*(len(l)-1-i),s,17,0,GR) for i,s in enumerate(l))
def page(q,ans,body,foot=()): return head(q,ans)+body+note(*foot)
OX,OY,K=62,128,1.05
X=lambda x:(x-74)*K+OX
Y=lambda y:(y-120)*K+OY
def rooms(*r): return ''.join(T(X(x),Y(y),s,16,0,'#7b7d82','middle') for x,y,s in r)
WELL,KIT,OFF,WORK,LNG=((842,232,'Wellness'),(842,250,'room')),(800,425,'Kitchen'),(276,510,'Offices'),(150,150,'Workstations'),(490,150,'Lounge')
def call(x,y,c,l,a='start',to=None):
    s=''
    if to: s=f'<path d="M{X(to[0]):.1f} {Y(to[1]):.1f}L{X(to[2]):.1f} {Y(to[3]):.1f}" stroke="{c}" stroke-width="1.5"/>'
    return s+''.join(T(X(x),Y(y)+22*i,t,18 if i==0 else 17,i==0,c if i==0 else INK,a) for i,t in enumerate(l))
BP,WT=N['by_place'],N['waits']; bp=lambda k:hu(BP[k]['value'],1)
def tr(x,y,n,l,w,c,loco): # a train seen from above: n cars of length l, the locomotive in front
    return ''.join(f'<rect x="{x+i*(l+4):.1f}" y="{y-w/2}" width="{l}" height="{w}" rx="2.5" fill="{c}"/>' for i in range(n))+f'<rect x="{x+n*(l+4):.1f}" y="{y-w/2}" width="{l*1.1:.1f}" height="{w}" rx="5" fill="{loco}"/>'
def p1():
    g=plan(OX,OY,K,track([k for k in PH1+PH2+PH3],LINE,3))+rooms(*WELL,KIT,OFF)
    g+=tag(X(836),Y(133),'A')+tag(X(870),Y(200),'B')+tag(X(594),Y(402),'C')+tag(X(200),Y(424),'D')
    for i,(a,t) in enumerate((('A','loaded at the fridge'),('B','unloaded in the wellness room'))): g+=T(X(490),Y(158)+26*i,a+':',18,1)+T(X(508),Y(158)+26*i,t,18)
    g+=T(X(218),Y(430),'unloading at the offices, Phase 3',18)+T(X(612),Y(397),'possible',18)+T(X(612),Y(397)+21,'extra stop',18)
    x,y=X(100),Y(150); g+=f'<path d="M{x} {y+30}H{x+330}M{x+40} {y+30}l22 34H{x+268}l22 -34" fill="none" stroke="{LINE}" stroke-width="3"/>'
    g+=tr(x+62,y+30,9,16,13,'#85878c',INK)+tr(x+120,y+64,1,16,13,BLUE,BLUE)
    g+=T(x,y+4,'Long train passes',17,0,GR)+T(x+174,y+90,'Beer train waits in the siding',17,1,BLUE,'middle')
    return page('Why does a beer sometimes have to wait?','The beer trains share one track with two long trains. They can pass each other only at a siding.',g,
        ('Siding: a second track beside the main track, also called a bypass or passing track.','Long trains: freight, 5.1 m (17 ft), and passenger, 4.9 m (16 ft), from Phase 3. Then one runs while the other rests.'))
def p2():
    g=plan(OX,OY,K,track(MAIN,LINE,3)+track(['WQ','NS','SS'],GREEN,8)+track(['WB'],RED,8))+rooms(*WELL,KIT,OFF)
    g+=tag(X(836),Y(133),'A')+tag(X(594),Y(412),'C')
    g+=call(735,150,GREEN,['Siding at A','keep, '+price(PC['passing_A'])],'end',(742,151,816,156))
    g+=call(321,250,GREEN,['North office siding','keep, '+price(PC['north_office'])],'middle',(321,276,321,308))
    g+=call(321,432,GREEN,['South office siding','keep, '+price(PC['south_office'])],'middle',(321,416,321,374))
    g+=call(614,372,RED,['Siding at C','leave out, saves '+price(PC['siding_C'])],'start',(553,367,609,367))
    return page('Which track can be left out?',f'The siding at C: it costs {price(PC["siding_C"])} and does not make the beer measurably faster.',g,
        ('This holds as planned: one long train rests while the other runs. Only if both always ran would the siding at C help.','Most of each price is two turnouts (track switches) with their controllers. The siding prices are under revision and expected to drop.'))
def p3():
    R=sorted((('Siding at A','passing_A'),('North office siding','north_office'),('South office siding','south_office'),('Siding at C','siding_C')),key=lambda r:-PC[r[1]]['longer_s']['value'][0])
    x0,k,y0=230,4.2,200; o=T(x0,y0-46,'Extra time per beer if this siding is left out',18,0,GR)+T(980,y0-46,'Price',18,0,GR,'end')
    for i,(n,q) in enumerate(R):
        y=y0+i*88; v,lo,hi=PC[q]['longer_s']['value']; o+=T(x0-18,y+7,n,20,1,INK,'end')+T(980,y+7,price(PC[q]),20,0,INK,'end')
        if lo<=0<=hi: o+=T(x0+14,y+7,'no measurable difference',20,1,RED)
        else: o+=f'<rect x="{x0}" y="{y-21}" width="{v*k:.1f}" height="42" fill="{GREEN}"/>'+T(x0+v*k+14,y+7,hu(v)+' s',20,1)+T(x0+v*k+66,y+7,f'({hu(lo)} to {hu(hi)} s)',17,0,GR)
    o+=f'<path d="M{x0} {y0-30}V{y0+3*88+30}" stroke="{INK}" stroke-width="1.5"/>'
    v=[PC[q]['longer_s']['value'][0] for _,q in R[:3]]
    return page('What does each siding do for the beer?',f'Three of them save the average beer {hu(min(v))} to {hu(max(v))} s each. The one at C saves nothing measurable.',o,
        (f'Complete layout (Phase 3). With all four sidings the average beer takes {hu(N["all_places_min"]["value"],1)} min.',f'Average over every combination of loading and unloading places, optional ones included; {N["study"]["beers_per_piece"]["value"]} simulated beers per siding.','In brackets: 95 % range.'))
def three(i): return i*345,310
def mini(x,y,w,inner,tags='AB'):
    k=w/833; o=plan(x,y,k,inner,5)
    for a,b,t in ((836,141,'A'),(862,215,'B'),(302,420,'D')):
        if t in tags: o+=tag((a-74)*k+x,(b-120)*k+y,t,10.5)
    return o
def p4():
    o=''; H=[('Phase 1','Wellness room',PH1,[],'p1','AB'),('Phase 2','Kitchen added',PH2,PH1,'p2','AB'),('Phase 3','Offices added',PH3,PH1+PH2,'p3','ABD')]; prev=None
    for i,(a,b,new,old,l,t) in enumerate(H):
        x,w=three(i); L=LY[l]; o+=T(x,130,a,21,1)+T(x+78,130,b,18,0,GR)+mini(x,152,w,track(old,LINE,9)+track(new,GREEN,11),t)
        o+=T(x,384,price(L),34,1)+T(x,409,'in total' if prev is None else f'in total, {usd(int(price(L)[1:].replace(",",""))-prev)} more',18,0,GR); prev=int(price(L)[1:].replace(',',''))
        m=hu(L['average_min']['value'],1) if i<2 else bp('p3_to_B_min')
        o+=T(x,468,m+' min',26,1)+T(x,492,'from order to B, average',18,0,GR)+T(x,551,hu(L['never_wait']['value'])+' of 100',26,1)+T(x,575,'beers never wait for a long train',18,0,GR)
    return page('What does each phase cost, and how fast is the beer?',f'The complete layout costs {price(LY["p3"])} and brings the beer to the wellness room (B) in {bp("p3_to_B_min")} min.',o,
        ('Green: new in that phase. Times are simulated. Every total includes approximately $4,920 already spent.','From Phase 2 the freight train is longer: 5.1 m (17 ft) instead of 1.8 m (6 ft).',f'Phase 3: half of the beers go to the offices (D), in {bp("p3_to_D_min")} min. The {hu(LY["p3"]["never_wait"]["value"])} of 100 counts B and D together; for B alone it is {hu(BP["p3_to_B_never_wait"]["value"])}.'))
# right part of the plan, enlarged
def crop(ox,oy,k,x0,y0,w,h,inner,wall=2.6):
    return f'<svg x="{ox}" y="{oy}" width="{w*k:.1f}" height="{h*k:.1f}" viewBox="{x0} {y0} {w} {h}">'+f'<g fill="none" stroke="{WALL}">{re.sub("stroke(-width)?=.[^ >]*","",W).replace("<path",f"<path stroke-width={chr(34)}{wall}{chr(34)}")}</g>{inner}</svg>\n'
GAP=''.join(f'<path d="M891.4 {y-8}v16" stroke="#fff" stroke-width="13"/><path d="M891.4 {y-9}v18" stroke="{LINE}" stroke-width="3"/>' for y in (386,440))
def p5():
    k,x0,y0,ox,oy=1.28,540,122,90,100; U=lambda x:(x-x0)*k+ox; V=lambda y:(y-y0)*k+oy
    g=crop(ox,oy,k,x0,y0,375,392,track(MAIN,LINE,2.6)+track(['CO','S2','CR','NL'],'#fff',8)+track(['CO','S2','CR','NL'],RED,4.5)+track(['TB'],'#fff',11)+track(['TB'],BLUE,7)+GAP,2)
    g+=T(U(842),V(215),'Wellness',16,0,'#7b7d82','middle')+T(U(842),V(215)+20,'room',16,0,'#7b7d82','middle')+T(U(720),V(420),'Kitchen',16,0,'#7b7d82','middle')
    def c(x,y,col,l,a,to): return f'<path d="M{to[0]:.1f} {to[1]:.1f}L{to[2]:.1f} {to[3]:.1f}" stroke="{col}" stroke-width="1.5"/>'+''.join(T(x,y+22*i,t,19 if i==0 else 17,i==0,col if i==0 else INK,a) for i,t in enumerate(l))
    g+=c(620,262,BLUE,['Short link, '+price(EX['short_leg']),'Lets long trains go around the wellness','room. Being simulated: see next page.'],'start',(612,262,U(884),V(304)))
    g+=c(620,412,RED,['Two kitchen sidings, '+price(EX['creston'])+' each','Needed only if beer is loaded or','unloaded in the kitchen.'],'start',(612,406,U(874),V(400)))
    g+=c(100,205,RED,['Long shortcut, '+price(EX['long_shortcut']),'Same job as the short link. No','measurable gain in Phase 3.'],'start',(U(668),258,U(668),V(304)))
    g+=c(200,632,RED,['Siding along the kitchen, '+price(EX['south_kitchen']),'Saves 5 s per beer at best.'],'start',(U(668),612,U(668),V(484)))
    return page('Could more track help?','One short link might, and it is being simulated. The four red pieces are not proposed.',g,('Space for these pieces has not been measured.',))
ROOM='NM NB NA N1 L1 WW WA WQ WX WE E1 CM E2 NW S1 ARRS SM UT'.split(); RND='NM NB NA N1 L3 N2W TB CMB E2 NW S1 ARRS SM UT'.split()
def p6():
    a,c=LY['p2'],LY['p2_leg']; f=lambda q:hu(q['never_wait']['value'])+' of 100'; B=BH['both_ways']; v=B['never_wait_phase_2']; leg=price(EX['short_leg'])+' more'; o=''
    C=[('Through the wellness room',track(ROOM,INK,8),'No new track','Trains visit the room on every lap',f(a)),('Around the wellness room',track(RND,BLUE,8),leg,'Trains never visit the room',f(c)),
       ('Both',track(ROOM,INK,8)+track(['L3','N2W','TB'],'#fff',15)+track(['L3','N2W','TB'],BLUE,8),leg,'Trains visit, unless a beer is on order','being simulated' if v is None else hu(v)+' of 100')]
    k=.79
    for i,(t,s,p,q,r) in enumerate(C):
        x,w=three(i); 
        if i==2: o+=f'<rect x="{x-16}" y="100" width="{w+16}" height="535" rx="8" fill="#f1f2fb"/>'
        o+=T(x,130,t,21,1)+(T(x+56,130,'selected',17,0,BLUE) if i==2 else '')
        o+=crop(x,150,k,540,122,375,372,track(MAIN,LINE,3)+s,3)+tag(x+(836-540)*k,150+(141-122)*k,'A',11)+tag(x+(864-540)*k,150+(215-122)*k,'B',11)
        if i: o+=T(x+(842-540)*k,150+(352-122)*k,'short link, '+hu(EX['short_leg']['length_m']['value'],1)+' m',17,0,BLUE,'end')+T(x+(842-540)*k,150+(352-122)*k+21,'('+hu(EX['short_leg']['length_ft']['value'])+' ft)',17,0,BLUE,'end')
        o+=T(x,488,p,26,1)+T(x,516,q,18)+T(x,574,r,26,1)+T(x,600,'beers never wait in Phase 2',18,0,GR)
    return page('Which way should the long trains go?','Through the wellness room, but around it while a beer is on order'+(', if the simulation confirms it.' if v is None else '.'),o,
        (f'In Phase 3, {hu(LY["p3"]["never_wait"]["value"])} of 100 beers never wait even without the short link.','If beer also goes to C in Phase 2, always going around makes the average beer slower.'))
def table(cols,G,y):
    o=''
    for x,l in cols: o+=''.join(T(x,y+21*i,t,17,0,GR,'end') for i,t in enumerate(l))
    y+=62
    for t,rows in G:
        if t: o+=T(12,y,t,18,1,GR); y+=16
        for r,rec in rows:
            if rec: o+=f'<rect x="0" y="{y}" width="1000" height="52" fill="#e3f2e8"/>'
            o+=f'<path d="M0 {y}H1000" stroke="#dcdde1"/>'+T(12,y+33,r[0],19,rec,GREEN if rec else INK)
            for (x,_),s in zip(cols,r[1:]):
                if s=='being simulated': o+=T((x+988)/2-20,y+33,s,19,1,BLUE,'middle'); continue
                o+=T(x,y+33,s,19 if len(s)<12 else 17,rec,INK if s!='being simulated' else BLUE,'end')
            y+=52
        y+=46
    return o
mi=lambda L:hu(L['average_min']['value'],1)+' min'
nw=lambda L:hu(L['never_wait']['value']); lp=lambda L:hu(L['laps']['value'])
def p7():
    a,b=LY['p1'],LY['p1_no_passing_A']; d=PC['passing_A']['longer_s']; s=hu((b['average_min']['value']-a['average_min']['value'])*60)
    sv=int(price(a)[1:].replace(',',''))-int(price(b)[1:].replace(',',''))
    return page('Phase 1: is the siding at A worth it?',f'Yes: the average beer arrives {s} s sooner and the freight train runs more laps.',table([(500,('Total','price')),(640,('Average time','per beer')),(800,('Beers of 100','that never wait')),(988,('Laps per hour,','freight train'))],[
        ('',[(('Recommended: with siding at A',price(a),mi(a),nw(a),lp(a)),1),(('Without siding at A',price(b),mi(b),nw(b),lp(b)),0)])],165)
        +''.join(f'<circle cx="5" cy="{430+i*40-6}" r="4" fill="{INK}"/>'+T(24,430+i*40,t,19) for i,t in enumerate((
          'With it, the beer train waits at the fridge and is loaded at once.',f'Without it, the beer train often has to come from elsewhere: loaded after {hu(BP["p1_no_passing_A_loaded_after_s"]["value"])} s, not {hu(BP["p1_loaded_after_s"]["value"])} s.',f'With it, more beers wait behind the freight train, but only {hu(WT["p1"]["value"])} s on average.'))),
        (f'Leaving it out saves only {usd(sv)} of its {price(PC["passing_A"])}, because part of it is already bought.',f'Simulated, {a["beers"]["value"]} beers per row. A wait counts from {BH["wait_counts_from_s"]["value"]} s.'))
def p8():
    a,b,c,d=(LY[k] for k in('p2','p2_with_C','p2_leg','p2_shortcut')); v=BH['both_ways']['never_wait_phase_2']; z='being simulated'
    t=BH['both_ways'].get('average_min_phase_2'); l=BH['both_ways'].get('laps_phase_2')
    return page('Phase 2: is the siding at C worth it?',f'No: it adds {price(PC["siding_C"])}, and the average beer still takes {mi(b)}.',table([(560,('Total','price')),(685,('Average time','per beer')),(825,('Beers of 100','that never wait')),(988,('Laps per hour','in wellness room'))],[
        ('',[(('Recommended: without siding at C',price(a),mi(a),nw(a),lp(a)),1),(('With siding at C',price(b),mi(b),nw(b),lp(b)),0)]),
        ('Recommended layout plus one new piece',[(('Short link, around the room only for a beer',price(c),z if t is None else hu(t,1)+' min','' if v is None else hu(v),'' if l is None else hu(l)),0),(('Short link, always around the room',price(c),mi(c),nw(c),lp(c)),0),(('Long shortcut, always around the room',price(d),mi(d),nw(d),lp(d)),0)])],150),
        ('0 laps: the freight train never enters the wellness room. That is why always going around is not proposed.',f'Simulated, only {a["beers"]["value"]} beers per row: {nw(a)} and {nw(b)} of 100 are the same result.'))
def p9():
    r=lambda n,k,rec:((n,price(LY[k]),bp(k+'_to_B_min')+' min',bp(k+'_to_D_min')+' min',nw(LY[k]),lp(LY[k])),rec)
    return page('Phase 3: is the siding at C worth it?','As planned, no. It would spare some beers a wait only if both long trains always ran.',table([(425,('Total','price')),(545,('Average','to B')),(660,('Average','to D')),(815,('Beers of 100','that never wait')),(988,('Laps per hour,','both long trains'))],[
        ('As planned: one long train rests while the other runs',[r('Recommended: without siding at C','p3',1),r('With siding at C','p3_with_C',0)]),
        ('If both long trains always ran',[r('Without siding at C','p3_run',0),r('With siding at C','p3_with_C_run',0)])],150),
        ('B is in the wellness room, D is at the offices.',f'Simulated, {LY["p3"]["beers"]["value"]} beers per row: {nw(LY["p3"])} and {nw(LY["p3_with_C"])} of 100 are the same result; {nw(LY["p3_run"])} and {nw(LY["p3_with_C_run"])} are not.'))
def bul(B,x=215):
    y=170; o=''
    for a,b in B:
        o+=f'<circle cx="5" cy="{y-7}" r="4" fill="{INK}"/>'+T(26,y,a,20,1); L=b.split('|')
        o+=''.join(T(x,y+27*j,t,20) for j,t in enumerate(L)); y+=27*(len(L)-1)+72
    return o
def p10():
    n=round(N['study']['runs']['value'],-3)
    return page('How was it tested?','By computer simulation only. Nothing has been tried on real track.',bul([('Runs:',f'approximately {n:,} over all layouts, train directions and starting positions.|Each figure shown rests on {min(L["beers"]["value"] for L in LY.values())} to {N["study"]["beers_per_piece"]["value"]} simulated beers.'),
        ('Beers:','one order at a time. Several orders at once were not compared.'),('Stops:',f'the train stood {BH["stop_study_s"]["value"]} s to load and {BH["stop_study_s"]["value"]} s to unload.'),
        ('To be repeated:',f'the project now assumes {BH["stop_now_s"]["value"]} s per stop. Times will be shorter, and the|comparison of the layouts is to be run again.')]))
def p11():
    q=BH['not_in_times']
    return page('What is not in these numbers?','Some delays and some purchases are not counted yet; both add to the figures shown.',bul([('Not in the times:',f'slowing down to stop exactly at a lift, {q["stopping_s"]} s per stop, and the safety rules|for the right of way between trains, {q["rules_min"]} min or more per beer.'),
        ('Not in the prices:','tax, shipping, fridge, wall openings and hatches, 24 V supplies, cork under|the track, rail joiners, signal masts and the electronics for turning trains.'),
        ('Tolerance:',f'middle estimates. The complete layout could cost {usd(BH["p3_range"]["value"][0])} to {usd(BH["p3_range"]["value"][1])}.'),('Space:','taken from a scaled plan. All track is subject to field measurement.')]))
def sec(o,t): return f'<section class="wide" style="height:7.15in"><svg viewBox="0 0 1000 715" style="display:block;width:10in;height:7.15in" xmlns="http://www.w3.org/2000/svg" font-family="{FONT}" fill="{INK}"><title>{t}</title>\n<rect width="1000" height="715" fill="#fff"/>\n{o}</svg></section>\n'
ALL=[p1,p2,p3,p4,p5,p6,p7,p8,p9,p10,p11]
for i,f in enumerate(ALL,1):
    o=f(); t=re.search('>([^<]+)</text>',o)[1]; io.open(f'{D}/page-{i}.html','w',encoding='utf-8',newline='\n').write(f'<!-- made by layout-study/pages/draw.py; every number with its source in numbers.json -->\n'+sec(o,t))
    small=[s for s in re.findall(r'font-size="([\d.]+)"',o) if float(s)*.96<14]; assert not small,small
    print(i,len(re.sub('<[^>]+>',' ',o).split()),'words',t)
io.open(D+'/all.html','w',encoding='utf-8',newline='\n').write(''.join(io.open(f'{D}/page-{i}.html',encoding='utf-8').read() for i in range(1,len(ALL)+1)))
if 'png' in sys.argv: # a copy of preview.py in a temporary folder, so that no test page ever lies in chapters/
    import tempfile
    B=tempfile.mkdtemp(); os.makedirs(B+'/draft/chapters'); shutil.copy2(O+'/report/build.py',B)
    for f in ('preview.py','ff.css'): shutil.copy2(R+'/'+f,B+'/draft')
    for i in [int(a) for a in sys.argv[2:]] or range(1,len(ALL)+1):
        n=f'zz-ls{i}.html'; shutil.copy2(f'{D}/page-{i}.html',B+'/draft/chapters/'+n)
        print(i,subprocess.run([sys.executable,'-I',B+'/draft/preview.py',n],cwd=B,capture_output=True,text=True,timeout=80).stdout.split('\n')[0]); shutil.move(B+'/draft/previews/'+n.replace('.html','.png'),f'{D}/page-{i}.png')
    shutil.rmtree(B,ignore_errors=True)
if 'overview' in sys.argv: # all page pictures on one sheet: overview.png
    import tempfile
    n=len(ALL); rows=-(-n//3); f=D+'/overview.html'; io.open(f,'w',encoding='utf-8').write('<!DOCTYPE html><body style="margin:0;background:#888;display:grid;grid-template-columns:repeat(3,900px);gap:14px;padding:14px">'+''.join(f'<div style="width:900px;height:695px;overflow:hidden;background:#fff"><img src="page-{i}.png" style="width:900px;display:block"></div>' for i in range(1,n+1)))
    subprocess.run([r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe','--headless=new','--disable-gpu','--hide-scrollbars','--user-data-dir='+tempfile.mkdtemp(),f'--window-size={3*914+14},{rows*709+14}','--screenshot='+D+'/overview.png','file:///'+f.replace('\\','/')],timeout=60,capture_output=True); os.remove(f); print('overview',os.path.getsize(D+'/overview.png'))
