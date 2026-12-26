"""Circuit drawing helpers for the power and incident pages, taken from the emergency stop example. 1 unit = 1 px, page 960 x 686 px (10 x 7.15 in). Contacts are drawn at rest (relay without power)."""
INK, GR, LG, BG, BL, RD, GN, LB = '#2f3034', '#6c6d6f', '#d9dade', '#f3f3f6', '#0000dd', '#c8102e', '#1a7f37', '#ececfb'
class S:
    def __init__(s): s.o = []
    def a(s, x): s.o.append(x)
    def t(s, x, y, txt, z=12, c=INK, w=400, a='start', halo=1):
        assert z >= 12, txt
        txt = ''.join(f'<tspan font-weight="600">{p}</tspan>' if i % 2 else p for i, p in enumerate(txt.split('**')))
        h = ' stroke="#fff" stroke-width="3.5" stroke-linejoin="round" paint-order="stroke"' if halo else ''
        s.a(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" font-weight="{w}" fill="{c}" text-anchor="{a}"{h}>{txt}</text>')
    def tt(s, x, y, lines, z=12, c=INK, w=400, a='start', dy=14.5, halo=1):
        for i, l in enumerate(lines): s.t(x, y + i*dy, l, z, c, w, a, halo)
    def l(s, d, c=INK, w=1.5, dash='', f='none', ex=''): s.a(f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{dash}"' if dash else '') + f' {ex}/>')
    def r(s, x, y, w, h, f='#fff', c=INK, sw=1.4, rx=0, dash=''): s.a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{f}" stroke="{c}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
    def c(s, x, y, r, f=INK, c='none', sw=1.4): s.a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{f}" stroke="{c}" stroke-width="{sw}"/>')
    def dot(s, x, y, c=INK): s.c(x, y, 2.6, c)
    def n(s, x, y, k): s.c(x, y, 9, INK, '#fff', 1.5); s.t(x, y + 4.3, str(k), 12.5, '#fff', 600, 'middle', 0)
    def arrow(s, d, c=INK, w=1.3): s.l(d, c, w, ex=f'marker-end="url(#ar{c[1:]})"')
    # --- symbols on a horizontal wire, centre x, half width h; each returns (left end, right end)
    def no(s, x, y, c=INK, w=1.5, h=11, closed=0):
        s.l(f'M{x-h} {y}L{x+h-1} {y-(0 if closed else 9)}', c, w); return x-h, x+h
    def nc(s, x, y, c=INK, w=1.5, h=11, opened=0):
        s.l(f'M{x+h} {y}V{y-9}', c, w); s.l(f'M{x-h} {y}L{x+h+3} {y-(16 if opened else 7)}', c, w); return x-h, x+h
    def coil(s, x, y, c=INK, w=1.5, on=0): s.r(x-8, y-11, 16, 22, LB if on else '#fff', c, w); return x-8, x+8
    def fuse(s, x, y, c=INK, w=1.5): s.r(x-11, y-4, 22, 8, '#fff', c, 1.3); s.l(f'M{x-11} {y}H{x+11}', c, 1.1); return x, x
    def res(s, x, y, c=INK, w=1.5): s.r(x-12, y-4.5, 24, 9, '#fff', c, 1.4); return x-12, x+12
    def dio(s, x, y, c=INK, w=1.5): s.l(f'M{x-6} {y-6}L{x+6} {y}L{x-6} {y+6}z', c, 1.3, f='#fff'); s.l(f'M{x+6} {y-6}V{y+6}', c, 1.5); return x-6, x+6
    def ter(s, x, y, c=INK, w=1.5): s.c(x, y, 3.2, '#fff', c, 1.4); return x-3.2, x+3.2
    def gap(s, x, y, c=INK, w=1.5, h=11): return x-h, x+h
    def row(s, y, x0, x1, els, c=INK, w=1.5):
        """els: list of (kind, x[, extra kw]); draws the wire between them"""
        p = x0
        for e in els:
            k = e[2] if len(e) > 2 else {}
            a, b = getattr(s, e[0])(e[1], y, c, w, **k)
            s.l(f'M{p:.1f} {y}H{a:.1f}', c, w); p = b
        s.l(f'M{p:.1f} {y}H{x1:.1f}', c, w)
    def zero(s, x, y, c=INK): s.l(f'M{x} {y}V{y+6}M{x-7} {y+6}H{x+7}', c, 1.6)
    def mush(s, x, y, w=13): s.l(f'M{x-w} {y}Q{x-w} {y-9} {x} {y-9}Q{x+w} {y-9} {x+w} {y}z', RD, 1, f=RD)
    def sup(s, x, y, w=30, h=22, c=INK):
        """power supply, 120 V AC in at the left, DC out at the right"""
        s.r(x, y-h/2, w, h, '#fff', c, 1.5); s.l(f'M{x} {y+h/2}L{x+w} {y-h/2}', c, 1.1); s.l(f'M{x+3} {y-h/2+7}q3 -5 5.5 0t5.5 0', c, 1.1); s.l(f'M{x+w-12} {y+h/2-7}h9M{x+w-12} {y+h/2-4}h9', c, 1.1)
    def gfi(s, x, y, name, w=64, h=22): s.r(x, y-h/2, w, h, '#fff', RD, 1.6, 2); s.t(x+w/2, y+4.3, name, 12, INK, 600, 'middle', 0)
    def bar(s, x, y, w, h, c=INK): s.r(x, y, w, h, c, 'none', 0)
    def gnd(s, x, y, c=INK): s.l(f'M{x} {y}V{y+7}M{x-8} {y+7}H{x+8}M{x-5} {y+10.5}H{x+5}M{x-2} {y+14}H{x+2}', c, 1.4)
    def cap(s, x, y, c=INK, w=1.5): s.l(f'M{x-3} {y-8}V{y+8}M{x+3} {y-8}V{y+8}', c, 1.7); return x-3, x+3
    def ldr(s, x1, y1, x2, y2, c=GR): s.l(f'M{x1} {y1}L{x2} {y2}', c, .9); s.c(x2, y2, 2, c)
    def dim(s, x1, x2, y, txt, c=GR): s.l(f'M{x1} {y}H{x2}M{x1} {y-4}V{y+4}M{x2} {y-4}V{y+4}', c, 1); s.t((x1+x2)/2, y-4, txt, 12, c, 400, 'middle')
    def svg(s, x, y, w, h):
        k = ''.join(f'<marker id="ar{c[1:]}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 1L10 5L0 9z" fill="{c}"/></marker>' for c in (INK, GR, BL, RD, GN))
        return f'<svg viewBox="{x} {y} {w} {h}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px" xmlns="http://www.w3.org/2000/svg" font-family="D-DIN,Bahnschrift,\'Segoe UI\',sans-serif" fill="{INK}"><defs>{k}</defs>\n' + '\n'.join(s.o) + '\n</svg>\n'
CSS = """<style>.pw{position:relative;width:960px;height:686px;font-size:12px;line-height:14.4px;color:#2f3034}.pw h1{font-size:22px;line-height:24px;margin:0;font-weight:400}
.pw .ld{position:absolute;left:0;top:27px;font-size:14px;line-height:17px;font-weight:600}.pw table{margin:0;font-size:12px;line-height:14.2px;border-collapse:collapse;width:100%}.pw th,.pw td{padding:2.2px 8px 2.2px 0;border-top:1px solid #d9dade;vertical-align:top}
.pw th{border-top:0;border-bottom:1.5px solid #6c6d6f;color:#6c6d6f;font-size:12px}.pw td.r{color:#c8102e}.pw td.n,.pw td b{font-weight:600}.pw td.w,.pw th.w{white-space:nowrap}.pw .bx{position:absolute}.pw h2{font-size:14px;line-height:17px;margin:0 0 3px;font-weight:600}
.pw .ft{position:absolute;left:0;bottom:0;width:960px;color:#6c6d6f;font-size:12px;line-height:14.4px}.pw ul{margin:0;padding-left:13px}.pw li{margin:0 0 2.5px}.pw i{font-style:normal;color:#c8102e}.pw b{font-weight:600}.pw .bl{color:#0000dd}.pw .gn{color:#1a7f37}</style>"""
import re
def nb(x): return re.sub(r'(K-(?:RUN|KA|[A-Z]\d?[ab]?)|SR-[MT]|RESET [A-Z0-9]|\d V|\d A|\d ms|\d mm|\d W|\d J)(?!\w)', r'<span style="white-space:nowrap">\1</span>', x)
def table(head, rows, cols=None):
    cg = '<colgroup>' + ''.join(f'<col style="width:{w}px">' for w in cols) + '</colgroup>' if cols else ''
    f = lambda i, x: f'<td{" class=n" if i == 0 else ""}>{nb(x)}</td>'
    return f'<table style="table-layout:{"fixed" if cols else "auto"}">{cg}<tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr>' + ''.join('<tr>' + ''.join(f(i, x) for i, x in enumerate(r)) + '</tr>' for r in rows) + '</table>'
def box(x, y, w, h): return f'<div class="bx" style="left:{x}px;top:{y}px;width:{w}px">{nb(h) if "<table" not in h else h}</div>'
ul = lambda *i: '<ul>' + ''.join(f'<li>{x}</li>' for x in i) + '</ul>'
NEXT = ' <b>Details on the next page.</b>'
def page(title, lead, body, foot):
    return f'<section class="wide" style="height:7.15in"><div class="pw"><h1>{title}</h1><div class="ld">{lead}</div>\n{body}<div class="ft">{nb(foot)}</div></div></section>\n'
def col(x, y, w, h, *items):
    """a column of blocks that share the height h evenly, so that no block can lie on the next one"""
    return f'<div class="bx" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;display:flex;flex-direction:column;justify-content:space-between">' + ''.join(f'<div>{nb(i) if "<table" not in i and "<svg" not in i else i}</div>' for i in items) + '</div>'
def fig(s, w, h, y0=0):
    """a drawing that takes part in the flow of a column"""
    return s.svg(0, y0, w, h).replace(f'position:absolute;left:0px;top:{y0}px;', 'display:block;')
def head(x): return f'<h2>{x}</h2>'
