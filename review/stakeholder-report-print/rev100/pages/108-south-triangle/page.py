import os, sys; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H_, '..', '..', 'lib')); sys.path.insert(0, os.path.join(H_, '..', '100-layout-map'))
from rk import *
from g1map import P, ADD, ROOM, metres, View, COL, ph
# plan of the kitchen west side at map scale x 1.75; as-drawn map in grey, the south triangle (layout study leg TS) in blue
c2, c3 = COL[2], COL[3]
s = S(392, 492); v = View(26, 6, 1.85, 470, 282); X, Y = v.X, v.Y
s.add('<clipPath id="c108"><rect x="0" y="0" width="392" height="492"/></clipPath><g clip-path="url(#c108)">')
for r in ROOM: s.p(v.d(r), '#d3d4d7', 2)
s.t(X(625), Y(420), 'kitchen', 12.5, GR, 600, 'middle', 0); s.t(X(520), Y(452), 'offices', 12.5, GR, 600, 'middle', 0)
for k in ('WLOW', 'ARRS'): s.p(v.d(P[k]), '#b9bbc0', 2.2, dash='4 3')
s.p(v.d(P['WB']), c2, 1.6, dash='4 3')
for k in ('NB', 'NA', 'N1', 'WYE', 'WTOP', 'WJ', 'WC'): s.p(v.d(P[k]), COL[ph(k)], 3.2)
s.p(v.d(ADD['S1T']), c2, 3.2); s.p(v.d(ADD['ARRST']), c3, 3.2)
for k in ('WLOWT', 'ARA', 'TSL'): s.p(v.d(ADD[k]), BL, 3.4, dash='7 4')
s.add('</g>')
s.l(X(568), Y(284), X(568), Y(540), BL, .9, '2 3')
for x, y, n, dx, a in ((528, 296, 'WY.W', 0, 'middle'), (608, 296, 'WY.E', 0, 'middle'), (568, 352, 'WY.S', 9, 'start'), (568, 446, 'CS', -9, 'end'), (592, 469.8, 'TS', 0, 'middle'), (568, 500, 'T5', -9, 'end')):
    s.c(X(x), Y(y), 4.6, '#fff', INK, 1.7); s.t(X(x) + dx, Y(y) + (-9 if dx == 0 else 4), n, 12, INK, 600, a)
s.t(X(498), Y(308), 'Fort Langley wye', 12.5, c3, 600, 'middle'); s.t(X(660), Y(290), 'Nelson Line', 12, c2, 600, 'end')
s.t(X(579), Y(400), 'kitchen west side', 12, c2, 600, 'middle', rot=-90); s.t(X(544), Y(392), 'west siding', 12, c2, 400, 'end')
s.t(X(575), Y(508), 'south triangle (proposed)', 12.5, BL, 600); s.t(X(575), Y(508) + 14, 'leg CS to T5: 1.50 m', 12, BL)
s.t(X(660), Y(462), 'kitchen south side', 12, c2, 600, 'end'); s.t(X(492), Y(425), 'to the offices', 12, c3, 600, 'end')
s.dim(X(585), Y(356), X(585), Y(442), '', z=12); s.t(X(597), Y(399), '2.60 m', 12, INK, 600, 'middle', rot=-90)
s.t(X(574), Y(532), 'one line: wye stem and triangle leg', 12, BL, 400)
s.t(X(472), Y(342), 'grey dashed: as drawn today', 12, GR, 400)

why = ul([
    '<b>Both ways, forward, in Phase 3:</b> with the Fort Langley wye alone, trains change their direction of travel one way only. The leg on the line of the wye stem is laid the other way: a train coming down the west side runs straight on into the Port Line and changes its direction of travel there; the same track back the other way.',
    '<b>Laps without the lifts:</b> Port Line, leg, west side and wye make a 34.8 m (114 ft) lap that passes neither A, B nor a hatch: long trains can circle there while a beer is under way.',
    '<b>Power:</b> one more rail-cut place (P-G4, both rails) inside the Port Line reversing section; no third reversing section.',
    '<b>Space:</b> the turnout at the end of the kitchen south side moves 0.17 m east; both its legs get 0.66 m (26 in) radius (0.35 m as sketched on the map today, below the 560 mm (22 in) minimum; to be redrawn); the arrival bend becomes a half circle of 0.99 m (39 in) radius and its lowest point moves 0.24 m towards the suite entry, 0.52 m from the suite wall line.',
    '<b>Site checks:</b> entry door swing, headroom, sprinklers, the wall opening beside the kitchen south side.'])
sim = table(['Simulated, 25 December', 'With the leg', 'Without'], [
    ('Phase 3, 45 arrangements, mean beer delivery time', '&minus;2 s (&minus;6 to +2)', 'base'),
    ('Long trains changed to clockwise within 90 min', '12 of 12, about 9 to 10 min', '&ndash;'),
    ('With the hatch 2 triangle as well', '&minus;12 s (&minus;15 to &minus;8)', 'base')], (220, 150, None))
right = (f'<h2 style="margin:0 0 2px">What it changes</h2>{why}<h2 style="margin:6px 0 2px">Beer delivery time</h2>{sim}'
         '<div style="font-size:12px;color:#6c6d6f;margin-top:2px">Not a clear gain for the beer on its own; its value is that trains can change their direction of travel both ways, and the lap. Price 800 to 970 CAD (middle 890) before tax and shipping, flex track at the rate of 25 December; 75 ft pack price not known yet (coordinator). Night shift: not run for this leg.</div>')
lead = ('Status: ' + st('proposed') + ', Phase 3. A second triangle at the south end of the kitchen west side, where the office line joins, on one line with the Fort Langley wye. '
        'The host confirmed the triangle at this place; the geometry is the coordinator&rsquo;s proposed drawing with the layout study&rsquo;s leg TS, not measured.')
body = f'<div style="margin:0 0 4px">{lead}</div><div class="row" style="gap:16px;align-items:flex-start">{s.html()}<div style="flex:1">{right}</div></div>'
foot = (f'Leg {metres(ADD["TSL"]):.2f} m and the 2.60 m between WY.S and CS calculated from the map path data at 36.1 units per metre; geometry from the layout study code (TS: map 568, 446 to 568, 500; turnout T5 at 568, 500). Plan, &plusmn;15 %, not measured. '
        'Sources: turning design, second version (TS, 25 December); layout study variants, results and prices (25 December); layout phase map.')
finish(__file__, land('South Triangle Aligned With the Fort Langley Wye', body, foot=foot))
