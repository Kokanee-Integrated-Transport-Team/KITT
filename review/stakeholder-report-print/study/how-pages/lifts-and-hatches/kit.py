"""Page kit, made from the kits of the two example pages (loading lift, emergency stop). Page 960 x 686 px (10 x 7.15 in), 1 unit = 1 px, smallest text 12.
Colours: green = track on / contact closed with voltage; red = track off, hazard or open point; blue = wiring; grey = structure, not live."""
import re
INK, GR, LG, BG, BL, RD, GN, AM, AMD, LB = '#2f3034', '#6c6d6f', '#d9dade', '#f3f4f7', '#0000dd', '#c8102e', '#1a7f37', '#f6b73c', '#9a6206', '#ececfb'
CSS = '''<style>.lh{height:7.15in!important;align-items:flex-start!important}.lh .pg0{width:960px;height:686px;position:relative;font:12.4px/1.24 D-DIN,Bahnschrift,"Segoe UI",sans-serif;color:#2f3034}
.lh h1{font-size:22px;line-height:24px;margin:0;font-weight:400;color:#6c6d6f;text-transform:uppercase}.lh .ld{position:absolute;left:0;top:26px;width:960px;font-size:14px;line-height:17px;font-weight:600;margin:0}
.lh h2{font-size:13.5px;font-weight:600;margin:0 0 2px;line-height:1.15}.lh table{border-collapse:collapse;width:100%;margin:0;font-size:12.2px;line-height:1.18;table-layout:fixed}
.lh td,.lh th{padding:2px 8px 2px 0;border-top:1px solid #d9dade;vertical-align:top;text-align:left}.lh th{color:#6c6d6f;font-weight:600;border-top:0;border-bottom:1.3px solid #6c6d6f;vertical-align:bottom;font-size:12.2px}
.lh td.k{font-weight:600}.lh td.n,.lh th.n{text-align:right;padding-right:14px}.lh tr.g td{font-weight:600;color:#6c6d6f;padding-top:4px}.lh ul{margin:0;padding:0 0 0 13px}.lh li{margin:0 0 2.5px}
.lh .bx{position:absolute}.lh .ft{position:absolute;left:0;bottom:0;width:960px;font-size:12px;line-height:14.2px;color:#6c6d6f}.lh .nx{position:absolute;right:0;bottom:0;font-size:12px;line-height:14.2px;color:#2f3034;font-weight:600}
.lh b{font-weight:600}.lh i{font-style:normal;color:#c8102e}.lh .bl{color:#0000dd}.lh .gn{color:#1a7f37}.lh svg{position:absolute;left:0;top:0}</style>'''
class S:
    def __init__(s): s.o = []
    def add(s, x): s.o.append(x)
    def t(s, x, y, txt, z=12.4, c=INK, w=400, a='start', halo=1, rot=0):
        assert z >= 12, txt
        txt = ''.join(f'<tspan font-weight="600">{p}</tspan>' if i % 2 else p for i, p in enumerate(txt.split('**')))
        s.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" font-weight="{w}" fill="{c}" text-anchor="{a}"' + (' stroke="#fff" stroke-width="3.2" stroke-linejoin="round" paint-order="stroke"' if halo else '') + (f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot else '') + f'>{txt}</text>')
    def tt(s, x, y, lines, z=12.4, c=INK, a='start', dy=14.5, head=1, hc=None, halo=1):
        for i, l in enumerate(lines): s.t(x, y + i*dy, l, z, (hc or c) if i == 0 and head else c, 600 if i == 0 and head else 400, a, halo)
    def r(s, x, y, w, h, f='#fff', st='none', sw=1.2, rx=0, dash=''): s.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{f}" stroke="{st}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
    def p(s, d, st=GR, sw=1.2, f='none', dash='', ex=''): s.add(f'<path d="{d}" fill="{f}" stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + f' {ex}/>')
    def l(s, x1, y1, x2, y2, st=GR, sw=1.2, dash='', ex=''): s.p(f'M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}', st, sw, dash=dash, ex=ex)
    def c(s, x, y, r, f='#fff', st=GR, sw=1.2, dash=''): s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" stroke="{st}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
    def n(s, x, y, k, f=INK): s.c(x, y, 8.6, f, '#fff', 1.4); s.t(x, y + 4.3, str(k), 12.2, '#fff', 600, 'middle', 0)
    def lead(s, x1, y1, x2, y2, c=GR): s.l(x1, y1, x2, y2, c, .9); s.c(x2, y2, 2, c, c, 0)
    def ar(s, x1, y1, x2, y2, c=BL, sw=1.4, both=0, dash=''): s.l(x1, y1, x2, y2, c, sw, dash, ex=f'marker-end="url(#m{c[1:]})"' + (f' marker-start="url(#m{c[1:]})"' if both else ''))
    def dim(s, x1, y1, x2, y2, txt, tx=None, ty=None, a='middle', c=INK, z=12.2):
        s.ar(x1, y1, x2, y2, c, .9, 1); s.t((x1 + x2)/2 if tx is None else tx, (y1 + y2)/2 - 4 if ty is None else ty, txt, z, c, 400, a)
    # contacts and coils on a horizontal wire, centre x; each returns its two ends
    def ct(s, x, y, on=1, c=BL, h=12, sw=1.6):
        s.c(x - h, y, 2.4, '#fff', c, 1.3); s.c(x + h, y, 2.4, '#fff', c, 1.3)
        s.l(x - h + 2, y - (0 if on else 1), x + h - 2, y - (0 if on else 10), c, sw + .4); return x - h - 2.4, x + h + 2.4
    def coil(s, x, y, on=0, c=BL, w=16, h=22): s.r(x - w/2, y - h/2, w, h, LB if on else '#fff', c, 1.5); return x - w/2, x + w/2
    def res(s, x, y, c=BL): s.r(x - 11, y - 4, 22, 8, '#fff', c, 1.3); return x - 11, x + 11
    def fuse(s, x, y, c=BL): s.r(x - 10, y - 4, 20, 8, '#fff', c, 1.3); s.l(x - 10, y, x + 10, y, c, 1); return x - 10, x + 10
    def dio(s, x, y, c=BL): s.p(f'M{x-6} {y-5.5}L{x+6} {y}L{x-6} {y+5.5}z', c, 1.2, '#fff'); s.l(x + 6, y - 5.5, x + 6, y + 5.5, c, 1.5); return x - 6, x + 6
    def dot(s, x, y, c=BL): s.c(x, y, 2.6, c, c, 0); return x, x
    def zero(s, x, y, c=BL): s.p(f'M{x} {y}V{y+6}M{x-7} {y+6}H{x+7}', c, 1.6)
    def row(s, y, x0, x1, els, c=BL, w=1.5):
        """els: (kind, x[, kw]); wire between them. kw 'c' changes the colour of the part and of the wire behind it"""
        p, cc = x0, c
        for e in els:
            k = dict(e[2]) if len(e) > 2 else {}; nxt = k.pop('then', cc); col = k.pop('c', cc)
            a, b = getattr(s, e[0])(e[1], y, c=col, **k); s.l(p, y, a, y, cc, w); p, cc = b, nxt
        s.l(p, y, x1, y, cc, w)
    def spring(s, x1, y, x2, n=8, h=6, c=GR, sw=1.3):
        d = (x2 - x1)/n; s.p(f'M{x1:.1f} {y:.1f}' + ''.join(f'L{x1+(i+.5)*d:.1f} {y+(h if i % 2 else -h):.1f}' for i in range(n)) + f'L{x2:.1f} {y:.1f}', c, sw)
    def svg(s):
        cs = sorted(set(re.findall(r'url\(#m(\w{6})\)', ''.join(s.o))))
        d = ''.join(f'<marker id="m{c}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0 1.2L10 5L0 8.8z" fill="#{c}"/></marker>' for c in cs)
        return f'<svg width="960" height="686" viewBox="0 0 960 686" xmlns="http://www.w3.org/2000/svg" font-family="D-DIN,Bahnschrift,\'Segoe UI\',sans-serif"><defs>{d}<pattern id="ha" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0V5" stroke="#6c6d6f" stroke-width=".9"/></pattern><pattern id="hr" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0V6" stroke="#c8102e" stroke-width="1"/></pattern></defs>' + '\n'.join(s.o) + '</svg>'
def nb(x): return re.sub(r'(?<![\w&#])(\d[\d.,]*) (mm|m|N|V|A|mA|ms|s|kg|in|ft|lbf|Nm|Ω|W|J|kHz|mm/s|m/s|AWG)(?![\w/])', r'\1&nbsp;\2', x)
def table(heads, rows, widths, num=()):
    h = '<table><colgroup>' + ''.join(f'<col style="width:{w}px">' for w in widths) + '</colgroup>'
    if heads: h += '<tr>' + ''.join(f'<th{" class=n" if i in num else ""}>{x}</th>' for i, x in enumerate(heads)) + '</tr>'
    for r in rows:
        if isinstance(r, str): h += f'<tr class="g"><td colspan="{len(widths)}">{r}</td></tr>'; continue
        assert len(r) == len(widths), r
        h += '<tr>' + ''.join(f'<td class="{"n" if i in num else ""}{" k" if i == 0 else ""}">{nb(str(x))}</td>' for i, x in enumerate(r)) + '</tr>'
    return h + '</table>'
ul = lambda items: '<ul>' + ''.join(f'<li>{nb(i)}</li>' for i in items) + '</ul>'
def box(x, y, w, h): return f'<div class="bx" style="left:{x}px;top:{y}px;width:{w}px">{h if "<table" in h or "<ul" in h else nb(h)}</div>'
def page(title, lead, s, boxes, foot, a=0):
    return f'<section class="wide lh"><div class="pg0"><h1>{title}</h1><p class="ld">{lead}</p>{s.svg()}{"".join(boxes)}<div class="ft">{foot}' + ('<span style="display:inline-block;width:175px"></span></div><div class="nx">Details on the next page</div>' if a else '</div>') + '</div></section>\n'
