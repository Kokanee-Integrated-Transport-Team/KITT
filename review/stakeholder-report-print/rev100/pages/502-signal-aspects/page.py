import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

LAMP = {'g': '#19b24a', 'y': '#f0b400', 'r': '#e0202e'}
def mast(s, x, top, lit, plate=0, pole=20, flash=()):
    """lit: one letter per set, top set first; flash: set numbers whose lit lamp flashes"""
    w, hs, gap = 18, 46, 4; y = top
    for i, on in enumerate(lit):
        s.r(x-w/2, y, w, hs, '#2b2c30', '#2b2c30', 1, 4)
        for j, c in enumerate('gyr'):
            cy = y+8.5+14*j; s.c(x, cy, 5.4, LAMP[c] if on == c else '#5a5c61', LAMP[c] if on == c else '#5a5c61', .8)
            if i in flash and on == c:
                for g in (1, -1): s.p(f'M{x+13*g:.1f} {cy:.1f}h{6*g}M{x+12.4*g:.1f} {cy-5:.1f}l{5*g} -3.4M{x+12.4*g:.1f} {cy+5:.1f}l{5*g} 3.4', AMD, 1.8)
        y += hs + gap
    y -= gap
    if plate:
        s.l(x, y, x, y+4, '#808183', 4); s.r(x-8, y+4, 16, 16, '#fff', '#2b2c30', 1.3, 1.5)
        s.add(f'<text x="{x:.1f}" y="{y+16.5:.1f}" font-size="13" font-weight="600" fill="#2b2c30" text-anchor="middle">A</text>'); y += 20
    s.l(x, y, x, y+pole, '#808183', 4); y += pole
    s.r(x-11, y, 22, 6, '#6c6d6f', '#6c6d6f', 1, 1.5)

s = S(960, 404)
X = [176 + 118*i for i in range(7)]
s.r(X[1]-56, 0, 3*118-4, 404, '#f3f4f7', 'none', 0, 6); s.r(X[4]-56, 0, 3*118-4, 404, '#f3f4f7', 'none', 0, 6)
s.t(X[2], 15, 'Normal route: every turnout straight', 12.5, GR, 600, 'middle'); s.t(X[5], 15, 'Slow route: a turnout diverging', 12.5, GR, 600, 'middle')
H = [('439', 'Stop', 0), ('405', 'Clear', 1), ('411', 'Clear to Stop', 6), ('409', 'Clear to Slow', 4), ('431', 'Slow to Clear', 23), ('435', 'Slow to Stop', 27), ('438', 'Take or Leave', 29)]
for x, (n, nm, code) in zip(X, H):
    s.t(x, 38, n, 14, INK, 600, 'middle'); s.t(x, 54, nm, 12.5, INK, 400, 'middle'); s.t(x, 69, f'DCC code {code}', 12, GR, 400, 'middle')
for y, nm, l1, l2 in ((118, 'Entry signal', 'high mast, two sets', 'upper / lower'), (262, 'Main signal', 'high mast, one set', 'A plate'), (356, 'Siding signal', 'short mast, one set', 'no plate')):
    s.t(0, y, nm, 14, BL, 600); s.t(0, y+16, l1, 12, GR); s.t(0, y+31, l2, 12, GR)
for y in (226, 330): s.l(0, y, 960, y, LG, 1)
# entry
for x, lit, f in ((X[0], 'rr', ()), (X[1], 'gr', ()), (X[2], 'yr', ()), (X[3], 'yy', ()), (X[4], 'rg', ()), (X[5], 'ry', (1,)), (X[6], 'rr', (1,))): mast(s, x, 82, lit, 0, 22, f)
s.t(X[6], 216, 'beer siding only', 12, GR, 400, 'middle')
# main
for x, lit in ((X[0], 'r'), (X[1], 'g'), (X[2], 'y')): mast(s, x, 238, lit, 1, 14)
s.t(X[3], 268, 'not shown:', 12, GR, 400, 'middle'); s.t(X[3], 283, '411 instead', 12, GR, 400, 'middle')
s.t(X[5], 268, 'not shown: a Slow route at the main', 12, GR, 400, 'middle'); s.t(X[5], 283, 'signal always shows 439', 12, GR, 400, 'middle')
# siding
for x, lit, f in ((X[0], 'r', ()), (X[4], 'g', ()), (X[5], 'y', (0,)), (X[6], 'r', (0,))): mast(s, x, 340, lit, 0, 8, f)
s.t(X[2], 362, 'not shown: the route through the', 12, GR, 400, 'middle'); s.t(X[2], 377, 'diverging leg is always Slow', 12, GR, 400, 'middle')
s.t(X[6]-26, 372, 'beer siding', 12, GR, 400, 'end'); s.t(X[6]-26, 387, 'only', 12, GR, 400, 'end')

rows = [('405, 409 or 411', '405 Clear', '431 Slow to Clear'),
        ('431, 434 or 435', '409 Clear to Slow', '435 Slow to Stop (434 not shown)'),
        ('439, 438, 436, dark, unknown, stale, none', '411 Clear to Stop', '435 Slow to Stop')]
tb = '<h2>Choice of Aspect <span>(by EX-RAIL on the command station)</span></h2>' + table(['Next signal shows', 'Normal route', 'Slow route'], rows, (176, 112, None))
tb += '<p style="margin:3px 0 0;font-size:12.4px">438 replaces 431 or 435 only, with a special instruction. At a beer siding entrance, on the route into the siding: 439 or 438 only.</p>'
bl = ul(['<b>Wholly dark</b> signal: read as 439 (CROR 27(a)).',
         '<b>Some lamps out, a green or yellow still lit:</b> CROR 27(b), Slow through turnouts when practicable, prepared to stop at the next signal.',
         '<b>Lone steady bottom yellow</b>, other lamps dark: read as Restricting.',
         '<b>One lamp per set</b> lit at a time; two in one set never.',
         '<b>Flashing:</b> 1 s on, 1 s off, all flashing lamps of a hut in step ' + st('proposed') + '; CROR states no rate.',
         '<b>A plate:</b> without it, the single red would read 437 Stop and Proceed. 405 and 411 under a fixed A plate: KITT reading, not confirmed as CROR intent.',
         '<b>Power-up:</b> every lamp dark, then 439 until a fresh aspect arrives.'])
body = s.html() + f'<div class="row" style="margin-top:8px;gap:26px"><div style="flex:1.05">{tb}</div><div style="flex:1;padding-top:2px">{bl}</div></div>'
foot = ('Aspects at the triangles, the wye and the kitchen beer sidings: next page (proposed). Lights per set: green top, yellow middle, red bottom ' + st('proposed') + '. Rays: flashing lamp. CROR: Transport Canada, version of January 28, 2025. '
        'DCC codes computed from the aspect table of the reference program on the main branch, which still assumes three sets on every mast and needs a change for these forms. '
        'Sources: host decisions of 23 and 25 December; CROR signal design document (open, not approved); signal figure of 25 December.')
finish(__file__, land('Signals: Aspects', body, foot=foot))
