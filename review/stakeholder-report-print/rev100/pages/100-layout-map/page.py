import os, sys, re, io, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
# Track from the layout map (layout-map/index.html line 202, phase sets line 206), 36.1 map units per metre
MAPF = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', '..', 'layout-map', 'index.html'))
src = io.open(MAPF, encoding='utf-8').read(); i0 = src.index('const P={N1:'); P = dict(re.findall(r"(\w+):'(M[^']+)'", src[i0:src.index('};', i0)]))
KIT = set('N1 L1 L3 E1 E2 CM CR NW NL S1 WLOW WC WB WJ WTOP'.split()); OFF = set('ARRS SM SS UT NM NS NB NA WYE'.split())
ph = lambda k: 3 if k in OFF else 2 if k in KIT else 1
def length(d):  # as layout_map_figure.py: straight lines, quadratic and cubic curves, one half-circle arc
    n = [float(v) if v[-1] not in 'MHVQLCA' else v for v in re.findall(r'[MHVQLCA]|-?[\d.]+', d)]; x = y = s = 0.0; i = 0; c = ''
    while i < len(n):
        if isinstance(n[i], str): c = n[i]; i += 1
        if c in 'ML': q = (n[i], n[i + 1]); s += math.dist((x, y), q) if c == 'L' else 0; x, y = q; i += 2; c = 'L' if c == 'M' else c
        elif c == 'H': s += abs(n[i] - x); x = n[i]; i += 1
        elif c == 'V': s += abs(n[i] - y); y = n[i]; i += 1
        elif c == 'A': s += math.pi * n[i]; x, y = n[i + 5], n[i + 6]; i += 7
        else:
            k = 2 if c == 'Q' else 3; pt = [(x, y)] + [(n[i + 2*j], n[i + 2*j + 1]) for j in range(k)]; i += 2*k; last = pt[0]
            for m in range(1, 201):
                t = m/200; w = pt
                while len(w) > 1: w = [((1 - t)*a[0] + t*b[0], (1 - t)*a[1] + t*b[1]) for a, b in zip(w, w[1:])]
                s += math.dist(last, w[0]); last = w[0]
            x, y = pt[-1]
    return s
cum = [sum(length(v) for k, v in P.items() if k not in ('L3', 'CR', 'NL') and ph(k) <= n)/36.1 for n in (1, 2, 3)]
C = {1: '#1a9fd8', 2: '#0000dd', 3: '#f08519'}
x0, y0, sc = 70, 114, .92
def tr(d):
    out, nums = [], re.findall(r'[MHVQLCA]|-?[\d.]+', d); cmd = ''; j = 0
    for t in nums:
        if t in 'MHVQLCA': cmd = t; out.append(t); j = 0; continue
        v = float(t)
        if cmd == 'H': out.append(f'{(v - x0)*sc:.1f}')
        elif cmd == 'V': out.append(f'{(v - y0)*sc:.1f}')
        elif cmd == 'A': out.append(f'{v*sc:.1f}' if j in (0, 1) else t if j in (2, 3, 4) else f'{((v - x0) if j == 5 else (v - y0))*sc:.1f}'); j += 1
        else: out.append(f'{((v - x0) if j % 2 == 0 else (v - y0))*sc:.1f}'); j += 1
    r = ''
    for t in out: r += t if t in 'MHVQLCA' else (',' if r and r[-1] not in 'MHVQLCA' else '') + t
    return r
X = lambda x: (x - x0)*sc; Y = lambda y: (y - y0)*sc
s = S(774, 408)
s.p(tr('M478 554.5H74.5V120H907.2V495.1H601V484M601 455V348.8'), '#d3d4d7', 2.4); s.p(tr('M74.5 554.5V405H478V554.5'), '#d3d4d7', 2.4); s.p(tr('M800.1 120V277.3H907.2'), '#d3d4d7', 2.4)
for x, y, t in ((340, 346, 'WORKSTATIONS'), (690, 250, 'LOUNGE'), (845, 236, 'WELLNESS'), (845, 250, 'ROOM'), (276, 486, 'OFFICES AND BOARDROOM'), (610, 528, 'ARRIVAL'), (712, 392, 'KITCHEN')):
    s.t(X(x), Y(y), t, 12, '#9b9ca1', 600, 'middle', 0)
for n in (3, 2, 1):
    for k, v in P.items():
        if k in ('CR', 'NL') or ph(k) != n: continue
        s.p(tr(v), C[n], 3.6)
for k in ('CR', 'NL'): s.p(tr(P[k]), C[2], 2.2, dash='5 4')
for (x, y, w, h) in ((796, 134, 8, 27), (878, 273, 27, 8)): s.r(X(x), Y(y), w*sc, h*sc, '#fff', INK, 1.4)
s.t(X(792), Y(152), 'hatch 1', 12, INK, 600, 'end'); s.t(X(874), Y(292), 'hatch 2', 12, INK, 600, 'end')
# turnouts: in use (white), roughed in for the next phase (red centre); positions from the map paths
used1 = [(804, 147.5), (868, 147.5)]; rough1 = [(725, 296), (796, 296), (760.5, 262), (891.4, 264)]
rough2 = [(586, 469.8), (608, 296), (568, 352), (528, 296)]; used2 = [(568, 446), (568, 358)]
used3 = [(452, 386.2), (180, 386.2), (180, 296), (463, 296)]
for pts, n, r in ((used1, 1, 0), (rough1, 1, 1), (used2, 2, 0), (rough2, 2, 1), (used3, 3, 0)):
    for x, y in pts:
        s.c(X(x), Y(y), 4.2, '#fff', C[n], 1.8)
        if r: s.c(X(x), Y(y), 1.8, RD, RD, 0)
s.t(X(806), Y(140), 'FW', 12, INK, 400); s.t(X(868), Y(147.5) - 8, 'FE', 12, INK, 400, 'middle')
s.t(X(725), Y(296) + 18, 'TW', 12, INK, 400, 'middle'); s.t(X(796), Y(296) + 18, 'TL', 12, INK, 400, 'middle'); s.t(X(754), Y(262) + 4, 'TN', 12, INK, 400, 'end'); s.t(X(897), Y(262), 'TE', 12, INK)
for x, y, t in ((828, 122.6, 'A'), (868, 205, 'B')):
    s.r(X(x), Y(y), 16*sc, 15*sc, '#e4f4fc', C[1], 1.6); s.t(X(x + 8), Y(y) + 11, t, 12, INK, 600, 'middle', 0)
s.r(X(294), Y(389.5), 16*sc, 15*sc, '#fef1e2', C[3], 1.6); s.t(X(302), Y(389.5) + 11, 'D', 12, INK, 600, 'middle', 0)
s.r(X(572), Y(393.5), 15*sc, 15*sc, '#fff', GR, 1.2, 0, '3 2'); s.t(X(579.5), Y(393.5) + 11, 'C', 12, INK, 600, 'middle', 0)
s.t(X(760), Y(333), 'lounge triangle', 12, C[1], 600, 'middle'); s.t(X(548), Y(330), 'Fort Langley wye', 12, C[2], 600, 'end')
s.t(X(866), Y(372), 'Creston', 12, C[2], 400, 'end'); s.t(X(866), Y(428), 'Nelson', 12, C[2], 400, 'end'); s.t(X(866), Y(440) + 2, '(optional)', 12, C[2], 400, 'end')
s.t(X(755), Y(215), 'Windermere Line', 12.5, C[1], 600, 'end'); s.t(X(800), Y(462), 'Nelson Line', 12.5, C[2], 600); s.t(X(130), Y(280), 'BC Rail Port Line', 12.5, C[3], 600)
s.l(X(700), Y(545), X(700 + 36.1*5), Y(545), INK, 1.4); s.t(X(700 + 36.1*2.5), Y(545) - 4, '5 m (16 ft), map scale', 12, INK, 400, 'middle')

key = ('<div style="font-size:12px;line-height:15px">'
       + ''.join(f'<div><span style="display:inline-block;width:26px;height:4px;background:{C[n]};vertical-align:middle;margin-right:6px"></span>Phase {n}: {t}</div>' for n, t in ((1, 'Windermere Line'), (2, 'Nelson Line'), (3, 'BC Rail Port Line')))
       + '<div style="margin-top:4px">White circle: turnout in use. Red centre: laid, roughed in for the next phase; signals red towards it.</div>'
       + '<div style="margin-top:4px">Dashed: Creston, Nelson, C: options only.</div>'
       + '<div style="margin-top:4px">Each phase includes the phases before it.</div></div>')
side = (key + '<h2 style="margin-top:8px">Status</h2>' + ul([
    f'Planning drawing {st("designed")}; programs refuse a planned layout.',
    f'Hatch 2 arrangement, triangle, wye {st("proposed")}.',
    f'6 large turnouts {st("bought")}, not assigned.',
    'Lengths: estimates, to be confirmed on site.']))
heads = ['', 'Phase 1', 'Phase 2', 'Phase 3']
rows = [('Adds', 'loop through the wellness room; fridge, loading A, unloading B; both wall hatches', 'loop around the kitchen; siding at C', 'loop past the offices; Fort Langley wye; unloading at D'),
        ('Track, estimated', f'{cum[0]:.0f} m ({cum[0]*3.2808:.0f} ft)', f'{cum[1]:.0f} m ({cum[1]*3.2808:.0f} ft)', f'{cum[2]:.0f} m ({cum[2]*3.2808:.0f} ft)'),
        ('Turnouts laid; in use; roughed in', '6; 2; 4', '12; 8; 4', '16; 16; 0'),
        ('Blocks (one tag reader each); routes', '5; 1', '10; 2', '16; 6'),
        ('Trains; longest, estimated', 'BEER-01, FREIGHT-01 with 6 box cars; 1.8 m', 'adds BEER-02; FREIGHT-01 with 20 cars; 5.1 m', 'adds PASS-01; 5.1 m'),
        ('Wall openings', 'hatch 1 and hatch 2, motorized', 'framed passage, kitchen west wall, 650 mm wide', 'not known'),
        ('Track supports (designed)', '11 frames (H1 to H3, R1 to R8), 52 anchors', 'adds H4 to H9, R9 to R12', 'type H at every beam'),
        ('Turning trains (proposed)', 'only if the triangle and 3.2 m of N1 are used from the start', 'adds W-G4; turn-back leg TB for both ways', 'second reversing section at the wye; leg TS')]
body = (f'<div class="row" style="gap:14px;align-items:flex-start">{s.html()}<div style="flex:1">{side}</div></div>'
        f'<div style="margin-top:4px">{table(heads, rows, (210, 240, 240, None))}</div>')
foot = ('Track lengths calculated for this page from the map path data at 36.1 units per metre (curves sketched, &plusmn;15 %); same method as the map page. '
        'Sources: layout phase map of 26 December; planned layout files on the main branch; host decisions of 24 and 25 December (phases, triangle, bypass, siding at C, wye); expense record (turnouts in hand).')
finish(__file__, land('Layout Plan by Phase', body, foot=foot))
