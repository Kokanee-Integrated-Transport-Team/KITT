"""plan picture, to scale, from the same track calculation as the widths (sweep2.py). Seen from above, window side up. Writes the svg, Edge turns it into the png."""
import subprocess,os,tempfile,shutil
from sweep2 import variant
INK,GREY,BLUE,LATER,RED,WALL='#2f3034','#6c6d6f','#0000dd','#2f7d4f','#c8102e','#5a5c61'
K=.27; W,H=1700,1130
class A:
    def __init__(s,x0): s.o=[]; s.x0=x0; s.y0=650
    def X(s,x): return s.x0+(x+2250)*K
    def Y(s,y): return s.y0-y*K
    def rect(s,x0,y0,x1,y1,fill,ex=''): s.o.append(f'<rect x="{s.X(x0):.1f}" y="{s.Y(y1):.1f}" width="{(x1-x0)*K:.1f}" height="{(y1-y0)*K:.1f}" fill="{fill}" {ex}/>')
    def line(s,P,col,w,ex=''): s.o.append('<path d="M'+'L'.join(f'{s.X(x):.1f} {s.Y(y):.1f}' for x,y in P)+f'" fill="none" stroke="{col}" stroke-width="{w}" {ex}/>')
    def text(s,x,y,t,size=17,col=INK,an='start',ex='',lh=1.25):
        T=t.split('\n'); s.o.append(f'<text x="{s.X(x):.1f}" y="{s.Y(y):.1f}" font-size="{size}" fill="{col}" text-anchor="{an}" {ex}>'+''.join(f'<tspan x="{s.X(x):.1f}" dy="{0 if i==0 else size*lh:.1f}">{l}</tspan>' for i,l in enumerate(T))+'</text>')
def draw(x0,title,tr,east,west,size,note,toe,label_y,dim=None):
    a=A(x0); p1,p2=tr; D=-p1.depth
    a.text(-2250,2130,title,27,INK,ex='font-weight="700"')
    a.rect(-2250,58,457,1990,'#eef2fb'); a.rect(457,-1500,560,1990,WALL)
    a.rect(-457,-59,-west,59,WALL); a.rect(east,-59,457,59,WALL)
    a.rect(-1371,-22,-457,22,'#b9d6e8','stroke="#7fa6bd"'); a.text(-914,-105,'glass',15,GREY,'middle')
    a.line([(-2250,0),(-1371,0)],GREY,1.5,'stroke-dasharray="6 6"'); a.text(-1810,-105,'door',15,GREY,'middle')
    a.rect(-west,-59,east,59,RED,'fill-opacity=".22" stroke="%s" stroke-width="2.5"'%RED)
    a.line([(0,-toe),(0,-1500)],LATER,6,'stroke-dasharray="15 8"')
    P=[(0,1990)]+[(-q[1],-q[0]) for q in p1.p if q[0]>-1000][::12]; P=[q for q in P if q[0]>-2250 and not(q[0]<-p1.xc)]+[(-p1.xc,D),(-2250,D)]
    a.line(P,BLUE,6.5,'stroke-linejoin="round"')
    a.line([(-330,label_y),(-15,-toe)],INK,1.5); a.o.append(f'<circle cx="{a.X(0):.1f}" cy="{a.Y(-toe):.1f}" r="8.5" fill="#fff" stroke="{INK}" stroke-width="3"/>'); a.text(-350,label_y-20,'the track splits here',18,INK,'end')
    for q in (-west,east): a.line([(q,59),(q,235)],RED,1.5)
    a.line([(-west,190),(east,190)],RED,2.5,'marker-start="url(#m)" marker-end="url(#m)"')
    a.text(-west-45,250,'opening\n'+size,23,RED,'end','font-weight="700"')
    a.rect(-390,1725,-220,1895,'#fff',f'stroke="{INK}" stroke-width="1.5"'); a.text(-305,1785,'B',19,INK,'middle'); a.text(-430,1785,'beer is unloaded at B',17,INK,'end')
    a.text(-2200,1860,'Wellness room',22); a.text(-2200,-1450,'Lounge and pool table',19)
    a.text(-2200,D+45,'back to loading',17,BLUE); a.text(-55,-1330,'to the kitchen\n(second phase)',17,LATER,'end')
    a.o.append(f'<text transform="translate({a.X(508)+5:.1f} {a.Y(1050):.1f}) rotate(-90)" font-size="16" fill="#fff" text-anchor="middle">east wall</text>')
    a.text(-2250,-1640,note,20,INK,lh=1.4)
    if dim: a.line([(-2250,-518),(-1050,-518)],GREY,2,'stroke-dasharray="3 6"'); a.line([(-1300,-518),(-1300,D+15)],GREY,2.2,'marker-end="url(#g)"'); a.text(-1340,-650,'moved 0.55 m (22 in)',17,INK,'end')
    else: a.line([(-2200,-1150),(-1700,-1150)],INK,4); a.text(-1950,-1110,'0.5 m (20 in)',15,INK,'middle')
    return ''.join(a.o)
b=draw(50,'Today: two tracks go through the wall',variant('2tracks',-538,1007),100,350,'450 mm (18 in)','The track splits inside the room. One track runs straight on, the other\nis already curving away, so the opening has to cover both.',-538,690)
b+=draw(890,'Proposed: one track goes through the wall',variant('2tracks',100,900),100,100,'200 mm (8 in)','The track splits outside the room, so the opening only has to fit one train.\nThe track outside moves 0.55 m (22 in) further from the wall.',100,-330,1)
mk=lambda i,c,o:f'<marker id="{i}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="{o}"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>'
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H+80}" viewBox="0 0 {W} {H+80}" font-family="D-DIN,Bahnschrift,\'Segoe UI\',sans-serif"><defs>{mk("m",RED,"auto-start-reverse")}{mk("g",GREY,"auto")}</defs><rect width="100%" height="100%" fill="#fff"/>{b}<text x="{W/2}" y="{H+66}" text-anchor="middle" font-size="16" fill="{GREY}">Seen from above, to scale. Blue: track of the first phase. Green, dashed: track of the second phase. Room sizes are read from the plans, not measured.</text></svg>'
open('hatch-2-today-and-proposed.svg','w',encoding='utf-8').write(svg)
E='C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'; t=tempfile.mkdtemp(prefix='kitt-pic-'); d=os.getcwd().replace('\\','/')
subprocess.run([E,'--headless=new','--user-data-dir='+t,'--no-first-run','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1.4',f'--window-size={W},{H+80}',f'--screenshot={d}/hatch-2-today-and-proposed.png',f'file:///{d}/hatch-2-today-and-proposed.svg'],capture_output=True,timeout=60); shutil.rmtree(t,ignore_errors=True); print(os.path.getsize('hatch-2-today-and-proposed.png'))
