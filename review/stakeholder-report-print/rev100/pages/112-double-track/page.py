import os, sys; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H_, '..', '..', 'lib')); sys.path.insert(0, os.path.join(H_, '..', '100-layout-map'))
from rk import *
from g1map import ROOM, View, COL, subpaths
sys.path.insert(0, os.path.join(H_, '..', '..', '..', 'study', 'double-track'))
import geom                                                                    # double track study: paths of layout 'DT' (design.md section 1), read only
L = geom.layout('DT')
NEW = ('B1', 'XD1', 'B2', 'XD2', 'B3')                                         # track B and the two crossover diagonals, proposed
TRA = ('E1', 'CM', 'E2', 'NW', 'S1a', 'S1b')                                   # track A (S1a: south-east corner redrawn at 0.86 m)
WIN = ('WW', 'WA', 'WT', 'WQ', 'WX', 'WE')                                     # wellness room loop (Windermere Line)
PORT = ('ARRS', 'SM', 'SS', 'UT', 'NM', 'NS', 'NB', 'NA', 'WYE')               # office loop (BC Rail Port Line)
GAPS = {'W-G1': ('L1', (751, 288)), 'W-G2': ('L2', (770, 288)), 'W-G3': ('N2a', (877, 293)), 'W-G4': ('E1', (891, 299)),
        'P-G1': ('NA', (568, 296)), 'P-G2': ('WYE', (563, 312)), 'P-G3': ('ARRS', (556, 472))}   # polarity_dt.py lines 184, 185 and plan.py line 35 (W-G3, P-G3)
OR = COL[3]
W0, H0 = 470, 238
s = S(W0, H0); v = View(2, 0, .565, 108, 128); X, Y = v.X, v.Y
s.add(f'<clipPath id="c112"><rect x="0" y="0" width="{W0}" height="{H0}"/></clipPath><g clip-path="url(#c112)">')
for r in ROOM: s.p(v.d(r), '#d3d4d7', 2)
for x, y, t in ((300, 232, 'WORKSTATIONS'), (655, 250, 'LOUNGE'), (300, 486, 'OFFICES'), (735, 372, 'KITCHEN')): s.t(X(x), Y(y), t, 12, '#9b9ca1', 600, 'middle', 0)
for k, d in L.items():
    if k in NEW or k in TRA or k == 'L3': continue
    s.p(v.d(d), COL[1] if k in WIN else OR if k in PORT else '#b9bbc0', 2.4 if (k in WIN or k in PORT) else 2)
for k in TRA: s.p(v.d(L[k]), '#5a5c61', 2.6)
for k in NEW: s.p(v.d(L[k]), BL, 2.6)
s.add('</g>')
for n, (k, (gx, gy)) in GAPS.items():                                          # rail gap: tick across the track at its map point
    pp = [p for q in subpaths(L[k]) for p in q]; i = min(range(len(pp)), key=lambda j: (pp[j][0]-gx)**2 + (pp[j][1]-gy)**2)
    a, b = pp[max(i-1, 0)], pp[min(i+1, len(pp)-1)]; dx, dy = b[0]-a[0], b[1]-a[1]; m = (dx*dx + dy*dy)**.5 or 1
    s.l(X(gx) - dy/m*5, Y(gy) + dx/m*5, X(gx) + dy/m*5, Y(gy) - dx/m*5, RD, 2.4)
s.c(X(891.4), Y(264), 3.2, '#fff', INK, 1.4)
for x, y in ((geom.XT2, 296), (geom.XB, geom.YX1B), (geom.XA, geom.YX1A), (geom.XX2A, geom.YA), (geom.XX2B, geom.YB)): s.c(X(x), Y(y), 3.4, '#fff', BL, 1.6)
s.r(X(895), Y(404), 7, 7, '#fff', INK, 1.3)
s.t(X(886), Y(260), 'TE', 12, INK, 600, 'end'); s.t(X(846), Y(291), 'T2', 12, BL, 600, 'end')
s.t(X(874), Y(362), 'X1', 12, BL, 600, 'end'); s.t(X(640), Y(490), 'X2', 12, BL, 600, 'middle')
s.t(X(874), Y(424), 'track B', 12, BL, 600, 'end'); s.t(X(906), Y(470) + 14, 'track A', 12, '#5a5c61', 600, 'end')
s.t(X(910), Y(404) + 9, 'C', 12, INK, 600)
s.t(X(728), Y(170), 'wellness room loop', 12, COL[1], 600, 'end'); s.t(X(728), Y(170) + 13, '(Windermere Line)', 12, COL[1], 400, 'end')
s.t(X(130), Y(440), 'office loop', 12, OR, 600); s.t(X(130), Y(440) + 13, '(BC Rail Port Line)', 12, OR, 400)
s.t(X(548), Y(278), 'Fort Langley wye', 12, INK, 600, 'end'); s.t(X(738), Y(324), 'lounge triangle', 12, INK, 400, 'middle')
s.t(X(160), Y(200), 'red: rail gaps, the 7 of the layout as drawn', 12, RD, 400)
s.l(X(640), Y(532), X(640 + 36.1*5), Y(532), INK, 1.3); s.t(X(640 + 36.1*2.5), Y(532) - 4, '5 m (16 ft)', 12, INK, 400, 'middle')

why = ul([
    '<b>Track B:</b> 13.88 m (45 ft 7 in) inside the kitchen east and south sides, from turnout T2 just outside hatch 2 to the kitchen west side; centres 0.249 m (10 in) as drawn.',
    '<b>Handover:</b> crossovers X1 and X2, two turnouts each, 1.47 m (4 ft 10 in) drawn. Long trains stand on B; beer trains use A, where C stands, south of X1.',
    '<b>Power (safety):</b> the two reversing sections and seven rail gaps of the layout as drawn are enough; no gap at X1, X2 or T2. The crossovers join rails of the same polarity; gaps on the crossover diagonals alone would leave a short circuit.',
    '<b>Taken out:</b> turnout TS and the west siding; the Creston and Nelson sidings cannot be built. The hatch 2 triangle becomes TE, T2, X1.',
    '<b>Simulated on a near model</b> (the harness has no crossover): 0 unsafe and 0 stuck in 9,540 runs.'])

dt = 'Double track with handover'
rows = [('Track in all, Phase 1 to 3', '93.95 m (308 ft)', '97.32 m (319 ft), 3.37 m more', '106.52 m (349 ft 6 in), 12.57 m (41 ft) more'),
        ('Turnouts, Phase 1 / 2 / 3', '6 / 12 / 16', '6 / 14 / 20', '6 / 14 / 18'),
        ('Reversing sections; rail gaps', '2; 7', '2; 8', '2; 7, none at X1, X2 or T2'),
        ('Where trains pass', 'bypass at A, office and west sidings', 'as drawn, plus the leg TB', 'as drawn without the west siding, plus the double track'),
        ('Where trains change direction', 'lounge triangle, wye: one way each', 'both ways, at hatch 2 and south', 'both ways at hatch 2; south: the wye, one way'),
        ('Beer delivery time, Phase 2 mean', '186.3 s (181.6 to 190.9)', '175.6 s (170.6 to 180.4)', '180.0 s (174.4 to 185.6); +4.4 s (+0.9 to +8.0)'),
        ('Phase 3 mean; slow tenth', '325.4 s (305.5 to 347.7); 615 s', '273.0 s (259.4 to 287.4); 463 s', '262.6 s (250.3 to 276.7); 413 s; &minus;10.3 s (&minus;18.4 to &minus;2.3)'),
        ('Phase 3 mean, final dispatcher', '95.0 s (85.8 to 104.6)', '93.3 s (84.6 to 102.6)', '91.1 s (82.9 to 99.4); &minus;2.3 s (&minus;7.9 to +1.8)'),
        ('Long trains, Phase 3: full laps', '3.43 / 3.34 per hour', '0.00 / 0.00', '0.00 / 0.00'),
        ('Kitchen south laps; standing', '3.34 / 3.20 per hour; 24 %', '2.98 / 3.00; 12 %', '4.41 / 4.24; 10 %'),
        ('Price, Phase 2, CAD', '12,650 to 15,820 (middle 14,235)', '13,456 to 16,829 (15,142)', '13,813 to 17,287 (15,550)'),
        ('Price, Phase 3, CAD', '17,510 to 23,110 (middle 20,310)', '19,120 to 25,094 (22,107)', '18,673 to 24,577 (21,625)')]
tab = table(['', 'As drawn', 'Two short links', dt], rows, (196, 200, 196, None))
nk = ('<b>Not known:</b> what the host means by &ldquo;handover&rdquo; (host); real track centres and crossover length (coordinator, test table); position of C (host, site visit); '
      'hatch 2 corner and the kitchen west wall passage (site visit); shelf and supports (track supports designer); signal aspect over a crossover (signal designer); '
      'beer delivery time with real crossovers (dispatcher builder); which dispatcher, and a loaded beer train waiting at E (host, dispatcher builder); price of joiners, roadbed, masts (coordinator).')
note = ('Signed figures: against the two short links; 99 % ranges. Long trains: FREIGHT-01 / PASS-01. Arrival link can be added (2 turnouts, about 810 to 980 CAD, not simulated).')
lead = ('Status: ' + st('proposed') + ' (simulated). Studied at the host&rsquo;s request against the two short links. &ldquo;Handover&rdquo; is not defined by the host; here the dispatcher moves a train '
        'from one track to the other at a crossover. Each end loop joins the double track with one end on each track. Paper only: nothing measured, built or bought.')
body = (f'<div style="margin:0 0 4px">{lead}</div><div class="row" style="gap:14px;align-items:flex-start">{s.html()}<div style="flex:1"><h2 style="margin:0 0 2px">What it changes</h2>{why}</div></div>'
        f'<div style="margin-top:2px">{tab}</div><div style="font-size:12px;color:#6c6d6f;margin-top:-4px">{note}</div><div style="font-size:12px;margin-top:3px">{nk}</div>'
        '<div style="font-size:12px;margin-top:3px"><b>Why it matters:</b> against the two short links the double track adds 9.20 m (30 ft) of track and needs 2 fewer turnouts in Phase 3; '
        'it is 10.3 s faster in Phase 3 on one dispatcher, with no measurable difference on the other, and 4.4 s slower in Phase 2. The dispatcher chosen decides whether it saves beer delivery time.</div>')
foot = ('Lengths from the map path data at 36.1 units per metre (curves &plusmn;15 %); geometry proposed, not measured. Two beer trains; design-stage dispatcher unless stated; prices before tax and shipping. '
        'Sources: double track study, design and simulation (28 December); layout study prices; turning design; layout map; host marks of 27 December; host answers of 28 December.')
finish(__file__, land('Double Track With Handover', body, foot=foot))
