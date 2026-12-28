import os, sys; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H_, '..', '..', 'lib')); sys.path.insert(0, os.path.join(H_, '..', '100-layout-map'))
from rk import *
from g1map import P, ADD, ROOM, ph, metres, View, COL
L = lambda ks: sum(metres(P[k]) for k in ks)
LOOP = ['WW', 'WA', 'WT', 'WQ', 'WX', 'WE', 'N2', 'L2']                     # Phase 1 wellness loop as drawn
LINE = ['E1', 'CM', 'E2', 'NW', 'S1']                                       # host's sketch: hatch 2, kitchen east side, kitchen south side to the south-west corner
WEST = ['WLOW', 'WC', 'WJ', 'WTOP']                                         # page 17: grey strokes beside the kitchen west side, meaning not known (host)
drawn2 = sum(metres(v) for k, v in P.items() if k not in ('L3', 'CR', 'NL') and ph(k) == 2)
line2, west2, s2, east = L(LINE), L(WEST), metres(ADD['S2']), (440 - 277.3)/36.1
OR = '#9a6206'
s = S(560, 300); v = View(4, 4, .655, 74.5, 120); X, Y = v.X, v.Y
for r in ROOM: s.p(v.d(r), '#d3d4d7', 2)
for x, y, t in ((300, 250, 'WORKSTATIONS'), (690, 236, 'LOUNGE'), (276, 486, 'OFFICES'), (720, 400, 'KITCHEN')): s.t(X(x), Y(y), t, 12, '#9b9ca1', 600, 'middle', 0)
for k, d in P.items(): s.p(v.d(d), '#c9cbd0', 2.2)
s.p(v.d(ADD['S2']), OR, 2.6, dash='6 4'); s.p(v.d('M899 277.3 V440'), OR, 2.6, dash='6 4')
for k in LOOP: s.p(v.d(P[k]), COL[1], 3.6)
for k in LINE: s.p(v.d(P[k]), BL, 3.8)
for k in WEST: s.p(v.d(P[k]), BL, 2, dash='3 3')
s.p(v.d('M586 469.8 H566 Q546 469.8 546 490'), BL, 2, dash='3 3')
for (x, y, w, h) in ((796, 134, 8, 27), (878, 273, 27, 8)): s.r(X(x), Y(y), w*.655, h*.655, '#fff', INK, 1.2)
s.c(X(891.4), Y(264), 4, '#fff', INK, 1.6); s.c(X(586), Y(469.8), 4, '#fff', INK, 1.6)
s.t(X(888), Y(258), 'TE', 12, INK, 600, 'end'); s.t(X(872), Y(286), 'hatch 2', 12, INK, 600, 'end')
s.t(X(808), Y(330), 'single track', 12.5, BL, 600, 'end'); s.t(X(808), Y(330) + 14, '(host sketch)', 12, BL, 400, 'end')
s.t(X(770), Y(492) + 4, 'second track (double track option)', 12, OR, 600, 'middle')
s.t(X(560), Y(408), 'page 17: strokes', 12, BL, 400, 'end'); s.t(X(560), Y(408) + 13, 'here, meaning', 12, BL, 400, 'end'); s.t(X(560), Y(408) + 26, 'not known (host)', 12, BL, 400, 'end')
s.t(X(540), Y(500), 'to the offices', 12, BL, 400, 'end'); s.t(X(600), Y(296) - 7, 'kitchen north side', 12, GR, 400)
s.t(X(845), Y(214), 'wellness', 12, COL[1], 600, 'middle'); s.t(X(845), Y(214) + 13, 'loop', 12, COL[1], 600, 'middle')
s.l(X(120), Y(540), X(120 + 36.1*5), Y(540), INK, 1.3); s.t(X(120 + 36.1*2.5), Y(540) - 4, '5 m (16 ft)', 12, INK, 400, 'middle')

NS = '<span style="color:#c8102e">not simulated yet</span>'
heads = ['', 'As drawn: kitchen loop', 'Single track (host sketch)', 'Double track with handover']
rows = [('Route in Phase 2', 'loop round the kitchen, joined to the wellness loop at both ends', 'one line from hatch 2 down the kitchen east side, along the south side to the south-west corner', 'as drawn, plus a second track along the kitchen south and east sides'),
        ('Track added, Phase 2', f'{drawn2:.1f} m ({drawn2*3.2808:.0f} ft)', f'{line2:.1f} m ({line2*3.2808:.0f} ft); west side: not known (host)', f'{drawn2:.1f} + {s2:.1f} (south, drawn) + {east:.1f} m (east, not drawn)'),
        ('Trains pass', 'bypass at A; west siding', 'bypass at A only', 'along the whole kitchen south-east'),
        ('Change of direction', 'lounge triangle; hatch 2 triangle (proposed)', 'wellness loop at the north end; south end not designed', 'as drawn'),
        ('Handover', '&ndash;', '&ndash;', 'not described in any source yet (host)'),
        ('Beer delivery time', 'simulated (next page)', NS, 'south second track alone: simulated 25 December, &minus;3 s (&minus;6 to 0) with the west siding left out (next page); east side and handover: ' + NS)]
why = ul([
    '<b>Less track:</b> the single line drops the kitchen north side and the west side: fewer turnouts, huts and shelf.',
    '<b>Fewer places to pass:</b> beer trains and long trains share one track from hatch 2 to the south-west corner; the long train must clear it before the beer needs it.',
    '<b>Double track, layout study:</b> second track S2 beside the kitchen south side, 9.3 m (31 ft), 2 turnouts (drawn here).',
    '<b>Double track, turning design:</b> about 6.7 m (22 ft) with two turnouts there, not placed on the plan, space not checked. Cure for the Phase 2 limit that only one place takes the 20-car freight; advised only if that freight must change its direction of travel while both beer trains are out.',
    '<b>Night shift:</b> no job for either version has run yet.'])
lead = ('Status: ' + st('proposed') + '. Versions without the double track, as read from the host&rsquo;s sketches on sample pages 17, 24, 45 and 149 (27 December): '
        'single track round the wellness room, through hatch 2, down the kitchen east side and along the kitchen south side to the south-west corner. To be confirmed.')
body = (f'<div style="margin:0 0 4px">{lead}</div><div class="row" style="gap:14px;align-items:flex-start">{s.html()}<div style="flex:1"><h2 style="margin:0 0 2px">What it changes</h2>{why}</div></div>'
        f'<div style="margin-top:4px">{table(heads, rows, (130, 250, 270, None))}</div>'
        '<div style="font-size:12px"><b>Why it matters:</b> the host asked for these versions to be compared (sample pages 17, 24, 45); the choice sets the track to be bought, the places where trains can pass and so the beer delivery time.</div>')
foot = ('Lengths calculated from the map path data at 36.1 units per metre (curves &plusmn;15 %); east-side second track: hatch 2 wall line to the south-east corner, not drawn in any source. '
        'Sources: layout phase map; layout study variants (kitchen south second track); turning design, section 3.7 (second long track); host sketches of 27 December; night shift job list (no single-track or handover job).')
finish(__file__, land('Layout Without Double Track', body, foot=foot))
