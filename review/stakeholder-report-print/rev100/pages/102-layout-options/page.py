import os, sys; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H_, '..', '..', 'lib')); sys.path.insert(0, os.path.join(H_, '..', '100-layout-map'))
from rk import *
from g1map import P, ADD, ROOM, View, COL
# left: where trains can pass (layout map); right: night shift results of 27 December; below: track pieces of the layout study (25 December), condensed
m = S(392, 214); v = View(2, 4, .465, 74.5, 120); X, Y = v.X, v.Y
for r in ROOM: m.p(v.d(r), '#e3e4e7', 1.4)
for k, d in P.items():
    if k not in ('CR', 'NL'): m.p(v.d(d), '#b9bbc0', 2)
for k, col in (('WQ', GN), ('NS', GN), ('SS', GN), ('WB', COL[2])): m.p(v.d(P[k]), col, 3.6)
m.p(v.d(ADD['S2']), AMD, 3, dash='5 3'); m.p(v.d(ADD['TB']), BL, 2.4, dash='4 3')
m.t(X(836), Y(176), 'A', 12, INK, 600, 'middle'); m.t(X(316), Y(352), 'office north siding', 12, GN, 600, 'middle'); m.t(X(316), Y(420), 'office south siding', 12, GN, 600, 'middle')
m.t(X(842), Y(110) + 12, 'bypass at A', 12, GN, 600, 'end'); m.t(X(542), Y(345), 'west', 12, COL[2], 600, 'end'); m.t(X(542), Y(345) + 13, 'siding', 12, COL[2], 600, 'end'); m.lead(X(544), Y(368), X(549), Y(384), COL[2])
m.t(X(735), Y(507), 'second track (option)', 12, AMD, 600, 'middle'); m.t(X(842), Y(330), 'hatch 2 triangle', 12, BL, 600, 'end')
m.t(X(720), Y(400), 'single track', 12, GR, 400, 'middle'); m.t(X(720), Y(400) + 13, 'everywhere else', 12, GR, 400, 'middle')
ns = table(['Night shift, 27 December', 'Middle; slow tenth', 'Why it matters'], [
    'Layouts of Phase 3 (orders one at a time, four at once, 10 per hour)',
    ('as drawn', '3.5; 10.4 min', 'reference'),
    ('west siding left out', '3.6; 10.4 min', 'no clear difference: the siding saves nothing measurable unless it is used as a second delivery point'),
    ('hatch 2 triangle added', '3.4; 11.1 min', 'no clear difference; long trains 20 against 22 scale km/h'),
    ('office north siding left out', '5.4; 13.6 min', '+54 %: this is where long trains clear the way'),
    ('office south siding left out', '4.2; 11.5 min', '+21 %; 3 beers not delivered'),
    'Beer trains in Phase 3 (four at once, 10 and 20 per hour): middle for each set-up',
    ('1; 2; 3 beer trains', '27.6; 8.4; 7.2 min', 'one beer train cannot keep up: 143 beers not delivered; slow tenth 81.7; 30.6; 20.2 min'),
    'Stop at each lift (three order patterns, up to 20 per hour): middle for each set-up',
    ('20 s; 30 s; 45 s', '9.3; 11.0; 13.1 min', 'every second at a lift reaches the recipient; slow tenth 27.6; 32.8; 37.2 min')], (170, 118, None))
s = S(960, 262)
CX0, CX1, V0, V1 = 452, 742, -20, 40
XX = lambda t: CX0 + (t - V0)/(V1 - V0)*(CX1 - CX0)
def row(y, label, sub, price, mid, lo, hi, note=''):
    s.t(2, y + 4, label, 12.5, INK, 600); s.t(2, y + 17, sub, 12, GR); s.t(268, y + 4, price, 12, INK)
    s.l(XX(lo), y, XX(hi), y, BL, 2); s.l(XX(lo), y - 4, XX(lo), y + 4, BL, 1.4); s.l(XX(hi), y - 4, XX(hi), y + 4, BL, 1.4); s.c(XX(mid), y, 4, BL, BL, 0)
    s.t(XX(hi) + 6, y + 4, f'{mid:+g} s', 12, BL, 600)
    if note: s.t(800, y + 4, note, 12, GR)
s.t(2, 12, 'Track pieces, layout study of 25 December: change in mean beer delivery time against the layout as drawn', 13, INK, 600)
s.t(268, 30, 'price, middle (range), CAD', 12, GR, 600); s.t(800, 30, 'full laps through the', 12, GR, 600); s.t(800, 43, 'wellness room per hour', 12, GR, 600)
A = [('Bypass at A left out', 'Phase 1, A to B (mean 2.9 min)', '$900 ($810 to $990)', 26, 17, 35, 'freight 16.2 to 10.3'),
     ('West siding left out', 'Phase 2, 21 arrangements (mean 3.5 min)', '$920 ($830 to $1,020)', 3, 1, 6, '7.5, unchanged'),
     ('Hatch 2 triangle added', 'Phase 2, 21 arrangements', '$910 ($810 to $1,010)', 11, 3, 19, '0.1 (was 7.5)'),
     ('West siding out, kitchen south track added', 'Phase 2, 21 arrangements', '$1,100 ($960 to $1,230)', -3, -6, 0, ''),
     ('West siding and office south siding out', 'Phase 3, 45 arrangements (mean 3.0 min)', 'siding $1,060 ($930 to $1,180)', 31, 21, 40, ''),
     ('Hatch 2 triangle added', 'Phase 3, 45 arrangements', '$910 ($810 to $1,010)', -10, -14, -7, '0'),
     ('South triangle leg added', 'Phase 3, 45 arrangements', '$890 ($800 to $970)', -2, -6, 2, '0.4 / 0.1')]
y = 64
for r in A: row(y, *r); y += 27
for t in range(V0, V1 + 1, 10):
    s.l(XX(t), 52, XX(t), y - 12, INK if t == 0 else LG, 1.2 if t == 0 else .8); s.t(XX(t), y + 2, f'{t:+d} s' if t else '0', 12, GR, 400, 'middle')
lead = 'Beer trains share single track with the long trains and pass them only where a second track exists. Each piece of track is judged by the seconds it saves a beer.'
body = (f'<div class="row" style="gap:14px;align-items:flex-start">{m.html()}<div style="flex:1">{ns}</div></div>'
        f'<div style="margin-top:4px">{s.html()}</div>')
foot = ('Status: every option ' + st('proposed') + '; simulated, not tried on track. Not in the 25 December times: exact stopping at a lift and the right-of-way rules; those runs used 45 s per lift stop and predate the repair of unsafe cases on 26 December. '
        'Prices before tax and shipping, no contingency; flex track at the rate of 25 December ($9.83 to $13.10 per metre, web listings); 75 ft pack price not known yet (coordinator: invoices in the project folder on the S drive). Middle = half the beers arrive sooner; slow tenth = one beer in ten arrives later. Sources: layout study results and prices (25 December); night shift jobs compare-layouts, compare-trains, compare-stops, round 7 (27 December).')
finish(__file__, land('Design Limitations: Beer Delivery Time', body, lead=lead, foot=foot))
