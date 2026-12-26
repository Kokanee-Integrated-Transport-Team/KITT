"""Shared drawing helpers for the pages 11, 22, 23, 24 and 25 (one question per page). Used with runpy from the *_draw.py files.
Sheet 1000 x 715 units = 10 x 7.15 in; 17 units = 16 px, the smallest text allowed (STYLE.md rule 14)."""
import io, os
D = os.path.dirname(os.path.abspath(__file__))
INK, GR, LG, BG, BL, RD, GN, BEER = '#2f3034', '#6c6d6f', '#d9dade', '#f6f6f9', '#0000dd', '#c8102e', '#1a7f37', '#f6b73c'
class Page:
    def __init__(s, title, answer, foot=()):
        s.title, s.o = title, []
        s.t(0, 26, title, 26, GR)
        for i, a in enumerate(answer): s.t(0, 62 + i*26, a, 20, w=600)
        for i, a in enumerate(foot): s.t(0, 706 - (len(foot) - 1 - i)*22, a, 17, GR)
    def add(s, x): s.o.append(x)
    def t(s, x, y, txt, z=17, c=INK, w=400, a='start', halo=0):
        assert z >= 17, txt
        h = ' stroke="#fff" stroke-width="5" stroke-linejoin="round" paint-order="stroke"' if halo else ''
        txt = ''.join(f'<tspan font-weight="600">{p}</tspan>' if i % 2 else p for i, p in enumerate(txt.split('**')))
        s.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" font-weight="{w}" fill="{c}" text-anchor="{a}"{h}>{txt}</text>')
    def r(s, x, y, w, h, f='#fff', st='none', sw=1.5, rx=0, dash=''): s.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{f}" stroke="{st}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
    def p(s, d, st=GR, sw=1.5, f='none', dash='', ex=''): s.add(f'<path d="{d}" fill="{f}" stroke="{st}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else '') + f' {ex}/>')
    def c(s, x, y, r, f, st, sw=1.8, dash=''): s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" stroke="{st}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
    def num(s, x, y, n, r=15): s.c(x, y, r, BL, '#fff', 2); s.t(x, y + 6.8, str(n), 19, '#fff', 600, 'middle')
    def lead(s, x1, y1, x2, y2, c=GR): s.p(f'M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}', c, 1.3); s.c(x2, y2, 3, c, c, 0)
    def lab(s, x, y, head, sub=(), c=INK, a='start', z=19):
        s.t(x, y, head, z, c, 600, a)
        for i, u in enumerate(sub): s.t(x, y + 23 + i*21, u, 17, INK, 400, a)
    def arrow(s, d, w=5, c=BL): s.p(d, c, w, ex=f'marker-end="url(#a{"b" if c == BL else "g"})"')
    def points(s, x, y, head, items, c=BL, dy=66):
        s.t(x, y, head, 20, INK, 600); s.p(f'M{x} {y+12}h460', LG, 1.5); y += 46
        for h, sub in items:
            s.c(x + 5, y - 6, 4, c, c, 0); s.t(x + 20, y, h, 18, INK, 600); s.t(x + 20, y + 22, sub, 17, INK); y += dy
        return y
    def html(s):
        k = ''.join(f'<marker id="{i}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>' for i, c in (('ab', BL), ('ag', GR)))
        return (f'<section class="wide" style="height:7.15in"><svg viewBox="0 0 1000 715" style="display:block;width:10in;height:7.15in" xmlns="http://www.w3.org/2000/svg" font-family="D-DIN,Bahnschrift,\'Segoe UI\',sans-serif" fill="{INK}"><title>{s.title}</title><defs>{k}</defs><rect width="1000" height="715" fill="#fff"/>\n' + '\n'.join(s.o) + '\n</svg></section>\n')
def write(name, pages):
    h = ''.join(p.html() for p in pages)
    for f in (name, os.path.join('..', 'chapters', name)): io.open(os.path.join(D, f), 'w', encoding='utf-8', newline='\n').write(h)
    print(name, len(pages), 'pages')
