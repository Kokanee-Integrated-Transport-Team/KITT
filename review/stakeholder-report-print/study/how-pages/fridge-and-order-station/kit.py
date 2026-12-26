"""Page kit of the loading lift example, for the fridge and order station pages, with free boxes and circuit symbols added: 960 x 686 px per page (10 x 7.15 in), SVG drawing plus HTML tables. 1 unit = 1 px, smallest text 12."""
import re
INK, GR, LG, BG, BL, RD, GN, AM, AMD = '#2f3034', '#6c6d6f', '#d9dade', '#f3f4f7', '#0000dd', '#c8102e', '#1a7f37', '#f6b73c', '#9a6206'
CSS = '''<style>
.fo{height:7.15in!important;align-items:flex-start!important}.fo .pg0{width:960px;height:686px;position:relative;font:12.5px/1.27 D-DIN,Bahnschrift,"Segoe UI",sans-serif;color:#2f3034;display:flex;flex-direction:column}
.fo h1{font-size:22px;line-height:1.05;margin:0 0 4px;font-weight:400;color:#6c6d6f;text-transform:uppercase}.fo .ld{font-size:14px;line-height:1.28;font-weight:600;margin:0 0 6px}
.fo h2{font-size:13.5px;font-weight:600;margin:0 0 2px;line-height:1.15}.fo h2 span{font-weight:400;color:#6c6d6f}
.fo table{border-collapse:collapse;width:100%;margin:0;font-size:12.2px;line-height:1.2}.fo td,.fo th{padding:2px 7px 2px 0;border-top:1px solid #d9dade;vertical-align:top;text-align:left}.fo th{color:#6c6d6f;font-weight:600;border-top:0;border-bottom:1.2px solid #6c6d6f;vertical-align:bottom}
.fo .n{text-align:right;white-space:nowrap;padding-right:12px}.fo td.k{font-weight:600}.fo tr.g td{font-weight:600;color:#6c6d6f;border-top:1.2px solid #6c6d6f;padding-top:4px}
.fo ul{margin:0;padding:0 0 0 13px}.fo li{margin:0 0 2px}.fo .row{display:flex;gap:20px}.fo .ft{position:absolute;left:0;right:0;bottom:0;font-size:12px;color:#6c6d6f;line-height:1.2}
.fo b{font-weight:600}.fo .bl{color:#0000dd}.fo .rd{color:#c8102e}.fo .gn{color:#1a7f37}.fo svg{display:block;flex:none}
.fo .bx{position:absolute}.fo .pg0 p{margin:0 0 5px}.fo td.k{padding-right:9px}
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
    def n(s, x, y, k, r=9): s.c(x, y, r, INK, '#fff', 1.4); s.t(x, y + 4.4, str(k), 12.5, '#fff', 600, 'middle', 0)
    # circuit symbols on a horizontal wire: contact that closes when operated (no), rest contact (nc), coil, resistor, diode, 0 V
    def no(s, x, y, c=INK, w=1.5, closed=0): s.p(f'M{x-11} {y}L{x+10} {y-(0 if closed else 9)}', c, w); return x-11, x+11
    def nc(s, x, y, c=INK, w=1.5): s.p(f'M{x+11} {y}V{y-9}M{x-11} {y}L{x+14} {y-7}', c, w); return x-11, x+11
    def coil(s, x, y, c=INK, w=1.5): s.r(x-8, y-11, 16, 22, '#fff', c, w); return x-8, x+8
    def res(s, x, y, c=INK, w=1.5): s.r(x-13, y-4.5, 26, 9, '#fff', c, 1.4); return x-13, x+13
    def fuse(s, x, y, c=INK, w=1.5): s.r(x-11, y-4, 22, 8, '#fff', c, 1.3); s.p(f'M{x-11} {y}H{x+11}', c, 1.1); return x, x
    def dio(s, x, y, c=INK, w=1.5): s.p(f'M{x-6} {y-6}L{x+6} {y}L{x-6} {y+6}z', c, 1.3, '#fff'); s.p(f'M{x+6} {y-6}V{y+6}', c, 1.5); return x-6, x+6
    def ter(s, x, y, c=INK, w=1.5): s.c(x, y, 3.2, '#fff', c, 1.4); return x-3.2, x+3.2
    def row(s, y, x0, x1, els, c=INK, w=1.5):
        p = x0
        for e in els: a, b = getattr(s, e[0])(e[1], y, c, w); s.p(f'M{p:.1f} {y}H{a:.1f}', c, w); p = b
        s.p(f'M{p:.1f} {y}H{x1:.1f}', c, w)
    def zero(s, x, y, c=INK): s.p(f'M{x} {y}V{y+7}M{x-7} {y+7}H{x+7}', c, 1.6)
    def dot(s, x, y, c=INK): s.c(x, y, 2.6, c, c, 0)
    def at(s, x, y): return f'<div class="bx" style="left:{x}px;top:{y}px">{s.html()}</div>'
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
def page(title, lead, body, foot=''): return f'<section class="wide fo"><div class="pg0"><h1>{title}</h1><p class="ld">{lead}</p>{body}<div class="ft">{foot}</div></div></section>\n'
def box(x, y, w, h): return f'<div class="bx" style="left:{x}px;top:{y}px;width:{w}px">{h}</div>'
NEXT = '<span style="float:right;margin-left:24px;font-weight:600;color:#2f3034">Details on the next page</span>'
SM, SB = '\u2212', '\u00b0'
