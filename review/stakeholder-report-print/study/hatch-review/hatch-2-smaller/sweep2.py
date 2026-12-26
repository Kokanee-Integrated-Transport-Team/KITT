"""Swept width at hatch 2 for every track arrangement. mm, plan view.
s = distance from the wall centre, positive to the outside (south). x = sideways, positive to the room side (west), 0 = line of the Phase 2 track.
Same cars, turnout and allowances as ../pr-290/sweep.py and check.json: Peco large turnout 258 long, 12 degrees, angle point 120 from the toe; each side 4 sway + 5 track position + 25 finger gap,
then 12 lining + 10 framing for the rough opening. Cars rigid, both truck centres on the track. python sweep2.py -> table and sweep2.json"""
import math,json
DS=1.0; PI=120; LT=258; AT=math.radians(12); RT=PI/math.tan(AT/2)
HALF=117.5/2
PL={'panel':-HALF-20,'room face':-HALF,'far face':HALF,'far trim':HALF+20}
CARS={'85 ft car':(298,208,[(298,37)]),'SD40-2':(230,152,[(230,37)]),'60 ft box car':(232,162,[(232,37)]),'can car 53 ft':(200,140,[(200,35),(122,66)]),'can car 60 ft':(215,155,[(215,35),(122,66)])}
GAP=4+5+25; FR=12+10
class Path:
    """track from far inside the room; heading 0 = square through the wall, positive = turning to the west"""
    def __init__(p,s0=-1300,x0=0,h0=0): p.p=[(s0,x0)];p.h=math.radians(h0);p.minR=1e9
    def go(p,L,R=None,sg=1):
        n=max(1,int(round(L/DS)));d=L/n
        if R: p.minR=min(p.minR,R)
        for _ in range(n):
            if R:p.h+=sg*d/R/2
            s,x=p.p[-1];p.p.append((s+d*math.cos(p.h),x+d*math.sin(p.h)))
            if R:p.h+=sg*d/R/2
        return p
    def to_s(p,s): return p.go((s-p.p[-1][0])/math.cos(p.h)) if s>p.p[-1][0] else p
    def turn(p,deg,R):                       # until the heading is deg
        a=math.radians(deg)-p.h; return p.go(abs(a)*R,R,1 if a>0 else -1) if abs(a)>1e-6 else p
    def turnout(p,sg=1):                     # curved leg of the turnout
        a=RT*AT; p.go(a,RT,sg); return p.go(LT-PI-PI if False else max(0,(LT-(RT*math.sin(AT)))/math.cos(AT)))
def corner(p,R): p.turn(90,R); p.depth=p.p[-1][0]; p.xc=p.p[-1][1]; return p.go(500)
def variant(kind,toe=None,R=900,**k):
    """returns (Phase 1 track, Phase 2 track)"""
    if kind=='2tracks':                      # today and A: turnout toe at s=toe, square track
        return corner(Path().to_s(toe).turnout(),R),Path().to_s(1200)
    if kind=='B':                            # turnout inside, both tracks parallel at spacing g, curve begins at c
        g=k['g'];p=Path().to_s(toe).turnout(); xr=R*(1-math.cos(AT)); p.go(max(0,(g-p.p[-1][1]-xr)/math.sin(AT))); p.turn(0,R); p.par=p.p[-1][0]; p.to_s(k['c']); return corner(p,R),Path().to_s(1200)
    if kind=='C':                            # one track, curve starts inside, at angle th at the toe (s=toe) outside; the Phase 1 track takes the straight leg, the Phase 2 track branches back to the south
        th=k['th'];s0=toe-R*math.sin(math.radians(th)); q=Path().to_s(s0).turn(th,R); a=Path();a.p=list(q.p);a.h=q.h; b=Path();b.p=list(q.p);b.h=q.h
        a.start=s0; a.go(LT); corner(a,R); b.turnout(-1).turn(0,R); b.off=b.p[-1][1]; b.to_s(1200); return a,b
    if kind=='D':                            # one square-free track: straight at an angle
        q=Path(-900,-900*math.tan(math.radians(k['th'])),k['th']).to_s(900); return q,q
def sweep(path,car,planes):
    B,tc,boxes=CARS[car];pts=path.p;out={p:[1e9,-1e9] for p in planes};n=len(pts)
    # start index near the wall only
    for i in range(0,n-1,2):
        ax,ay=pts[i]
        if ax<-700 or ax>520: continue
        j=min(n-1,i+int(tc)-2)
        while j<n-1 and math.hypot(pts[j][0]-ax,pts[j][1]-ay)<tc: j+=1
        if j>=n-1: break
        bx,by=pts[j]; d=math.hypot(bx-ax,by-ay); ux,uy=(bx-ax)/d,(by-ay)/d; cx,cy=(ax+bx)/2,(ay+by)/2
        for l,w in boxes:
            c=[(cx+sx*l/2*ux-sy*w/2*uy, cy+sx*l/2*uy+sy*w/2*ux) for sx,sy in((1,1),(1,-1),(-1,-1),(-1,1))]
            for p in planes:
                for k in range(4):
                    (s1,x1),(s2,x2)=c[k],c[(k+1)%4]
                    if (s1-p)*(s2-p)<=0 and s1!=s2:
                        x=x1+(x2-x1)*(p-s1)/(s2-s1); o=out[p]; o[0]=min(o[0],x); o[1]=max(o[1],x)
    return out
def width(tracks,cars=None):
    r={}
    for n,v in PL.items():
        r[n]=[1e9,-1e9]
    for t in tracks:
        for c in cars or CARS:
            o=sweep(t,c,list(PL.values()))
            for n,v in PL.items(): r[n]=[min(r[n][0],o[v][0]),max(r[n][1],o[v][1])]
    return r
NOM=[125,140,150,175,200,225,250,275,300,325,350,375,400,425,450,475,500,550,600]
up=lambda v:next(n for n in NOM if n>=v-.5)
def need(r):
    """clear widths needed (finished) at each plane, and the rectangular rough opening through the wall"""
    e={n:(a-GAP,b+GAP) for n,(a,b) in r.items()}
    rough=(min(e['room face'][0],e['far face'][0])-FR,max(e['room face'][1],e['far face'][1])+FR)
    return e,rough
if __name__=='__main__':
    J={}
    def show(name,tr):
        f=lambda t:{k:[round(q) for q in v] for k,v in t.items()}
        can=width(tr,['can car 53 ft','can car 60 ft']);pc=width(tr,['85 ft car']);al=width(tr); e,ro=need(al)
        d=getattr(tr[0],'depth',None)
        J[name]={'can':f(can),'85ft':f(pc),'all':f(al),'finished':{k:round(v[1]-v[0]) for k,v in e.items()},'finished_can':{k:round(v[1]-v[0]) for k,v in need(can)[0].items()},'finished_85':{k:round(v[1]-v[0]) for k,v in need(pc)[0].items()},'edges':f(e),'rough':[round(q) for q in ro],'rough_w':round(ro[1]-ro[0]),'leg':d and round(d),'xc':d and round(tr[0].xc)}
        q=J[name];print('%-34s leg %5s | finished can room %3d far %3d, 85ft room %3d far %3d, all panel %3d trim %3d | rough %d (%d..%d)'%(name,q['leg'],q['finished_can']['room face'],q['finished_can']['far face'],q['finished_85']['room face'],q['finished_85']['far face'],q['finished']['panel'],q['finished']['far trim'],q['rough_w'],*q['rough']))
    show('single straight track',[Path().to_s(1200)])
    show('map today, toe -368 R1007',variant('2tracks',-368,1007))
    for t in (-588,-538,-488): show('today moved, toe %d R900'%t,variant('2tracks',t,900))
    for R in (559,700): show('today moved, toe -538 R%d'%R,variant('2tracks',-538,R))
    for t in (-59,0,50,79,100,150):
        for R in ((900,700,559) if t in(50,100,150) else (900,)): show('A toe %+d R%d'%(t,R),variant('2tracks',t,R))
    for g in (50,61,90):
        for c in (-79,0,100):
            v=variant('B',-600,900,g=g,c=c); show('B spacing %d curve from %+d (par %d)'%(g,c,round(v[0].par)),v)
    for R in (900,700,559):
        for th in (6,12,18,24,30,36):
            v=variant('C',100,R,th=th); show('C angle %d R%d start %d off %d'%(th,R,round(v[0].start),round(v[1].off)),v)
    for th in (5,10,15,20,30): show('D one straight track at %d deg'%th,variant('D',th=th))
    json.dump(J,open('sweep2.json','w'),indent=1)
