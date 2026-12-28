import os, sys, math; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H_, '..', '..', 'lib')); sys.path.insert(0, os.path.join(H_, '..', '100-layout-map'))
from rk import *
from g1map import P, ADD, ROOM, subpaths, View, COL
# every turning move (U1 to U8) and lap of the turning design, section 3.2 and 3.3, drawn on the layout map with the hatch 2 and south triangle legs
G = dict(P); G.update(ADD); G.update({'EK': 'M891.4 335.4 V384', 'E1T': 'M891.4 264 V335.4', 'N2W': 'M852 296 H796'})
def route(seq):
    out = []
    for item in seq:
        k, rev = item[0], item[1]; off = item[2] if len(item) > 2 else 0
        q = [p for sp in subpaths(G[k]) for p in sp]; q = q[::-1] if rev else q
        out.append((q, off))
    return out
U1 = [('N1', 0, 3), ('L1', 0), ('WW', 0), ('WA', 0), ('WT', 0), ('WX', 0), ('WE', 0), ('N2', 0), ('L3', 1), ('N1', 1, -3)]
U2 = [('N1', 0, 3), ('L3', 0), ('N2', 1), ('WE', 1), ('WX', 1), ('WT', 1), ('WA', 1), ('WW', 1), ('L1', 1), ('N1', 1, -3)]
U3 = [('WC', 1), ('WJ', 1), ('WYE', 1), ('NB', 1), ('NM', 1), ('UT', 1), ('SM', 1), ('ARRS', 1), ('S1', 1)]
U5 = [('EK', 1, 3), ('TB', 1), ('N2W', 0), ('L2', 0), ('WW', 0), ('WA', 0), ('WT', 0), ('WX', 0), ('WE', 0), ('E1T', 0), ('EK', 0, -3)]
U7 = [('N1', 1, 3), ('WTOP', 1), ('WJ', 1), ('WC', 1), ('TSL', 0), ('ARRST', 0), ('SM', 0), ('UT', 0), ('NM', 0), ('NB', 0), ('NA', 0), ('N1', 0, -3)]
rv = lambda seq: [(x[0], 1 - x[1]) + ((-x[2],) if len(x) > 2 else ()) for x in seq[::-1]]
LAP1 = [('N1', 0), ('L3', 0), ('N2W', 1), ('TB', 0), ('EK', 0), ('E2', 0), ('NW', 0), ('S1', 0), ('WLOW', 0), ('WC', 0), ('WJ', 0), ('WTOP', 0)]
LAP2 = [('ARRST', 0), ('SM', 0), ('UT', 0), ('NM', 0), ('NB', 0), ('WYE', 0), ('WJ', 1), ('WC', 1), ('TSL', 0)]
LAP3 = [('NM', 0), ('NB', 0), ('NA', 0), ('N1', 0), ('L3', 0), ('N2W', 1), ('TB', 0), ('EK', 0), ('E2', 0), ('NW', 0), ('S1', 0), ('ARRS', 0), ('SM', 0), ('UT', 0)]
LAP4 = [('N1', 0), ('L1', 0), ('WW', 0), ('WA', 0), ('WT', 0), ('WX', 0), ('WE', 0), ('E1', 0), ('CM', 0), ('E2', 0), ('NW', 0), ('S1', 0), ('WLOW', 0), ('WC', 0), ('WJ', 0), ('WTOP', 0)]
PANELS = [('Clockwise to counter-clockwise', [('U1', 'Phase 2', U1), ('U2', 'Phase 2', U2), ('U3', 'Phase 3', U3), ('U4', 'Phase 3', rv(U3))]),
          ('Counter-clockwise to clockwise', [('U5', 'Phase 2, hatch 2 triangle', U5), ('U6', 'Phase 2, hatch 2 triangle', rv(U5)), ('U7', 'Phase 3, south triangle', U7), ('U8', 'Phase 3, south triangle', rv(U7))]),
          ('Laps, either way round', [('', '26.2 m (86 ft)', LAP1), ('', '34.8 m (114 ft)', LAP2), ('', '52.2 m (171 ft)', LAP3), ('', '34.4 m (113 ft), as drawn', LAP4)])]
CW, CH, sc = 240, 164, .272
s = S(960, 3*CH + 6)
BASE = [k for k in G if k not in ('CR', 'NL', 'S2', 'WLOWT', 'ARA', 'ARRST', 'S1T', 'EK', 'E1T', 'N2W')] + ['TSL', 'TB']
def arrowhead(x, y, ux, uy, col, z=5.5):
    nx, ny = -uy, ux
    s.add(f'<path d="M{x + ux*z:.1f} {y + uy*z:.1f}L{x - ux*z*.7 + nx*z*.75:.1f} {y - uy*z*.7 + ny*z*.75:.1f}L{x - ux*z*.7 - nx*z*.75:.1f} {y - uy*z*.7 - ny*z*.75:.1f}z" fill="{col}"/>')
for r, (head, row) in enumerate(PANELS):
    y0 = r*CH + 6
    s.t(2, y0 + 10, head, 12.5, GR, 600)
    for c, (u, ph_, seq) in enumerate(row):
        v = View(c*CW + 4, y0 + 22, sc, 74.5, 120)
        for rr in ROOM: s.p(v.d(rr), '#e3e4e7', 1)
        for k in BASE: s.p(v.d(G[k]), '#c4c6cb', 1.4)
        pts = []; lens = []
        for q, off in route(seq):
            qq = [(v.X(x), v.Y(y)) for x, y in q]
            if off:
                o = []
                for j, (x, y) in enumerate(qq):
                    a, b = qq[max(0, j - 1)], qq[min(len(qq) - 1, j + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) or 1
                    o.append((x - dy/n*off, y + dx/n*off))
                qq = o
            pts += qq; lens.append(sum(math.dist(a, b) for a, b in zip(qq, qq[1:])))
        col = BL if r < 2 else COL[1]
        s.p('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts), col, 2.6)
        segs = list(zip(pts, pts[1:])); tot = sum(math.dist(a, b) for a, b in segs)
        # in and out on the same track: entry arrow near the junction, exit arrow near the far end, pointing away from each other, so they do not print on top of each other
        fr = (.08, .3, .5, .7, .92) if len(seq[0]) < 3 else (.85*lens[0]/tot, .3, .5, .7, 1 - .15*lens[-1]/tot)
        for f in fr:
            acc = 0
            for a, b in segs:
                d = math.dist(a, b)
                if d and acc + d >= f*tot: arrowhead(a[0] + (b[0] - a[0])*(f*tot - acc)/d, a[1] + (b[1] - a[1])*(f*tot - acc)/d, (b[0] - a[0])/d, (b[1] - a[1])/d, col); break
                acc += d
        lab = f'**{u}**  {ph_}' if u else ph_
        s.t(c*CW + 6, y0 + 22 + 118 + 14, lab, 12, INK)
lead = ('Status: ' + st('proposed') + ' (turning design, paper; simulated). Every move forward and pulled; the polarity change happens with the whole train inside a reversing section.')
body = f'<div style="margin:0 0 2px">{lead}</div>' + s.html()
foot = ('Moves and laps as listed in the turning design, second version (25 December), sections 3.2 and 3.3, drawn on the layout phase map with the hatch 2 triangle leg and the south triangle leg (layout study code). '
        'Light blue: laps that pass no lift (except the last). Plans &plusmn;15 %.')
finish(__file__, land('Paths Through the Triangles and the Wye', body, foot=foot))
