"""Draws 23-elev-load.html, one wide page on the loading lift.   Run: python -I 23-elev-load_draw.py
Sizes in mm: roll-off floor, ramp, can and car from make_unloading_test.py (PR 189); base 190 x 110 x 60 from bottom_frame; track 193 and
elevator face 248 from the wall from issue 173. Heights between the two cut views are left out. Motor position, fridge and switch heights are schematic.
Seconds: report page Loading and Unloading Cycle Times (2 + 20 + 8 + 15); 30 s from D-794."""
import io,math,os
D=os.path.dirname(os.path.abspath(__file__))
INK,GR,BLUE,RED,ORG,LG,MG='#2f3034','#6c6d6f','#0000dd','#c8102e','#1a7f37','#f6f6f9','#d9dade'
F="D-DIN,Bahnschrift,'Segoe UI',sans-serif"
o=[]
def T(x,y,s,fs=15,b=0,c=INK,a='start',halo=0): o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs}" font-weight="{600 if b else 400}" fill="{c}" text-anchor="{a}"'+(' stroke="#fff" stroke-width="4" stroke-linejoin="round" paint-order="stroke"' if halo else '')+f'>{s}</text>')
def R(x,y,w,h,f='#fff',s=GR,sw=1.5,rx=0,x2=''): o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{f}" stroke="{s}" stroke-width="{sw}" {x2}/>')
def L(d,c=GR,w=1.5,x='',f='none'): o.append(f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" {x}/>')
def C(x,y,r,f,s,w=2,x2=''): o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" stroke="{s}" stroke-width="{w}" {x2}/>')
def N(x,y,n): C(x,y,12,BLUE,'#fff',1.5); T(x,y+5.6,str(n),16,1,'#fff','middle')
def lead(x1,y1,x2,y2,c=GR): L(f'M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}',c,1.2); C(x2,y2,2.6,c,c,0)
K=0.98; X=lambda mm:18+K*mm; FL,RL=548,196; B=lambda mm:FL-K*mm; U=lambda mm:RL-K*mm      # B: mm above floor; U: mm above rail
T(0,24,'LOADING LIFT AT A (ELEV-LOAD-01)',26,0,GR)
T(0,49,'Raises one can from the fridge to the beer train. The lift is reported constructed; brake and train interlock are on paper.',17)
T(0,76,'Cutaway, Seen Along the Track',17,1); R(262,64,13,13,'#e5f3e8',ORG,2,0,'stroke-dasharray="4 2"'); T(281,76,'green, dashed: required, not fitted yet',15,1,ORG)
# wall, floor
L(f'M{X(0):.1f} 90V350M{X(0):.1f} 372V{FL}',GR,5); L(f'M{X(0)-2.5:.1f} {FL+2}H{X(358)+8:.1f}',GR,4)
# shaft
S0,S1=X(248),X(358)
R(S0,90,S1-S0,260,LG,'none',0); R(S0,372,S1-S0,FL-372,LG,'none',0)
L(f'M{S1:.1f} 90V350M{S0:.1f} {U(6):.1f}V350M{S0:.1f} 90V{U(95):.1f}',GR,3)
L(f'M{S1:.1f} 372V{FL}M{S0:.1f} 372V{B(170):.1f}M{S0:.1f} {B(70):.1f}V{FL}',GR,3)
cx=(S0+S1)/2
L(f'M{cx-5:.1f} 90V350M{cx+5:.1f} 90V350M{cx-5:.1f} 372V{B(58):.1f}M{cx+5:.1f} 372V{B(58):.1f}','#a4a6ac',2)
for y in (350,372): L(f'M{S0-14:.1f} {y}l20 -5l14 10l20 -10l14 10l20 -10l14 10l18 -5',GR,1.3)
# track, shelf, car, can on car
tx=X(193)
R(X(2),U(-4),X(236)-X(2),9,MG,GR,1.2); L(f'M{X(2):.1f} {U(-60):.1f}L{X(70):.1f} {U(-14):.1f}',GR,3)
for s in (-1,1): R(tx+s*8.8*K-1.6,U(0),3.2,4,RED,RED,.5); C(tx+s*8.8*K,U(5),4,GR,GR,0)
R(tx-18*K,U(13),36*K,6,GR,GR,.5); L(f'M{tx-15*K:.1f} {U(13):.1f}v-7l9 7zM{tx+15*K:.1f} {U(13):.1f}v-7l-9 7z',GR,.5,'',GR)
C(tx,U(47),33*K,'#f6b73c','#9a6206',1.8); T(tx,U(47)+5,'can',15,1,INK,'middle')
R(X(153),U(57),4*K,20*K,'#c9cbd1','#6c6d6f',.8); L(f'M{X(153):.1f} {U(47):.1f}H{X(140):.1f}V{U(-3):.1f}',GR,2.5)
# ramp and tipped cart floor
L(f'M{X(214.5):.1f} {U(19):.1f}L{X(248):.1f} {U(23.7):.1f}V{U(8):.1f}z',GR,1.2,'',MG)
hx,hz=X(252.6),U(22.3); a=math.radians(8); r=94*K; ex,ez=hx+r*math.cos(a),hz-r*math.sin(a)
L(f'M{hx:.1f} {hz:.1f}L{ex:.1f} {ez:.1f}',INK,5); L(f'M{hx:.1f} {hz:.1f}h{r:.1f}',GR,1.2,'stroke-dasharray="4 4"')
m=.52; gx,gz=hx+r*m*math.cos(a)-35.5*K*math.sin(a),hz-r*m*math.sin(a)-35.5*K*math.cos(a)
C(gx,gz,33*K,'#fef4e2','#b9770a',1.6,'stroke-dasharray="6 5"')
L(f'M{gx-6:.1f} {gz-8:.1f}Q{(gx+tx)/2:.1f} {gz-24:.1f} {tx+20:.1f} {U(47)-12:.1f}',BLUE,3,'marker-end="url(#b23)"')
# lower cart, can, foam, base
zc=92; R(S0+5,B(zc),S1-S0-10,5,INK,INK,0); C(cx+4,B(zc+34),33*K,'#f6b73c','#9a6206',1.8); T(cx+4,B(zc+34)+5,'can',15,1,INK,'middle')
R(S0+8,B(74),S1-S0-16,13*K,'#c9cbd1','#6c6d6f',.8)
R(S0,B(60),S1-S0,60*K,'#fff',GR,2); R(S0+22,B(56),50,38,MG,GR,1.3,3); T(S0+47,B(56)+24,'motor',14,1,INK,'middle')
R(S0+75,B(54),12,34,'#e5f3e8',ORG,2,0,'stroke-dasharray="4 2"'); 
# lift arrow
L(f'M{cx-18:.1f} 344V268',BLUE,4,'marker-end="url(#b23)"'); L(f'M{cx+18:.1f} 264V338',BLUE,4,'marker-end="url(#b23)"')
# fridge, schematic
L(f'M{X(5):.1f} 372V{FL}M{X(236):.1f} 372V{B(170):.1f}M{X(236):.1f} {B(100):.1f}V{FL}M{X(236):.1f} {B(100):.1f}L{S0+6:.1f} {B(95):.1f}',GR,1.8)
L(f'M{X(5):.1f} 372H{X(236):.1f}',GR,1.3,'stroke-dasharray="5 4"')
T(X(150),B(50),'fridge',17,1,GR,'middle')
C(X(176),B(142),33*K,'#fef4e2','#b9770a',1.6,'stroke-dasharray="6 5"'); L(f'M{X(212):.1f} {B(137):.1f}L{S0+10:.1f} {B(131):.1f}',BLUE,3,'marker-end="url(#b23)"')
# height dimension
dx=X(48); L(f'M{dx:.1f} {RL+14}V350M{dx:.1f} 372V{FL-2}',GR,1.3,'marker-start="url(#d23)" marker-end="none"'); L(f'M{dx:.1f} 500V{FL-1}',GR,1.3,'marker-end="url(#d23)"')
T(dx+9,278,'approx. 2.3 m (7 ft 6 in),',15); T(dx+9,296,'rail to floor',15)
# switches and labels right
lx=S1+22
def sw(y,c,f): R(S1-7,y-6,12,12,f,c,2,0,'stroke-dasharray="4 2"' if c==ORG else '')
sw(112,INK,'#fff'); sw(RL+66,ORG,'#e5f3e8'); sw(B(zc-3),INK,'#fff')
def lab(y,ty,t1,t2=None,c=INK,px=S1+6):
    lead(lx-3,ty-5,px,y,c); T(lx+2,ty,t1,15,1,c)
    if t2: T(lx+2,ty+18,t2,14,0,INK)
lab(112,106,'top switch')
lab(ez+1,ez+22,'cart floor tips','at the top',px=ex-2)
lab(RL+66,RL+70,'train path switch','below the train',ORG)
lab(330,326,'closed shaft','belt-driven cart',px=S1)
lab(B(zc+44),396,'can sensor on cart',px=cx+4+31*K)
lab(B(zc-3),432,'bottom switch')
lab(B(67),463,'foam pad',px=S1-10)
lab(B(37),494,'brake','holds without power',ORG,px=S0+82)
T(0,565,'Can, car, track and shaft to scale; fridge, motor and switches schematic.',14,0,GR)
T(X(76),U(70),'foam stop',15,1); lead(X(140),U(66),X(153),U(56))
T(X(8),U(18),'beer car, end view',15,1,halo=1)
lead(X(133),U(13),X(174),U(12))
N(X(222),B(166),1); N(X(166),U(-30),2); N(cx-38,304,3); N(X(232),U(98),4); N(cx+38,304,5)
T(X(182),U(-36),'track off',15,1,RED)
# right column
cx0=560
T(cx0,76,'One Cycle',17,1); T(1000,76,'seconds: allowances, not measured',14,0,GR,'end')
rows=[('Fridge drops one can onto the cart','before the train arrives','',GR),('Car at its mark, track switched off','tag reader and light beams confirm the car','2 s',INK),
('Cart rises to the train','approximately 2.2 m (7 ft 3 in)','20 s',INK),('Cart floor tips, the can rolls onto the car','a sensor confirms the can on the car','8 s',INK),('Cart returns to the bottom','then track on, and the train leaves','15 s',INK)]
y=102
for i,(a1,b1,s,c) in enumerate(rows):
    if i: L(f'M{cx0} {y-19}H1000',MG,1)
    N(cx0+12,y+5,i+1); T(cx0+34,y,a1,17,1); T(cx0+34,y+19,b1,15,0,GR); T(1000,y+8,s,20,1,BLUE,'end'); y+=45
def bar(y,parts,tot,tc):
    x=cx0; k=8.2
    for v,f in zip(parts,('#fff','#8f95a8',BLUE,'#f0871a')):
        R(x,y,v*k-1.5,24,f,INK if f=='#fff' else f,1.2); T(x+v*k/2-.7,y+17.5,str(v),15,1,INK if f in('#fff','#f0871a') else '#fff','middle'); x+=v*k
    T(x+8,y+18.5,tot,20,1,tc)
T(cx0,342,'How Long the Train Stands',17,1)
bar(351,(2,20,8,15),'45 s',INK); T(cx0,393,'As designed: the cart starts at the bottom',15)
bar(405,(2,5,8,15),'30 s',INK); T(cx0,447,'Assumed in the simulations: cart and can wait just below',15); T(cx0,465,'the track. Needs one more switch and owner approval.',15)
T(cx0,494,'Train and Lift Wait for Each Other',17,1)
def bl(x,y,b,t,t2=None,c=INK):
    C(x+3,y-5,3,BLUE,BLUE,0); o.append(f'<text x="{x+13}" y="{y}" font-size="15" fill="{INK}"><tspan font-weight="600" fill="{c}">{b}</tspan> {t}</text>')
    if t2: T(x+13,y+17,t2,15)
bl(cx0,515,'Cart stays below the train','until car and track are confirmed')
bl(cx0,535,'Track stays off','until the cart is back at the bottom')
bl(cx0,555,'By switches and wiring,','not by software alone; on paper today')
def box(x,w,t,c,items):
    R(x,575,w,138,LG,c,1.8,5); T(x+13,596,t,17,1); yy=622
    for it in items: bl(x+13,yy,*it); yy+=23
box(1,322,'What Stops It (Proposed)',GR,[('Power fails:','spring-applied brake grips'),('Hand in the shaft:','open guard cuts the motor'),('E-stop at A:','lift, fridge and track off'),('After any stop:','operator must reset')])
box(333,330,'State Today',GR,[('Constructed:','reported working by its designer'),('No brake:','power loss drops can 2.2 m (7 ft 3 in)'),('On paper:','brake and train interlock'),('Motor stays off','until the e-stop is tested')])
box(673,326,'Still Open',BLUE,[('Brake:','not selected'),('On site:','rail height, gap to the second track'),('Catch','for a can that falls at the transfer'),('Seconds:','to be timed with a full can')])
defs=f'<defs><marker id="b23" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4.4" markerHeight="4.4" orient="auto"><path d="M0 0L10 5L0 10z" fill="{BLUE}"/></marker><marker id="d23" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 2L10 5L0 8z" fill="{GR}"/></marker></defs>'
H=(f'<section class="wide" style="height:7.15in"><svg viewBox="0 0 1000 715" style="display:block;width:10in;height:7.15in" xmlns="http://www.w3.org/2000/svg" font-family="{F}" fill="{INK}"><title>LOADING LIFT AT A (ELEV-LOAD-01)</title>{defs}<rect width="1000" height="715" fill="#fff"/>\n'+'\n'.join(o)+'\n</svg></section>\n')
for p in ('23-elev-load.html','../chapters/23-elev-load.html'): io.open(os.path.join(D,p),'w',encoding='utf-8',newline='\n').write(H)
