import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
s = S(960, 572)
CX0, CX1, V0, V1 = 452, 742, -20, 40          # chart area and its range in seconds
X = lambda v: CX0 + (v - V0)/(V1 - V0)*(CX1 - CX0)
def axis(y0, y1):
    for v in range(V0, V1 + 1, 10):
        s.l(X(v), y0, X(v), y1, INK if v == 0 else LG, 1.2 if v == 0 else .8)
        s.t(X(v), y1 + 14, f'{v:+d} s' if v else '0', 12, GR, 400, 'middle')
def row(y, label, sub, price, mid, lo, hi, note='', col=BL, mid2=None, lo2=None, hi2=None):
    s.t(2, y + 4, label, 12.5, INK, 600); s.t(2, y + 17, sub, 12, GR)
    s.t(268, y + 4, price, 12, INK)
    if mid is not None:
        s.l(X(lo), y, X(hi), y, col, 2); s.l(X(lo), y - 4, X(lo), y + 4, col, 1.4); s.l(X(hi), y - 4, X(hi), y + 4, col, 1.4); s.c(X(mid), y, 4, col, col, 0)
        s.t(X(hi) + 6, y + 4, f'{mid:+g} s', 12, col, 600)
    if mid2 is not None:
        yy = y + 11; c2 = AMD
        s.l(X(lo2), yy, X(hi2), yy, c2, 2); s.l(X(lo2), yy - 4, X(lo2), yy + 4, c2, 1.4); s.l(X(hi2), yy - 4, X(hi2), yy + 4, c2, 1.4); s.r(X(mid2) - 3.5, yy - 3.5, 7, 7, c2, c2, 0)
        s.t(X(hi2) + 6, yy + 4, f'{mid2:+g} s', 12, c2, 600)
    for i, l in enumerate(note.split('|') if note else []): s.t(800, y + 4 + i*13, l, 12, GR)
# group A: track pieces, layout study
s.t(2, 12, 'Track pieces (layout study, 25 December): change in mean beer delivery time against the layout as drawn', 13, INK, 600)
s.t(268, 30, 'price, middle (low to high)', 12, GR, 600); s.t(800, 30, 'full laps through the', 12, GR, 600); s.t(800, 43, 'wellness room, per hour', 12, GR, 600)
A = [('Bypass at A left out', 'Phase 1, A to B (mean 2.9 min)', '$900 ($810 to $990)', 26, 17, 35, 'freight laps 16.2 to 10.3'),
     ('Siding at C left out', 'Phase 2, 21 arrangements (mean 3.5 min)', '$920 ($830 to $1,020)', 3, 1, 6, '7.5, unchanged'),
     ('Bypass at A and siding at C left out', 'Phase 2, 21 arrangements', 'both of the above', 13, 4, 23, ''),
     ('Turn-back leg TB added', 'Phase 2, 21 arrangements', '$910 ($810 to $1,010)', 11, 3, 19, '0.1 (was 7.5)'),
     ('C left out, long cut-off added', 'Phase 2, 21 arrangements', '$1,070 ($940 to $1,190)', 15, 7, 23, '0.1 (was 7.5)'),
     ('C left out, kitchen south siding added', 'Phase 2, 21 arrangements', '$1,100 ($960 to $1,230)', -3, -6, 0, ''),
     ('C and south office siding left out', 'Phase 3, 45 arrangements (mean 3.0 min)', 'office siding $1,060 ($930 to $1,180)', 31, 21, 40, ''),
     ('TB added', 'Phase 3, 45 arrangements', '$910 ($810 to $1,010)', -10, -14, -7, '0'),
     ('Turn-back leg TS added', 'Phase 3, 45 arrangements', '$890 ($800 to $970)', -2, -6, 2, '0.4 / 0.1'),
]
y = 64
for r in A: row(y, *r); y += 29
axis(52, y - 14)
# group B: hatch 2 arrangements, width study
yb = y + 22
s.t(2, yb, 'Hatch 2 arrangements (width study): change in beer delivery time against arrangement 1, Phase 1', 13, INK, 600)
s.t(268, yb + 18, 'more track, Phase 1 / 2', 12, GR, 600); s.c(X(-14), yb + 14, 4, BL, BL, 0); s.t(X(-14) + 8, yb + 18, 'one beer (146 s)', 12, BL); s.r(X(14) - 3.5, yb + 10.5, 7, 7, AMD, AMD, 0); s.t(X(14) + 8, yb + 18, 'four at once (444 s)', 12, AMD)
s.t(800, yb + 18, 'Phase 2, one / four', 12, GR, 600)
B = [('2a outside, curve 900', '200 mm opening', '1.15 / 0.66 m', 4, 1, 7, '+6 / +15 s', 18, 14, 22),
     ('2b outside, curve 700', '200 mm opening', '0.91 / 0.36 m', 9, 5, 13, '+7 / +17 s', 17, 9, 25),
     ('2c outside, curve 559', '200 mm opening', '0.75 / 0.17 m', 8, 4, 12, '+6 / +14 s', 13, 5, 21),
     ('3 inside, two parallel', '250 mm opening', '0.76 / 0.91 m', 1, -2, 4, '+5 / +10 s', 4, -2, 10),
     ('4b curve from inside, 24°', '225 mm opening', '0.67 / 0.15 m', 3, 0, 6, '+8 / +8 s', 8, 0, 16),
     ('6 where the map draws it', '300 mm opening', '0.12 / -0.05 m', 3, 1, 5, '+2 / +3 s', 6, 2, 10)]
y = yb + 40
for n, sub, pr, m, lo, hi, nt, m2, lo2, hi2 in B: row(y, n, sub, pr, m, lo, hi, nt, BL, m2, lo2, hi2); y += 30
axis(yb + 28, y - 14)

body = (f'<div style="margin:0 0 3px">Status: every option {st("proposed")}; the bypass at A and the siding at C are in the drawn plan. Simulated, not tried on track. Bar: range given by each study; dot: mean.</div>'
        + s.html())
foot = ('Prices: Canadian dollars, middle figures from project records, before tax and shipping, no contingency; not priced: reversing sections, second fridge and lift, rail joiners, roadbed, signal masts. '
        'Hatch 2 track price, 2a against 1: $21 to $34 (width study) or $24 to $38 (earlier report), not settled; 4a, 5a, 5b not simulated. '
        'Simulated times are provisional: unsafe cases found in the map logic and planner were repaired on 26 December, after these runs. '
        'Sources: layout study results and prices of 25 December; hatch 2 width study of 25 December.')
finish(__file__, land('Layout Options: Price and Beer Delivery Time', body, foot=foot))
