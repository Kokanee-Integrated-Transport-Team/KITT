"""Turnout pages: the loading lift kit plus circuit symbols and the turnout in plan. 1 unit = 1 px, page 960 x 686."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kitbase import *
LB = '#ececfb'
CSS2 = '<style>.tn .c2{display:flex;gap:26px}.tn .c2>div{flex:1 1 0;min-width:0}.tn .mt{margin-top:7px}.tn td i{font-style:normal;color:#c8102e}.tn li{margin-bottom:3px}.tn .nx{color:#2f3034;font-weight:600}.tn td.n1{width:18px}</style>'
class D(S):
    def wi(s, *q, c=BL, w=1.7, dash=''): s.p('M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in q), c, w, dash=dash)
    def n(s, x, y, k, c=INK): s.c(x, y, 9, c, '#fff', 1.4); s.t(x, y + 4.4, str(k), 12.5, '#fff', 600, 'middle', 0)
    def dot(s, x, y, c=BL): s.c(x, y, 2.6, c, c, 0)
    def ter(s, x, y, c=INK): s.c(x, y, 2.8, '#fff', c, 1.3)
    def box(s, x, y, w, h, lines, f=BG, st=GR, z=12.5, head=1, dy=14.5, rx=3):
        s.r(x, y, w, h, f, st, 1.3, rx); y0 = y + h/2 + 4.4 - (len(lines) - 1)*dy/2
        for i, l in enumerate(lines): s.t(x + w/2, y0 + i*dy, l, z, INK, 600 if i == 0 and head else 400, 'middle', 0)
    def no(s, x, y, on=0, c=INK, h=12):            # one contact on a horizontal wire, returns its ends
        s.l(x - h, y, x + h - (0 if on else 2), y - (0 if on else 10), c, 1.8); s.ter(x - h, y); s.ter(x + h, y); return x - h, x + h
    def co(s, x, y, up=1, c=INK, L=30, g=13):      # change-over: common left at (x, y), throws at (x+L, y-g) and (x+L, y+g)
        s.l(x, y, x + L, y - g if up else y + g, c, 1.9); s.ter(x, y); s.ter(x + L, y - g); s.ter(x + L, y + g)
    def res(s, x, y, v='', c=INK, w=26, up=1, vert=0):
        if vert: s.r(x - 5, y - w/2, 10, w, '#fff', c, 1.3)
        else: s.r(x - w/2, y - 5, w, 10, '#fff', c, 1.3)
        if v: s.t(x + (10 if vert else 0), y + (4 if vert else (-9 if up else 19)), v, 12, INK, 400, 'start' if vert else 'middle')
    def fuse(s, x, y, v='', c=INK, up=1): s.r(x - 11, y - 4, 22, 8, '#fff', c, 1.2); s.l(x - 11, y, x + 11, y, c, 1); v and s.t(x, y + (-8 if up else 17), v, 12, INK, 400, 'middle')
    def dio(s, x, y, c=INK): s.p(f'M{x-6} {y-6}L{x+6} {y}L{x-6} {y+6}zM{x+6} {y-6}V{y+6}', c, 1.3, '#fff')
    def led(s, x, y, c=INK, f='#fff'): s.p(f'M{x-6} {y-6}L{x+6} {y}L{x-6} {y+6}zM{x+6} {y-6}V{y+6}', c, 1.3, f); s.l(x - 1, y - 8, x + 4, y - 14, c, 1); s.l(x + 5, y - 8, x + 10, y - 14, c, 1)
    def gnd(s, x, y, c=INK, t='0 V'): s.p(f'M{x} {y}V{y+7}M{x-8} {y+7}H{x+8}M{x-4.5} {y+10.5}H{x+4.5}', c, 1.4); t and s.t(x + 12, y + 12, t, 12, GR)
    def coil(s, x, y, name, on=0, w=52, h=22): s.r(x - w/2, y - h/2, w, h, LB if on else '#fff', BL if on else INK, 1.5, 1); s.t(x, y + 4.4, name, 12.5, INK, 600, 'middle', 0)
    def tr(s, x, y, gate='', below=1, c=INK):      # transistor used as a switch to 0 V, on a horizontal wire
        s.r(x - 11, y - 9, 22, 18, '#fff', c, 1.3, 9); s.l(x - 5, y - 4, x - 5, y + 4, c, 1.6); s.l(x + 1, y - 4, x + 1, y + 4, c, 1.6)
        if gate: s.t(x, y + (24 if below else -14), gate, 12, BL, 600, 'middle')
# --- the turnout in plan. Track gauge 16.5, angle 12 degrees, length 258 mm; toe at x = 0. The siding leaves downwards.
R0 = 16.5/(1 - math.cos(math.radians(12))); XC = 35; XF = XC + R0*math.sin(math.radians(12)); LEN = 258
def off(x):
    if x <= XC: return 0
    if x <= XF: return R0 - math.sqrt(R0*R0 - (x - XC)**2)
    return 16.5 + (x - XF)*math.tan(math.radians(12))
def turnout(s, ox, oy, k, x0=-75, x1=340, setto='main', live=1, ties=1, gap=3.2):
    P = lambda x, y: (ox + x*k, oy + y*k); G = 8.25; f = lambda pts: 'M' + 'L'.join(f'{P(a, b)[0]:.1f} {P(a, b)[1]:.1f}' for a, b in pts); rng = lambda a, b, n=40: [a + (b - a)*i/n for i in range(n + 1)]
    if ties:
        x = x0 + 2
        while x < x1 - 2:
            o = off(x); a, b = P(x, -15); e = o + 15 if o < 34 else 15; s.r(a, b, 3.1*k, (e + 15)*k, '#e9e7e2')
            if o >= 34: a, b = P(x, o - 15); s.r(a, b, 3.1*k, 30*k, '#e9e7e2')
            x += 8
    c, w = '#7d8088', max(1.7, 1.15*k)
    s.p(f([(x0, -G), (x1, -G)]), c, w); s.p(f([(x0, G), (2, G)] + [(x, off(x) + G) for x in rng(2, x1)]), c, w)                         # two stock rails
    s.p(f([(XF + 9, G), (x1, G)]), c, w); s.p(f([(x, off(x) - G) for x in rng(XF + 9, x1)]), c, w)                                       # rails behind the frog
    d1, d2 = (0, gap) if setto == 'main' else (-gap, 0) if setto == 'siding' else (-gap/2, gap/2)
    ease = lambda x: max(0, 1 - max(0, x - 8)/75)
    s.p(f([(x, G - 1.4*ease(x) + d1*ease(x)) for x in rng(8, XF - 9)]), INK, w); s.p(f([(x, off(x) - G + 1.4*ease(x) + d2*ease(x)) for x in rng(8, XF - 9)]), INK, w)   # the two points
    fr = GN if live else GR
    s.p(f([(XF - 8, G), (XF + 8, G)]) + f([(XF - 8, off(XF - 8) - G), (XF + 8, off(XF + 8) - G)]), fr, w + 2.4)
    return P
def pair(a_foot): return a_foot + ' <span class="nx">Details on the next page.</span>'
