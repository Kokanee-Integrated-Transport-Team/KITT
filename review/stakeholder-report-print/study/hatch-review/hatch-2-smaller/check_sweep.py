"""Second, separate swept-path calculation for hatch 2, written without using sweep.py or sweep2.py. mm, plan view.
The track is a list of straights and arcs with exact formulas, the car body is cut with the whole wall thickness (not only the two faces).
s = from the wall centre, positive to the outside (south). x = from the kitchen track, positive to the west. python check_sweep.py"""
import math
W=117.5/2                                   # half the wall: 92.1 stud + 2 x 12.7 board
GAP=4+5+25; LIN=12+10                        # sway, track position, finger gap; lining, framing
CARS={'can':[(200,140,((-100,100,17.5),(-61,61,33)))], 'can60':[(215,155,((-107.5,107.5,17.5),(-61,61,33)))], '85ft':[(298,208,((-149,149,18.5),))]}
class Track:
    def __init__(t,s,x=0,h=0): t.seg=[];t.L=0;t.s,t.x,t.h=s,x,h
    def add(t,L,k=0):                         # k = curvature
        t.seg.append((t.L,L,k,t.s,t.x,t.h)); t.s,t.x,t.h=t.at(t.L+L); t.L+=L; return t
    def at(t,u):
        for a,L,k,s,x,h in t.seg:
            if u<=a+L+1e-9: break
        d=u-a
        if k==0: return s+d*math.cos(h),x+d*math.sin(h),h
        return s+(math.sin(h+k*d)-math.sin(h))/k, x-(math.cos(h+k*d)-math.cos(h))/k, h+k*d
def leg(toe,R,pi=120,length=258,a=12.):      # straight, turnout with a curved leg, curve R up to square, straight on
    a=math.radians(a); r=pi/math.tan(a/2); t=Track(-1500); t.add(toe+1500).add(r*a,1/r)
    rest=(length-(t.s-toe))/math.cos(a)
    if rest>0: t.add(rest)
    t.add(R*(math.pi/2-a),1/R); t.depth=t.s; t.corner=t.x; return t.add(600)
straight=lambda h=0:Track(-1500*math.cos(math.radians(h)),-1500*math.sin(math.radians(h)),math.radians(h)).add(3000)
def clip(poly,lo,hi):
    for sg,c in ((1,lo),(-1,-hi)):
        out=[]
        for p,q in zip(poly,poly[1:]+poly[:1]):
            a,b=sg*p[0]-c,sg*q[0]-c
            if a>=0: out.append(p)
            if a*b<0: f=a/(a-b); out.append((p[0]+(q[0]-p[0])*f,p[1]+(q[1]-p[1])*f))
        poly=out
        if not poly: break
    return poly
def reach(tracks,cars,lo,hi):
    m,M=1e9,-1e9
    for t in tracks:
        for c in cars:
            for B,tc,boxes in CARS[c]:
                u=0
                while u<t.L-tc-1:
                    s,x,_=t.at(u)
                    if lo-400<s<hi+400:
                        a,b=u+tc-1e-6,min(t.L,u+tc*1.2)      # second truck: straight distance tc
                        for _ in range(28):
                            c2=(a+b)/2; S,X,_h=t.at(c2)
                            if math.hypot(S-s,X-x)<tc: a=c2
                            else: b=c2
                        S,X,_h=t.at(b); d=math.hypot(S-s,X-x); us,ux=(S-s)/d,(X-x)/d; ms,mx=(s+S)/2,(x+X)/2
                        for l0,l1,w in boxes:
                            for p in clip([(ms+l*us-v*ux,mx+l*ux+v*us) for l,v in((l0,-w),(l1,-w),(l1,w),(l0,w))],lo,hi): m=min(m,p[1]);M=max(M,p[1])
                    u+=2
    return m,M
def show(name,tr):
    r={}
    for c,n in ((['can','can60'],'can car'),(['85ft'],'85 ft')):
        for pl,q in (('panel',-W-20),('room face',-W),('far face',W),('far trim',W+20),('far+100',W+100)):
            a,b=reach(tr,c,q-.01,q+.01); r[n,pl]=(a-GAP,b+GAP)
        a,b=reach(tr,c,-W,W); r[n,'whole']=(a-GAP,b+GAP)
    a=min(v[0] for k,v in r.items() if k[1]=='whole')-LIN; b=max(v[1] for k,v in r.items() if k[1]=='whole')+LIN
    print(f"{name:34s} track outside {round(getattr(tr[0],'depth',0)):5d} |",' | '.join(n+': '+', '.join(f"{p} {r[n,p][1]-r[n,p][0]:.1f}" for p in('panel','room face','far face','whole','far trim','far+100')) for n in('can car','85 ft')),f"| rough {b-a:.1f} ({a:.1f} to {b:.1f})")
if __name__=='__main__':
    K=straight(); show('one straight track',[K])
    show('map, toe -368, R1007',[leg(-368,1007),K])
    show('moved, toe -538, R1007',[leg(-538,1007),K]); show('moved, toe -538, R900',[leg(-538,900),K])
    for R in (900,700,559): show(f'A toe +100, R{R}',[leg(100,R),K])
    for t in (50,75,150): show(f'A toe {t:+d}, R900',[leg(t,900),K])
    for pi,L,a in ((100,258,12),(140,258,12),(100,219,12),(120,258,10),(75,185,12)): show(f'A other turnout {pi}/{L}/{a}',[leg(100,900,pi,L,a),K])
    for h in (2,5,10,20): show(f'one track, slanted {h} deg',[straight(h)])
