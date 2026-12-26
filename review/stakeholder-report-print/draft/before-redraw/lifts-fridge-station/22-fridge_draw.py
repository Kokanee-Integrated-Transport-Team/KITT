# python -I 22-fridge_draw.py : writes 22-fridge.html here and in ../chapters. Geometry read from the designer's front view (issue 172).
import io, math, os
D=os.path.dirname(os.path.abspath(__file__))+'/../'
B,R,G,K='#0000dd','#e01f2d','#6c6d6f','#2f3034'
o=[]; a=o.append
def T(x,y,s,z=14,an='start',w=400,c=K): a(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" text-anchor="{an}" font-weight="{w}" fill="{c}">{s}</text>')
def N(x,y,n): a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11.5" fill="{B}" stroke="#fff" stroke-width="1.5"/>'); T(x,y+5,n,15,'middle',600,'#fff')
# ---- millimetre geometry, read from the designer's front view (box 285 x 1018)
X=lambda p:(p-150)*.4612
Y1=lambda p:172.6+p*.4595
Y2=lambda p:560.4+p*.4595
cans=[(X(x),Y1(y)) for x,y in [(349,69),(491,90),(631,127),(550,246),(406,258),(285,337),(402,421),(546,431),(566,574),(423,595),(285,635),(367,753),(511,765),(630,845)]]
cans+=[(X(x),Y2(y)) for x,y in [(512,95),(367,108),(351,251),(494,270),(630,317),(543,431),(398,441),(285,530),(409,603),(553,619)]]
assert len(cans)==24
left=[(Y1(72),Y1(150)),(Y1(409),Y1(487)),(Y1(746),Y1(824)),(Y2(254),Y2(331)),(Y2(591),Y2(668))]
right=[(Y1(240),Y1(318)),(Y1(578),Y1(655)),(Y2(86),Y2(161)),(Y2(423),Y2(500))]
def can(x,y,hot=False,sw=1.6):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="32.3" fill="{"#f6b73c" if hot else "#cfe0f5"}" stroke="{"#9a6206" if hot else "#4a6fa5"}" stroke-width="{sw}"/>'
BX,BY=205.7,913.3
def barrel(ang):   # ang 0: pocket faces the outlet; -95: pocket faces up
    px=16.; r=34.; Rr=38.
    x=(Rr*Rr-r*r+px*px)/(2*px); h=math.sqrt(max(0,Rr*Rr-x*x))
    d=f'M{x:.2f} {-h:.2f}A{Rr} {Rr} 0 1 0 {x:.2f} {h:.2f}A{r} {r} 0 0 1 {x:.2f} {-h:.2f}Z'
    big = 1 if x<px else 0
    d=f'M{x:.2f} {-h:.2f}A{Rr} {Rr} 0 1 0 {x:.2f} {h:.2f}A{r} {r} 0 {1 if x>px else 0} 1 {x:.2f} {-h:.2f}Z'
    return f'<g transform="translate({BX} {BY}) rotate({ang})"><path d="{d}" fill="#4d5260" stroke="{K}" stroke-width="1"/></g>'
def flap(deg):
    t=math.radians(deg); return f'<path d="M247.6 878.8L{247.6+75*math.sin(t):.1f} {878.8+75*math.cos(t):.1f}" stroke="#12873f" stroke-width="5" stroke-linecap="round"/><circle cx="247.6" cy="878.8" r="3" fill="{K}"/>'
def scene(cs,ang,fl,cartcan=False):
    s='<rect x="0" y="0" width="285" height="1018" fill="#f3dba6" stroke="#6c6d6f" stroke-width="2.5"/><rect x="30" y="55" width="225" height="918" fill="#eaf4fd" stroke="#6c6d6f" stroke-width="1"/>'
    s+='<rect x="253" y="879" width="33.5" height="77" fill="#eaf4fd"/>'
    s+='<rect x="295" y="-170" width="110" height="1255" fill="#f1f1f3"/><path d="M297 -170V811M297 957V1085" stroke="#6c6d6f" stroke-width="5"/><path d="M405 -170V1085" stroke="#6c6d6f" stroke-width="2"/>'
    for k,r in left: s+=f'<path d="M30 {k:.1f}L92 {r+1:.1f}L30 {r:.1f}Z" fill="{K}"/><path d="M30 {r:.1f}L175 {r+8.6:.1f}" stroke="{K}" stroke-width="4"/>' if r<860 else f'<path d="M30 {k:.1f}L92 {r+1:.1f}L30 {r:.1f}Z" fill="{K}"/><path d="M30 {r:.1f}L170 {r+8.4:.1f}" stroke="{K}" stroke-width="4"/>'
    for k,r in right: s+=f'<path d="M255 {k:.1f}L193 {r+1:.1f}L255 {r:.1f}Z" fill="{K}"/><path d="M255 {r:.1f}L109 {r+8.6:.1f}" stroke="{K}" stroke-width="4"/>'
    s+='<rect x="238.5" y="791" width="16.5" height="88" fill="#9a9ca3"/>'
    s+=barrel(ang)
    s+=''.join(can(*c) for c in cs)
    s+='<path d="M222.3 950L300 956.4" stroke="#2f3034" stroke-width="4"/>'
    s+=f'<path d="M303 957L351 960L397 957V886H402V965H303Z" fill="{B}"/>'
    s+=fl
    return s
rest=cans
a(f'<section class="wide" style="height:7.15in"><svg viewBox="0 0 1000 715" style="display:block;width:10in;height:7.15in" xmlns="http://www.w3.org/2000/svg" font-family="D-DIN,Bahnschrift,\'Segoe UI\',sans-serif" fill="{K}"><title>THE FRIDGE (COLD-01)</title>')
a(f'<defs><marker id="b22" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0L10 5L0 10z" fill="{B}"/></marker><marker id="o22" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="3.6" markerHeight="3.6" orient="auto"><path d="M0 0L10 5L0 10z" fill="#a85500"/></marker><pattern id="h22" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="12" height="12" fill="#e4e4e7"/><path d="M0 0V12" stroke="#6c6d6f" stroke-width="4"/></pattern></defs><rect width="1000" height="715" fill="#fff"/>')
T(0,24,'THE FRIDGE (COLD-01)',26,c=G)
T(0,48,'Stores 24 cans at loading point A and hands one at a time to the loading lift. Proposed design, not constructed or tested.',15)
# ---- main cutaway
S=.385; X0,Y0=146,148
T(0,78,'Front View, Clear Door Removed',16,w=600)
a(f'<g transform="translate({X0} {Y0}) scale({S})"><rect x="-32" y="-170" width="27" height="1255" fill="url(#h22)"/>')
a(scene(rest[:-1],0,flap(14.5))+can(*rest[-1],True))
# whole small fridge above, not selected: dashed; two ports
a(f'<rect x="10" y="-165" width="265" height="162" fill="#fff" stroke="{B}" stroke-width="4" stroke-dasharray="14 9"/>')
a(f'<rect x="58" y="-12" width="34" height="70" fill="#eaf4fd" stroke="{G}" stroke-width="2"/><rect x="190" y="-12" width="34" height="70" fill="#eaf4fd" stroke="{G}" stroke-width="2"/>')
a(f'<path d="M75 -42V92" stroke="{B}" stroke-width="8" marker-end="url(#b22)"/><path d="M207 96V-38" stroke="#a85500" stroke-width="8" marker-end="url(#o22)"/>')
a(f'<path d="M352 360V150" stroke="{B}" stroke-width="9" marker-end="url(#b22)"/></g>')
px=lambda x:X0+x*S
py=lambda y:Y0+y*S
T(px(142),py(-105),'small fridge',14,'middle',600,B)
a(f'<text transform="translate({px(350)+5:.1f} {py(-55):.1f}) rotate(-90)" font-size="14" text-anchor="middle" fill="{G}">loading lift</text>'); T(446-14,78,'to scale, except 1',14,'end',c=G)
def lab(n,x,y,side,tx,ty,head,lines,bend=None):
    a(f'<path d="M{x:.1f} {y:.1f}L{tx:.1f} {ty:.1f}" stroke="{B}" stroke-width="1.6" fill="none"/><circle cx="{tx:.1f}" cy="{ty:.1f}" r="3" fill="{B}"/>')
    N(x,y,n)
    if side=='l':
        T(0,y+30-11,head,15,w=600) if False else None
# left labels: number at right end of the label column, text under one another
def L(n,y,head,lines,tx,ty):
    a(f'<path d="M11.5 {y:.1f}" />')
    N(12,y,n); T(30,y+5,head,15,w=600)
    for i,s in enumerate(lines): T(0,y+26+17*i,s,14)
    a(f'<path d="M{HX[n]} {y:.1f}L{tx:.1f} {ty:.1f}" stroke="{B}" stroke-width="1.5"/><circle cx="{tx:.1f}" cy="{ty:.1f}" r="3" fill="{B}" stroke="#fff" stroke-width="1"/>')
HX={1:98,2:103,3:92,4:114,5:0,6:0,7:0,8:0}
L(1,108,'Cooling',['complete small','fridge on top,','not selected'],px(14),py(-90))
L(2,193,'Air ports',['with a fan; inside','4 °C (39 °F), to be','confirmed'],px(66),py(35))
L(3,284,'24 cans',['on 9 ramps, roll','down by gravity'],px(52),py(340))
L(4,360,'Clear door',['opened by hand','to refill'],px(18),py(545))
RX=px(405)+18
def Rr(n,y,head,lines,tx,ty):
    a(f'<path d="M{RX:.1f} {y:.1f}L{tx:.1f} {ty:.1f}" stroke="{B}" stroke-width="1.5"/><circle cx="{tx:.1f}" cy="{ty:.1f}" r="3" fill="{B}" stroke="#fff" stroke-width="1"/>')
    N(RX,y,n); T(RX+18,y+5,head,15,w=600)
    for i,s in enumerate(lines): T(RX+18,y+23+17*i,s,14)
Rr(5,272,'Can sensor',['no can waiting:','fridge empty,','orders wait'],px(247),py(835))
Rr(6,368,'Flap',['pushed open','by the can'],px(262),py(935))
Rr(7,448,'Lift cart',['takes the can','up to the train'],px(400),py(900))
bx,by=px(205),py(947)
a(f'<path d="M{RX:.1f} 531H{bx:.1f}V{by:.1f}" fill="none" stroke="{B}" stroke-width="1.5"/><circle cx="{bx:.1f}" cy="{by:.1f}" r="3" fill="{B}" stroke="#fff" stroke-width="1"/>')
N(RX,531,8); T(RX+18,536,'Barrel',15,w=600); T(RX+18,554,'one pocket, one'); T(RX+18,571,'can per cycle')
# ---- four frames
FX,FW,FH=447,269,181; mm=(131,806,281,188.4)
cap=[('Ready','Barrel holds the cans back.','Door closed, lift cart at the outlet.'),
     ('Load','Barrel turns back a quarter turn.','One can drops into the pocket.'),
     ('Release','Barrel turns forward again.','The can rolls through the flap.'),
     ('Confirm','Sensor sees the can: lift may rise.','No can seen: order held, no second can.')]
T(FX,78,'One Can per Cycle',16,w=600); T(1000,78,'enlarged from parts 6, 7 and 8',14,'end',c=G)
def arc(a0,a1,rad=50):
    p=lambda t:(BX+rad*math.cos(math.radians(t)),BY+rad*math.sin(math.radians(t)))
    (x0,y0),(x1,y1)=p(a0),p(a1)
    return f'<path d="M{x0:.1f} {y0:.1f}A{rad} {rad} 0 0 {1 if a1>a0 else 0} {x1:.1f} {y1:.1f}" fill="none" stroke="{B}" stroke-width="4.5" marker-end="url(#b22)"/>'
C1=[(186,844.8),(119.4,837.5)]; H=lambda x,y:can(x,y,True)
fr=[scene([C1[1]],0,flap(14.5))+H(*C1[0]),
    scene([(171,840.5),(105,836.4)],-95,flap(14.5))+H(206,897)+arc(100,190),
    scene(C1,0,flap(75.6))+H(275,919.4)+arc(190,100)+f'<path d="M318 921H352" stroke="{B}" stroke-width="4.5" marker-end="url(#b22)"/>',
    scene(C1,0,flap(14.5))+H(351,926)+f'<path d="M351 886V822" stroke="{B}" stroke-width="5" marker-end="url(#b22)"/>']
for i in range(4):
    x=FX+(i%2)*(FW+14); y=88+(i//2)*239
    a(f'<svg x="{x}" y="{y}" width="{FW}" height="{FH}" viewBox="{mm[0]} {mm[1]} {mm[2]} {mm[3]}">{fr[i]}</svg><rect x="{x}" y="{y}" width="{FW}" height="{FH}" fill="none" stroke="#b9bbc2" stroke-width="1.2"/>')
    h,p,q=cap[i]; yy=y+FH+18
    a(f'<text x="{x}" y="{yy}" font-size="14.5"><tspan font-weight="600" fill="{B}">{"ABCD"[i]}  {h}.</tspan> {p}</text>'); T(x,yy+18,q,14.5)
# ---- boxes
def box(x,w,head,bul,col=G):
    a(f'<rect x="{x}" y="582" width="{w}" height="132" rx="4" fill="#f6f6f9" stroke="{col}" stroke-width="{2 if col==B else 1.4}"/>'); T(x+12,603,head,16,w=600)
    y=627
    for b,s,c in bul:
        a(f'<circle cx="{x+15}" cy="{y-5}" r="2.8" fill="{c}"/>'); a(f'<text x="{x+24}" y="{y}" font-size="15"><tspan font-weight="600">{b}</tspan> {s}</text>'); y+=22
W=324
box(1,W,'What Stops It (Proposed)',[('Door open or no cart:','barrel cannot turn',B),('E-stop at A:','motor off, brake holds barrel',B),('Fridge stays on (120 V)','after every stop:',R),('unplug it before reaching in','','none')])
box(338,W,'State Today',[('On paper only:','not constructed or tested',B),('Computer model:','29 of 30 checks passed',B),('Failed check:','full stack can turn the motor',R),('Purchased:','controls and hardware, $155',B)])
box(675,W,'Still Open',[('Too wide:','box 285 mm (11.2 in), space approx.',R),('248 mm (9.8 in), to be measured','','none'),('Not selected:','small fridge, gear and brake',B),('Who refills,','and how cans are counted',B)],B)
a('</svg></section>')
s='\n'.join(o).replace('<path d="M11.5 112.0" />','')
import re; s=re.sub(r'<path d="M11\.5 [\d.]+" />\n?','',s)
s=s.replace('<tspan font-weight="600">unplug it before reaching in</tspan>','unplug it before reaching in').replace('<tspan font-weight="600">248 mm (9.8 in), to be measured</tspan>','248 mm (9.8 in), to be measured')
for f in ('chapters/22-fridge.html','new-pages/22-fridge.html'): io.open(D+f,'w',encoding='utf-8',newline='\n').write(s+'\n')
