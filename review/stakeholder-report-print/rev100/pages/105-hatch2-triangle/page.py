import os, sys; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H_, '..', '..', 'lib')); sys.path.insert(0, os.path.join(H_, '..', '100-layout-map'))
from rk import *
from g1map import P, ADD, metres, View, COL
# plan of the hatch 2 corner at map scale x 3.2 (map units, 36.1 per metre); geometry from the layout map and the layout study (TB)
s = S(492, 432); v = View(4, 4, 3.7, 790, 238); X, Y = v.X, v.Y; c1, c2 = COL[1], COL[2]
s.add('<clipPath id="c105"><rect x="0" y="0" width="492" height="432"/></clipPath><g clip-path="url(#c105)">')
s.r(X(800.1), Y(236), X(907.2) - X(800.1), Y(277.3) - Y(236), '#eef2fb')
s.t(X(840), Y(262), 'wellness room', 12.5, GR, 600, 'middle', 0)
s.r(X(852), Y(296), X(891.4) - X(852), Y(335.4) - Y(296), 'url(#ha)', 'none'); s.r(X(852), Y(296), X(891.4) - X(852), Y(335.4) - Y(296), 'none', GR, .8, 0, '3 3')
s.l(X(800.1), Y(277.3), X(907.2), Y(277.3), '#5a5c61', 5); s.l(X(800.1), Y(236), X(800.1), Y(277.3), '#5a5c61', 3); s.l(X(907.2), Y(236), X(907.2), Y(352), '#5a5c61', 5)
s.r(X(878), Y(273), (905 - 878)*3.7, 8*3.7, '#fff', INK, 1.3)
for k in ('WE', 'N2'): s.p(v.d(P[k]), c1, 3.4)
s.p(v.d('M891.4 264 V352'), c2, 3.4)
s.p(v.d(ADD['TB']), BL, 3.4, dash='8 5')
s.add('</g>')
for x, y in ((891.4, 264), (852, 296), (891.4, 335.4)): s.c(X(x), Y(y), 5, '#fff', INK, 1.8)
for x, y, vert in ((877, 293, 0), (891, 299, 1)):
    if vert: s.l(X(x) - 8, Y(y), X(x) + 8, Y(y), RD, 3)
    else: s.l(X(x) - 3, Y(y) - 8, X(x) + 3, Y(y) + 8, RD, 3)
s.t(X(891.4) + 9, Y(264) + 4, 'TE', 12.5, INK, 600); s.t(X(852), Y(296) - 10, 'T2', 12.5, INK, 600, 'middle'); s.t(X(891.4) + 9, Y(335.4) + 4, 'K1', 12.5, INK, 600)
s.t(X(873), Y(289) - 6, 'W-G3', 12, RD, 600, 'end'); s.t(X(891.4) - 8, Y(299) + 13, 'W-G4', 12, RD, 600, 'end')
s.t(X(898), Y(258), 'hatch 2', 12, INK, 600, 'end'); s.t(X(888), Y(246), 'from B', 12, c1, 400, 'end')
s.t(X(796), Y(296) - 8, 'N2, to the lounge triangle', 12, c1, 600)
s.t(X(796), Y(318), 'hatch 2 triangle leg TB', 12.5, BL, 600); s.t(X(796), Y(318) + 15, '1.71 m (5 ft 7 in), 2 turnouts', 12, BL); s.t(X(796), Y(318) + 30, 'quarter circle, R 1.09 m (43 in)', 12, BL)
s.lead(X(838), Y(314), X(871.7), Y(301.3), BL)
s.t(X(857), Y(327), 'shelf about', 12, GR, 400); s.t(X(857), Y(327) + 13, '1.1 x 1.1 m', 12, GR, 400)
s.dim(X(796), Y(303), X(852), Y(303), '', z=12); s.t(X(824), Y(303) + 15, '1.55 m (5 ft 1 in) of N2', 12, INK, 400, 'middle')
s.dim(X(901), Y(277.3), X(901), Y(335.4), '', z=12); s.t(X(907.2) + 6, Y(318), '1.62 m', 12, INK, 600)
s.t(X(889), Y(349), 'E1, kitchen east side', 12, c2, 600, 'end')
s.l(X(796), Y(349), X(796 + 36.1), Y(349), INK, 2); s.t(X(796), Y(349) - 5, '1 m (39 in), map scale', 12, INK, 400)

rows = [('1 (turnout inside), 6 (where the map draws it)', 'as drawn here'),
        ('2a (turnout outside, R 900)', 'moves with the lounge track, about 0.08 m further west; 1.47 m of N2 left beside it (was 1.55 m)'),
        ('2b, 2c, 3, 4a, 4b, 5a, 5b, HW-2', 'not checked')]
arr = table(['Hatch 2 arrangement', 'Hatch 2 triangle'], rows, (190, None))
why = ul([
    '<b>Both ways, forward:</b> with the lounge triangle alone, trains change their direction of travel one way only. TB is a leg laid the other way: from Phase 2 every train can change its direction of travel either way, pulled, without backing.',
    '<b>Through hatch 2:</b> no added track in the opening. TB lies outside the room, on the lounge side; the opening width stays as set by the arrangement (previous pages).',
    '<b>Power:</b> outside both reversing sections, on the ordinary output; no further rail cut, no further polarity change.',
    '<b>Kitchen east side:</b> K1 stands where the first turnout of C is drawn; that turnout moves at least 0.15 m south. With 2a the C and Nelson sidings are together 0.43 m too long.',
    '<b>Site checks:</b> free corner, door swing, sprinklers.'])
sim = table(['Simulated', 'With TB', 'Without'], [
    ('Phase 2, 21 arrangements, mean beer delivery time (25 Dec)', '+11 s (3 to 19)', 'base'),
    ('Phase 3, 45 arrangements (25 Dec)', '&minus;10 s (&minus;14 to &minus;7)', 'base'),
    ('Phase 3, night shift, middle; slow tenth (27 Dec)', '3.4; 11.1 min', '3.5; 10.4 min'),
    ('Long trains, scale km/h (27 Dec)', '20', '22'),
    ('Long trains changed direction within 90 min (25 Dec)', '10 of 12', '&ndash;')], (250, 110, None))
right = (f'<div style="margin-bottom:4px">{arr}</div><h2 style="margin:6px 0 2px">What it changes</h2>{why}'
         f'<h2 style="margin:6px 0 2px">Beer delivery time</h2>{sim}'
         '<div style="font-size:12px;color:#6c6d6f;margin-top:2px">Night shift: as drawn 0.7 % slower (99 % range &minus;1.2 to 2.7 %), not a clear difference. Price 810 to 1,010 CAD (middle 910) before tax and shipping, flex track at the rate of 25 December; 75 ft pack price not known yet (coordinator).</div>')
lead = ('Status: ' + st('proposed') + ' (simulation first). The curve joining the wellness room loop to the kitchen east side just outside hatch 2: '
        'TE, T2 and K1 form a triangle. The host confirmed the triangle at this place; the geometry is the coordinator&rsquo;s proposed drawing, not measured.')
body = f'<div style="margin:0 0 4px">{lead}</div><div class="row" style="gap:16px;align-items:flex-start">{s.html()}<div style="flex:1">{right}</div></div>'
foot = ('TB position: map 852, 296 to 891.4, 335.4 (layout study code, radius 39.4 units); map scale &plusmn;2 %, curves &plusmn;15 %. Simulated times provisional: unsafe cases in the map logic were repaired on 26 December, after the 25 December runs. '
        'Sources: turning design, second version (TB, 25 December); layout study variants, results and prices (25 December); hatch 2 width study; night shift layouts of Phase 3 (27 December); layout phase map.')
finish(__file__, land('Hatch 2: Triangle Option', body, foot=foot))
