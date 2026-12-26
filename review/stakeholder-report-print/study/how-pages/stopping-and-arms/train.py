"""Side views of the vehicles, shared by all pages. X: function mm along the track -> px; k: px per mm; y0: top of rail in px."""
from kit import *
STEEL, DK = '#c9cbd1', '#55575d'
def rail(s, x1, x2, y0, c=GR, w=3): s.l(x1, y0 + w/2, x2, y0 + w/2, c, w)
def can(s, X, k, y0, x, ghost=0):
    a, b = X(x) - 61*k, y0 - 80*k
    s.r(a, b, 122*k, 66.2*k, 'none' if ghost else AM, GR if ghost else AMD, 1 if ghost else 1.4, 5*k, '4 3' if ghost else '')
def car(s, X, k, y0, x, L=225, ghost=0, load=0):
    f, st, d = ('none', GR, '4 3') if ghost else (STEEL, INK, '')
    if ghost: s.r(X(x - L/2), y0 - 17*k, L*k, 13*k, f, st, 1, 0, d)
    else:
        s.r(X(x - L/2 + 8), y0 - 14*k, (L - 16)*k, 6*k, f, st, 1.1); s.r(X(x - L/2), y0 - 11.6*k, L*k, 3.5*k, DK)
        for q in (-1, 1): s.r(X(x + q*(L/2 - 11)) - 1.5*k, y0 - 40*k, 3*k, 27*k, f, st, 1)
        for q in (-1, 1):
            for r in (-10, 10): s.c(X(x + q*(L/2 - 38) + r), y0 - 5.2*k, 5.2*k, DK, DK, 0)
    if load: can(s, X, k, y0, x, ghost)
def loco(s, X, k, y0, x, L=241, face=1, ghost=0):
    """x = centre, face 1: nose to the right"""
    f, st, d = ('none', GR, '4 3') if ghost else ('#8e9199', INK, '')
    P = lambda u, h: f'{X(x + face*u):.1f} {y0 - h*k:.1f}'
    s.p('M' + 'L'.join(P(u, h) for u, h in ((-L/2 + 7, 13), (-L/2 + 7, 48), (L/2 - 62, 48), (L/2 - 62, 55), (L/2 - 36, 55), (L/2 - 34, 40), (L/2 - 8, 38), (L/2 - 8, 13))) + 'Z', st, 1.1, f, d)
    if ghost: return
    s.r(X(x - L/2), y0 - 11.6*k, L*k, 3.5*k, DK)
    for q in (-1, 1):
        for r in (-22, 0, 22): s.c(X(x + q*(L/2 - 52) + r), y0 - 5.5*k, 5.5*k, DK, DK, 0)
def arm_end(s, X, k, y0, x, up=1, c=RD):
    """barrier arm seen along its blade direction: a mast; raised blade as a tall striped bar, lowered as a dot 16 mm above the rail"""
    if up:
        for i in range(8): s.r(X(x) - 2, y0 - (16 + 14*(i + 1))*k, 4, 14*k, c if i % 2 == 0 else '#fff', c, .7)
    else: s.r(X(x) - 3, y0 - 19*k, 6, 4*k + 1, c, c, .7)
def num(s, x, y, n, c=INK): s.c(x, y, 8.5, c, '#fff', 1.2); s.t(x, y + 4.4, str(n), 12.5, '#fff', 600, 'middle', 0)
DET = '<b>Details on the next page.</b> '
