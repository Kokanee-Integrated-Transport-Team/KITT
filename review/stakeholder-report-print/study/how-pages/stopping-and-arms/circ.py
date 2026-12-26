"""Contact plan helpers, same look as the loading lift page on contacts."""
from kit import *
N = '#9b9ca0'
class C(S):
    def wire(s, x1, y1, x2, y2, on, c=GN): s.l(x1, y1, x2, y2, c if on else N, 2.6 if on else 1.3)
    def sw(s, x, y, closed, on, name='', sub='', nm=INK, w=12):
        if closed: s.wire(x - w, y, x + w, y, on)
        else: s.l(x - w, y, x + w - 3, y - 11, INK, 1.6)
        for q in (-w, w): s.c(x + q, y, 2.6, '#fff', INK, 1.3)
        if name: s.t(x, y - (9 if closed else 14), name, 12.5, nm, 600, 'middle')
        if sub: s.t(x, y + 15, sub, 12, GR, 400, 'middle')
    def run(s, y, x0, els, x1, on=1, w=12):
        """els: (x, closed, name, sub[, colour]); the wire is live up to the first open contact"""
        p = x0
        for e in els:
            s.wire(p, y, e[0] - w, y, on); s.sw(e[0], y, e[1], on and e[1], *e[2:]); on = on and e[1]; p = e[0] + w
        s.wire(p, y, x1, y, on); return on
    def coil(s, x, y, on, name, sub='', w=48): s.r(x - w/2, y - 10, w, 20, '#e3f3e7' if on else '#fff', GN if on else N, 1.6, 2); s.t(x, y + 4.5, name, 12.5, INK, 600, 'middle', 0); sub and s.t(x, y + 24, sub, 12, GR, 400, 'middle')
    def head(s, y, n, sub=''): s.t(0, y - 1, n, 13, INK, 600); s.t(0, y + 14, sub, 12, GR)
