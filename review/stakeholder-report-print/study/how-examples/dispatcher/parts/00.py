"""Draws the six dispatcher pages to 73-dispatcher.html. All example values come from worked.json (worked.py)."""
import sys, json, math, html, io
HERE='C:/Users/Matthew/Ron/out-2026-12-24/how-examples/dispatcher/'; sys.path.insert(0,HERE)
import geo
T=json.load(open('C:/Users/Matthew/Ron/KITT-dispatcher/tests/data/planned-full-size/track.json')); D=json.load(open(HERE+'worked.json')); E=D['searches'][-1]
LEN,END=T['len'],T['ends']; M=36.1; MM=1000/M
C={'BEER-01':'#1e2f6b','BEER-02':'#2f6fe0','FREIGHT-01':'#1f7a45','PASS-01':'#a0672b'}; INK='#2f3034'; GR='#6c6d6f'; LT='#d9dade'; RED='#c8102e'
NO={'WT':1,'WE':2,'NW':3,'S1':4,'ARRS':5,'SM':6,'SS':7,'UT':8,'NM':9,'NS':10,'N1':11,'WW':12,'WQ':13,'N2':14,'WC':15,'WB':16}
NAME={'WT':'Loading lift, A','WE':'Wellness room, B','NW':'Kitchen, east side','S1':'Kitchen, south side','ARRS':'Arrival curve','SM':'South main track, D','SS':'South siding','UT':'West curve','NM':'North main track','NS':'North siding','N1':'Lounge','WW':'West of the fridge','WQ':'Fridge bypass','N2':'Lounge loop','WC':'Beside the wye, C','WB':'Siding at C'}
CONN={'WX':'a','E1':'b','CM':'c','E2':'d','WLOW':'e','WJ':'f','WTOP':'g','WYE':'h','NB':'i','NA':'j','L1':'k','L2':'l','WA':'m'}
def tx(x,y,s,sz=12.5,a='start',w=400,f=INK,extra=''): return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{sz}" text-anchor="{a}" font-weight="{w}" fill="{f}" {extra}>{s}</text>'
def rc(x,y,w,h,f='#fff',s='none',sw=1,extra=''): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w,0):.1f}" height="{max(h,0):.1f}" fill="{f}" stroke="{s}" stroke-width="{sw}" {extra}/>'
def ln(x1,y1,x2,y2,s=GR,w=1,extra=''): return f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{s}" stroke-width="{w}" fill="none" {extra}/>'
def pl(p,s=INK,w=2,extra=''): return '<path d="M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in p)+f'" stroke="{s}" stroke-width="{w}" fill="none" stroke-linejoin="round" {extra}/>'
def arrow(x1,y1,x2,y2,s=INK,w=1.4):
    a=math.atan2(y2-y1,x2-x1); q=[(x2-7*math.cos(a+k),y2-7*math.sin(a+k)) for k in (.4,-.4)]
    return ln(x1,y1,x2-4*math.cos(a),y2-4*math.sin(a),s,w)+f'<path d="M{x2:.1f} {y2:.1f}L{q[0][0]:.1f} {q[0][1]:.1f}L{q[1][0]:.1f} {q[1][1]:.1f}Z" fill="{s}"/>'
def dim(x1,x2,y,s,sz=12,up=1): return ln(x1,y,x2,y,GR,.9)+ln(x1,y-4,x1,y+4,GR,.9)+ln(x2,y-4,x2,y+4,GR,.9)+tx((x1+x2)/2,y-4 if up else y+13,s,sz,'middle')
def svg(w,h,b,label): return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" style="display:block" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label}" font-family="D-DIN,Bahnschrift,\'Segoe UI\',sans-serif">{b}</svg>'
def table(head,rows,cls='',w=None):
    cg='<colgroup>'+''.join(f'<col style="width:{x}">' for x in w)+'</colgroup>' if w else ''
    return f'<table class="{cls}">{cg}<tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</table>'
CSS='''<style>.dk{display:block!important;width:10in;height:7.15in!important;font-size:12.5px;line-height:1.27}.dk h1{font-size:24px;margin:0 0 3px}.dk .ld{font-size:14.5px;font-weight:600;margin:0 0 7px;line-height:1.25}.dk h2{font-size:13.5px;margin:0 0 2px;font-weight:600}.dk .r{display:flex;gap:20px}.dk table{font-size:12.2px;margin:0;line-height:1.22}.dk th,.dk td{padding:2.4px 7px 2.4px 0}.dk .n td:nth-child(n+3),.dk .n th:nth-child(n+3){text-align:right}.dk ul,.dk ol{margin:0;padding-left:16px}.dk li{margin:1.5px 0}.dk .st{color:#6c6d6f;font-size:12px;margin:5px 0 0}.dk b{font-weight:600}</style>'''
pages=[]
def page(title,lead,body,first=False): pages.append(f'<section class="wide dk" style="height:7.15in">{CSS if first else ""}<h1>{title}</h1><p class="ld">{lead}</p>{body}</section>')
m=lambda u,n=2: f'{u/M:.{n}f}'

