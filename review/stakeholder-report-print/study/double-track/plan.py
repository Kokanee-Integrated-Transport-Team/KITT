"""plan.py: draws plan.svg and plan.png, the double track with handover as proposed in design.md (paper only, not measured).
Geometry: geom.py (layout 'DT'); outline: g1map.ROOM (page 100); reversing districts and gaps: polarity_dt.py (7 gaps, clean).
Map units at 36.1 per metre; curves are sketches, +-15 %."""
import os, sys, math, io
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import geom, g1map, polarity_dt as pol
U = 36.1; L = geom.layout('DT')
W, HT = 1800, 1130
v = g1map.View(30, 96, 2.0, 74.5, 112); X, Y = v.X, v.Y
INK, GREY, BLUE, RED, WIN, PORT = '#2b2c30', '#8c8d91', '#0000dd', '#d8121f', '#59b8e8', '#f08519'
out = []
def add(s): out.append(s)
def path(d, col, w, op=1, dash='', cap='round'):
    add(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-opacity="{op}" stroke-linecap="{cap}" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
def text(x, y, s, size=14, col=INK, wt=400, anchor='start', rot=0):
    tr = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot else ''
    add(f'<text x="{x:.1f}" y="{y:.1f}" font-family="Arial, Helvetica, sans-serif" font-size="{size}" fill="{col}" font-weight="{wt}" text-anchor="{anchor}"{tr}>{s}</text>')
def line(x1, y1, x2, y2, col=INK, w=1):
    add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}"/>')
def circ(x, y, r, fill, col, w=1.6): add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{col}" stroke-width="{w}"/>')
def ftin(m):
    i = round(m / .0254); f, r = divmod(i, 12)
    return f'{i} in' if i < 48 else f'{f} ft' + (f' {r} in' if r else '')
def lab(m): return f'{m:.2f} m ({ftin(m)})'

add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{HT}" viewBox="0 0 {W} {HT}"><rect width="{W}" height="{HT}" fill="#ffffff"/>')
text(30, 40, 'Double track with handover: proposed geometry (study, PROPOSED, nothing measured)', 24, INK, 600)
text(30, 66, 'Second track B inside the kitchen east and south sides, crossover X1 near hatch 2, crossover X2 near the kitchen west wall. '
     'Lengths from the map path data at 36.1 units per metre, curves +-15 %.', 14, INK)
for r in g1map.ROOM: path(v.d(r), '#c9cacd', 2.5, cap='butt')
for x, y, t in ((300, 250, 'WORKSTATIONS'), (690, 236, 'LOUNGE'), (846, 230, 'WELLNESS'), (846, 241, 'ROOM'), (276, 486, 'OFFICES AND BOARDROOM'), (735, 360, 'KITCHEN'), (521, 546, 'ARRIVAL')):
    text(X(x), Y(y), t, 15, '#9b9ca1', 600, 'middle')

# reversing districts (bands behind the track), from polarity_dt with the seven gaps
gaps = {**pol.WG, 'W-G3': ('N2a', (877, 293)), **pol.PG, 'P-G3': ('ARRS', (556, 472))}
G, cuts = pol.pieces(L, gaps); J = pol.joints(G, [c[2] for c in cuts.values()]); C, comp, lens = pol.districts(G, J, gaps, cuts)
win = comp['WE']; port = comp['UT']
for k, p in G.items():
    d = 'M' + 'L'.join(f'{X(a):.1f} {Y(b):.1f}' for a, b in p)
    if comp[k] == win: path(d, WIN, 13, .35)
    if comp[k] == port: path(d, PORT, 13, .30)
# track
NEW = {'B1', 'B2', 'B3', 'XD1', 'XD2'}
for k, d in L.items():
    if k in NEW or k == 'L3': continue
    path(v.d(d), GREY, 3.4)
path(v.d(L['L3']), GREY, 3.4)
for k in NEW: path(v.d(L[k]), BLUE, 3.6)
CORNER_A = L['S1a'].split(' H')[0]                                      # redrawn corner of track A (geom.py, S1a up to its straight)
path(v.d(CORNER_A), INK, 3.6)
# turnouts
TO = {'T2': (geom.XT2, 296), 'X1 (B)': (geom.XB, geom.YX1B), 'X1 (A)': (891.4, geom.YX1A), 'X2 (A)': (geom.XX2A, 469.8), 'X2 (B)': (geom.XX2B, geom.YB)}
OLD = [(891.4, 264), (804, 147.5), (868, 147.5), (725, 296), (796, 296), (760.5, 262), (608, 296), (528, 296), (568, 352), (452, 386.2), (180, 386.2), (180, 296), (463, 296)]
for x, y in OLD: circ(X(x), Y(y), 4.2, '#fff', GREY)
for (x, y) in TO.values(): circ(X(x), Y(y), 4.6, '#fff', BLUE, 2)
# gaps
for g, (s, (x, y)) in gaps.items():
    (px, py), (ux, uy) = g1map.at(L[s] if s in L else L[s], 0) if False else ((x, y), (0, 0))
    q = pol.poly(L[s]); i = min(range(len(q) - 1), key=lambda j: math.dist(q[j], (x, y))); a, b = q[i], q[i + 1]
    dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) or 1; nx, ny = -dy / n, dx / n
    line(X(x) - nx * 9, Y(y) - ny * 9, X(x) + nx * 9, Y(y) + ny * 9, RED, 3.2)
# hatches and the kitchen west wall opening
for (x, y, w, h) in ((796, 134, 8, 27), (878, 273, 27, 8)): add(f'<rect x="{X(x):.1f}" y="{Y(y):.1f}" width="{w*2:.1f}" height="{h*2:.1f}" fill="#fff" stroke="{INK}" stroke-width="1.4"/>')
text(X(790), Y(172), 'hatch 1', 14, INK, 600, 'end'); text(X(876), Y(270.5), 'hatch 2', 14, INK, 600, 'end')

# ---- labels: north end
text(X(838), Y(318), 'T2 (turnout on N2)', 13, BLUE, 600, 'end'); line(X(838), Y(315), X(geom.XT2) - 5, Y(296) + 4, BLUE)
text(X(838), Y(333), f'north curve of B, radius {lab(geom.R_N/U)}', 13, BLUE, 400, 'end'); line(X(838), Y(330), X(864), Y(308), BLUE)
text(X(870), Y(352), 'crossover X1', 13, BLUE, 600, 'end'); text(X(870), Y(366), f'{lab(geom.metres(L["XD1"]))}', 13, BLUE, 400, 'end'); line(X(871), Y(356), X(886), Y(358), BLUE)
text(X(883), Y(258), 'TE', 13, INK, 600, 'end')
text(X(900), Y(302), 'W-G4', 12, RED, 600); text(X(869), Y(289.5), 'W-G3', 12, RED, 600, 'end')
text(X(755), Y(282), 'W-G1', 12, RED, 600, 'end'); text(X(774), Y(282), 'W-G2', 12, RED, 600)
text(X(910), Y(452), 'corner of A', 12, '#5a5b60', 600, 'start'); text(X(910), Y(460), 'redrawn,', 12, '#5a5b60', 400, 'start'); text(X(910), Y(468), '0.86 m (34 in)', 12, '#5a5b60', 400, 'start')
text(X(910), Y(402), 'C (kitchen', 13, INK, 600, 'start'); text(X(910), Y(411), 'east wall):', 13, INK, 400, 'start'); text(X(910), Y(420), 'on track A,', 13, INK, 400, 'start'); text(X(910), Y(429), 'south of X1', 13, INK, 400, 'start')
text(X(866), Y(392), 'track A', 13, '#5a5b60', 600, 'end'); line(X(866), Y(390), X(891.4) - 2, Y(395), '#5a5b60')
text(X(874), Y(412), 'track B, centres 0.25 m (10 in)', 13, BLUE, 600, 'end'); text(X(874), Y(421), 'from track A', 13, BLUE, 400, 'end'); line(X(874), Y(410), X(882.4) - 2, Y(408), BLUE)
text(X(856), Y(445), f'corner radius {lab(geom.R_C/U)}', 12, BLUE, 400, 'end'); line(X(856), Y(443), X(866), Y(452), BLUE)
text(X(910), Y(318), 'hatch 2', 12, INK, 600); text(X(910), Y(326), 'triangle:', 12, INK, 600); text(X(910), Y(334), 'TE, T2, X1', 12, INK, 400)
# ---- labels: south side and south-west end
mid = (geom.XX2B + 860.4) / 2
text(X(700), Y(400), f'track B: {lab(geom.metres(L["B1"]) + geom.metres(L["B2"]) + geom.metres(L["B3"]))}, T2 to the kitchen west side', 13, BLUE, 600, 'middle')
text(X(700), Y(409), f'{lab(geom.metres(L["B2"]))} of it between the crossovers', 13, BLUE, 400, 'middle')
text(X(640), Y(480.5), 'crossover X2', 13, BLUE, 600, 'middle'); text(X(640), Y(489), lab(geom.metres(L['XD2'])), 13, BLUE, 400, 'middle')
text(X(611), Y(433), 'B joins the kitchen', 13, BLUE, 600, 'start'); text(X(611), Y(442), f'west side, radius {lab(geom.R_C/U)}', 13, BLUE, 400, 'start'); line(X(610), Y(445), X(577), Y(452), BLUE)
text(X(605), Y(438), 'kitchen west wall', 12, '#5a5b60', 400, 'start', -90)
text(X(548), Y(470), 'P-G3', 12, RED, 600, 'end'); text(X(556), Y(296.5) - 8 / 2, '', 12)
text(X(574), Y(290), 'P-G1', 12, RED, 600); text(X(556), Y(318), 'P-G2', 12, RED, 600, 'end')
text(X(612), Y(518), 'removed against the layout as drawn: turnout TS at the end of S1, the west siding (WB) and its turnouts CS and CN;', 12, INK, 400)
text(X(612), Y(527), 'the Creston and Nelson sidings cannot be built inside track B. The south-east corner of track A is redrawn (0.86 m, 34 in).', 12, INK, 400)
# ---- loops
text(X(640), Y(188), 'north end: wellness room loop (Windermere Line)', 14, '#1a7fb5', 600, 'middle')
text(X(640), Y(199), 'Windermere district, reversing section: W-G1 to W-G4 (as drawn)', 13, '#1a7fb5', 400, 'middle')
text(X(110), Y(282), 'south end: office loop (BC Rail Port Line)', 14, '#c0600a', 600)
text(X(110), Y(270), 'Port district, reversing section: P-G1 to P-G3 (as drawn)', 13, '#c0600a', 400)
text(X(556), Y(287) - 14, 'Fort Langley wye', 13, INK, 600, 'end'); text(X(722), Y(310), 'lounge triangle', 13, INK, 600, 'end')
# ---- legend and scale
y0 = 1010
path(f'M30 {y0} H70', GREY, 3.4); text(80, y0 + 5, 'track as drawn', 13)
path(f'M230 {y0} H270', BLUE, 3.6); text(280, y0 + 5, 'added: track B, crossovers X1 and X2', 13)
circ(560, y0, 4.6, '#fff', BLUE, 2); text(572, y0 + 5, 'added turnout (5)', 13)
circ(720, y0, 4.2, '#fff', GREY); text(732, y0 + 5, 'turnout as drawn', 13)
line(880, y0 - 9, 880, y0 + 9, RED, 3.2); text(892, y0 + 5, 'reversing rail gap, both rails (turning-design.md 2.2)', 13)
path(f'M1290 {y0} H1330', INK, 3.6); text(1340, y0 + 5, 'track A, corner redrawn, 0.86 m (34 in)', 13)
path(f'M30 {y0+28} H70', WIN, 13, .35); text(80, y0 + 33, 'Windermere district (reversing section)', 13)
path(f'M380 {y0+28} H420', PORT, 13, .30); text(430, y0 + 33, 'Port district (reversing section)', 13)
text(700, y0 + 33, 'No gap at X1 or X2: the two districts of the layout as drawn break every cycle of joined sections that would join opposite rails (polarity_dt.py).', 13)
line(X(640), Y(548), X(640 + U * 5), Y(548), INK, 1.6); text(X(640 + U * 2.5), Y(548) - 6, '5 m (16 ft)', 13, INK, 400, 'middle')
text(30, y0 + 70, 'Sources: layout-map/index.html line 202 (track as drawn); study/layout-study/variants.py (spacing of S2, 9 map units); study/turning/turning-design.md '
     '(gap places, 0.91 m advised for 85 ft cars); host minimum radius 610 mm (24 in), D-825 (2). Line names: present names only (D-827 (3)).', 12, '#5a5b60')
text(30, y0 + 88, 'Not measured on site: hatch 2 corner, door swing, shelf width, kitchen west wall opening (650 mm, page 100), position of C along the east wall.', 12, '#5a5b60')
add('</svg>')
svg = '\n'.join(out); io.open(os.path.join(H, 'plan.svg'), 'w', encoding='utf-8').write(svg)
import fitz
doc = fitz.open(stream=svg.encode('utf-8'), filetype='svg'); pix = doc[0].get_pixmap(matrix=fitz.Matrix(1, 1)); pix.save(os.path.join(H, 'plan.png'))
print('plan.svg, plan.png', pix.width, pix.height)
