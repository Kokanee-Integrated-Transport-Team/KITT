import math
"""Page kit for the loading lift pages: 960 x 686 px per page (10 x 7.15 in), SVG drawing plus HTML tables. 1 unit = 1 px, smallest text 12."""
import re
INK, GR, LG, BG, BL, RD, GN, AM, AMD = '#2f3034', '#6c6d6f', '#d9dade', '#f3f4f7', '#0000dd', '#c8102e', '#1a7f37', '#f6b73c', '#9a6206'
CSS = '''<style>
.ll{height:7.15in!important;align-items:flex-start!important}.ll .pg0{width:960px;height:686px;position:relative;font:12.5px/1.27 D-DIN,Bahnschrift,"Segoe UI",sans-serif;color:#2f3034;display:flex;flex-direction:column}
.ll h1{font-size:22px;line-height:1.05;margin:0 0 4px;font-weight:400;color:#6c6d6f;text-transform:uppercase}.ll .ld{font-size:14px;line-height:1.28;font-weight:600;margin:0 0 6px}
.ll h2{font-size:13.5px;font-weight:600;margin:0 0 2px;line-height:1.15}.ll h2 span{font-weight:400;color:#6c6d6f}
.ll table{border-collapse:collapse;width:100%;margin:0;font-size:12.2px;line-height:1.2}.ll td,.ll th{padding:2px 7px 2px 0;border-top:1px solid #d9dade;vertical-align:top;text-align:left}.ll th{color:#6c6d6f;font-weight:600;border-top:0;border-bottom:1.2px solid #6c6d6f;vertical-align:bottom}
.ll .n{text-align:right;white-space:nowrap;padding-right:12px}.ll td.k{font-weight:600}.ll tr.g td{font-weight:600;color:#6c6d6f;border-top:1.2px solid #6c6d6f;padding-top:4px}
.ll ul{margin:0;padding:0 0 0 13px}.ll li{margin:0 0 2px}.ll .row{display:flex;gap:20px}.ll .ft{position:absolute;left:0;right:0;bottom:0;font-size:12px;color:#6c6d6f;line-height:1.2}
.ll b{font-weight:600}.ll .bl{color:#0000dd}.ll .rd{color:#c8102e}.ll .gn{color:#1a7f37}.ll svg{display:block;flex:none}
</style>'''
class S:
    """one SVG drawing"""
    def __init__(s, w, h): s.w, s.h, s.o = w, h, []
    def add(s, x): s.o.append(x)
    def t(s, x, y, txt, z=12.5, c=INK, w=400, a='start', halo=1, rot=0):
        assert z >= 12, txt
        txt = ''.join(f'<tspan font-weight="600">{p}</tspan>' if i % 2 else p for i, p in enumerate(txt.split('**')))
        s.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" font-weight="{w}" fill="{c}" text-anchor="{a}"' + (' stroke="#fff" stroke-width="3.2" stroke-linejoin="round" paint-order="stroke"' if halo else '') + (f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot else '') + f'>{txt}</text>')
    def tt(s, x, y, lines, z=12.5, c=INK, a='start', dy=14.5, head=1, hc=None):
        for i, l in enumerate(lines): s.t(x, y + i*dy, l, z, (hc or c) if i == 0 and head else c, 600 if i == 0 and head else 400, a)
    def r(s, x, y, w, h, f='#fff', st='none', sw=1.2, rx=0, dash=''): s.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{f}" stroke="{st}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
    def p(s, d, st=GR, sw=1.2, f='none', dash='', ex=''): s.add(f'<path d="{d}" fill="{f}" stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + f' {ex}/>')
    def l(s, x1, y1, x2, y2, st=GR, sw=1.2, dash='', ex=''): s.p(f'M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}', st, sw, dash=dash, ex=ex)
    def c(s, x, y, r, f='#fff', st=GR, sw=1.2, dash=''): s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" stroke="{st}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
    def lead(s, x1, y1, x2, y2, c=GR): s.l(x1, y1, x2, y2, c, .9); s.c(x2, y2, 2, c, c, 0)
    def ar(s, x1, y1, x2, y2, c=BL, sw=1.4, both=0): s.l(x1, y1, x2, y2, c, sw, ex=f'marker-end="url(#m{c[1:]})"' + (f' marker-start="url(#m{c[1:]})"' if both else ''))
    def dim(s, x1, y1, x2, y2, txt, tx=None, ty=None, a='middle', c=INK, z=12.5):
        s.ar(x1, y1, x2, y2, c, .9, 1); s.t((x1 + x2)/2 if tx is None else tx, (y1 + y2)/2 - 4 if ty is None else ty, txt, z, c, 400, a)
    def html(s):
        cs = sorted(set(re.findall(r'url\(#m(\w{6})\)', ''.join(s.o))))
        d = ''.join(f'<marker id="m{c}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0 1.2L10 5L0 8.8z" fill="#{c}"/></marker>' for c in cs)
        return f'<svg width="{s.w}" height="{s.h}" viewBox="0 0 {s.w} {s.h}" xmlns="http://www.w3.org/2000/svg" font-family="D-DIN,Bahnschrift,\'Segoe UI\',sans-serif"><defs>{d}<pattern id="ha" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0V5" stroke="#6c6d6f" stroke-width=".9"/></pattern></defs>' + '\n'.join(s.o) + '</svg>'
def table(heads, rows, widths=None, num=()):
    h = '<table>' + ('<colgroup>' + ''.join(f'<col style="width:{w}px">' if w else '<col>' for w in widths) + '</colgroup>' if widths else '')
    if heads: h += '<tr>' + ''.join(f'<th{" class=n" if i in num else ""}>{x}</th>' for i, x in enumerate(heads)) + '</tr>'
    for r in rows:
        if isinstance(r, str): h += f'<tr class="g"><td colspan="{len(rows[-1]) if not heads else len(heads)}">{r}</td></tr>'; continue
        h += '<tr>' + ''.join(f'<td class="{"n" if i in num else ""}{" k" if i == 0 else ""}">{x}</td>' for i, x in enumerate(r)) + '</tr>'
    return h + '</table>'
ul = lambda items: '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
def page(title, lead, body, foot=''): return f'<section class="wide ll"><div class="pg0"><h1>{title}</h1><p class="ld">{lead}</p>{body}<div class="ft">{foot}</div></div></section>\n'

import json as _j, os as _o
N = _j.load(open(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'nums.json')))
STEEL, PLAS, ORA, BLU, DK = '#a9adb5', '#d8dade', '#e9b36a', '#8fb2dc', '#3a3d43'
def pageA(title, lead, body, foot): return page(title, lead, body, f'<b class="bl">Details on the next page.</b> {foot}')
def pageB(title, lead, body, foot): return page(title.rstrip('?') + ', in detail', lead, body, f'<b class="bl">Goes with the page before.</b> {foot}')
def sty(html, **k): return f'<div style="{";".join(a.replace("_", "-") + ":" + str(b) for a, b in k.items())}">{html}</div>'
def abs_(x, y, w, html): return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px">{html}</div>'
class M:
    """maps mm (x from the track centre, z above the rail) to px, draws the parts of the unloader and the cart"""
    def __init__(m, s, x0, z0, k): m.s, m.x0, m.z0, m.k = s, x0, z0, k
    def X(m, x): return m.x0 + x*m.k
    def Z(m, z): return m.z0 - z*m.k
    def pl(m, pts, f, st=INK, sw=1.2, dash='', ex=''): m.s.p('M' + 'L'.join(f'{m.X(x):.1f} {m.Z(z):.1f}' for x, z in pts) + 'Z', st, sw, f, dash, ex)
    def bx(m, x0, x1, z0, z1, f, st=INK, sw=1.2, rx=0, dash=''): m.s.r(m.X(x0), m.Z(z1), (x1-x0)*m.k, (z1-z0)*m.k, f, st, sw, rx, dash)
    def can(m, x, z, f=AM, st=AMD, dash='', sw=1.6): m.s.c(m.X(x), m.Z(z), 33.1*m.k, f, st, sw, dash)
    def shelf(m, x0, x1, t=8): m.bx(x0, x1, -4-t, -4, '#efe4cc', '#a08a5b', 1)
    def car(m, dx=0):
        m.bx(-13+dx, 13+dx, -4, -1.6, '#d9dade', GR, .8)
        for a in (-1, 1):
            m.bx(a*8.75-.7+dx, a*8.75+.7+dx, -1.6, 0, INK, 'none'); m.bx(a*8.2-1.2+dx, a*8.2+1.2+dx, 0, 10, STEEL, GR, .8)
        m.pl([(-18+dx, 10), (18+dx, 10), (18+dx, 16.5), (14.75+dx, 16.5), (14.75+dx, 13), (-14.75+dx, 13), (-14.75+dx, 16.5), (-18+dx, 16.5)], '#e6e7ea')
        for a in (-1, 1): m.pl([(a*7+dx, 13), (a*14.35+dx, 13), (a*14.35+dx, 17.25), (a*11+dx, 15.7), (a*7+dx, 14.7)], INK, INK, .6)
    def free(m, lab=0): m.bx(-22.5, 22.5, 0, 80, 'none', RD, 1.2, 0, '6 4')
    def stands(m):
        m.bx(-57.6, -24.5, -4, 18, PLAS); m.bx(38, 62, -4, 18, PLAS); m.bx(62, 72, -4, -2, PLAS)
    def plates(m, t, dash='', f1=ORA, f2=BLU):
        P = N['plate']; e = P['XW0']+t; z = P['ZW']; r = P['XR0']-t; k = m.k; a = math.radians(7.2)
        f1, f2 = ('none', 'none') if dash else (f1, f2); st = GR if dash else INK; ex = f'stroke-dasharray="{dash}"' if dash else ''
        rear = e+1.5-23.5
        m.s.p(f'M{m.X(rear):.1f} {m.Z(18):.1f}L{m.X(rear):.1f} {m.Z(18.8):.1f}L{m.X(e-1.5*math.sin(a)):.1f} {m.Z(z+1.5*math.cos(a)):.1f}A{1.5*k:.1f} {1.5*k:.1f} 0 0 1 {m.X(e+1.5):.1f} {m.Z(z):.1f}V{m.Z(18):.1f}Z', st, 1.2, f1, ex=ex)
        m.s.p(f'M{m.X(r-1.5):.1f} {m.Z(18):.1f}V{m.Z(z+3):.1f}A{1.5*k:.1f} {1.5*k:.1f} 0 0 1 {m.X(r):.1f} {m.Z(z+4.5):.1f}H{m.X(r+14.1):.1f}V{m.Z(29.5):.1f}L{m.X(r+16.6):.1f} {m.Z(32):.1f}H{m.X(r+24.1):.1f}V{m.Z(18):.1f}Z', st, 1.2, f2, ex=ex)
    def drive(m, t):
        """rods, carriages, pins, pinion, motor, tower at travel t"""
        m.bx(-74, -62, -4, 113, '#eeeff1', '#9b9ca0', .9); m.bx(82, 134, -4, 82, '#eeeff1', '#9b9ca0', .9); m.bx(56, 134, 79, 82, PLAS, '#9b9ca0', .9)
        m.bx(-72, 128, 92, 100, STEEL)
        m.bx(32-t, 60-t, 93, 118, BLU); m.bx(60-t, 117-t, 93, 118, '#b9d0ec')
        m.bx(-60+t, -32+t, 93, 113, ORA); m.bx(-32+t, 85+t, 93, 113, '#f1cf9f')
        for x, c in ((-52+t, 0), (52-t, 1)): m.bx(x-4, x+4, 18.5, 108.5, STEEL)
        m.bx(64, 88, 93, 103, DK); m.bx(70, 82, 85, 93, DK); m.bx(73.5, 78.5, 79, 85, STEEL); m.bx(76-21.15, 76+21.15, 39, 79, '#5c6068')

def _cart(m, dz=0, gone=0, holes=0, st=INK, body='#f4f5f7', flat=0):
    """cart, carriage plate and hanger; cart parked at the top when dz = 0. flat: ledge turned to fall to the room (needed for the pegs)"""
    h = -137.9; q = lambda x, z: (h+x, 11.218+z+dz); tn = math.tan(math.radians(2)); fl = lambda x: (x-40.1)*tn
    m.pl([q(-14.7, -23), q(-8.7, -23), q(-8.7, 53.8), q(-14.7, 53.8)], STEEL); m.pl([q(-8.7, -43), q(0, -43), q(0, 51.8), q(-8.7, 51.8)], '#c4c8d0')
    e = 2.3 if flat else 3.79; s, k = m.s, m.k; P = lambda x, z: f'{m.X(q(x, z)[0]):.1f} {m.Z(q(x, z)[1]):.1f}'
    s.p(f'M{P(0, 62)}L{P(0, -8)}Q{P(0, -20)} {P(12, -20)}L{P(62, -20)}Q{P(77, -20)} {P(77, -6)}L{P(77, e)}L{P(56, fl(56)+2.5)}L{P(56, fl(56))}L{P(3, fl(3))}L{P(3, 62)}Z', st, 1.4, body)
    s.p(f'M{P(0, 60)}Q{P(3, 76)} {P(36, 78)}L{P(36, 75.8)}Q{P(7, 74)} {P(3, 60)}Z', st, 1.2, body)
    m.pl([q(3, 16), q(7, 16), q(7, 40), q(3, 40)], DK)
def _rail(m, z0, z1, wall=1):
    if wall: m.bx(-203, -193, z0-4, z1+16, '#e6e3da', 'none')
    m.bx(-193, -153, z0, z1, '#cfd2d7'); m.bx(-173, -153, z0, z1, '#e4e6e9', 'none'); m.s.l(m.X(-173), m.Z(z1), m.X(-173), m.Z(z0), GR, .9); m.bx(-167, -159, z0, z1, STEEL, GR, .9)
M.cart, M.rail = _cart, _rail
