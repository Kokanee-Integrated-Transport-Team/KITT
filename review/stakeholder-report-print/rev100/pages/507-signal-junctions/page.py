import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
# Coordinator's proposal: signals at the junctions placed by the turnout signal rules (entry on the trunk before the points,
# main on the straight leg, siding on the diverging leg, both before the clearance point). Schematic, not to scale.
R_ = '#e0202e'; HD = '#2b2c30'; TK = '#2f3034'
def sig(s, x, y, kind, dx, dy, lab, ax, ay):
    """plan symbol: stem from the track point (x, y) to the head at (x+dx, y+dy); kind e = two sets, m = one set + A plate, s = short mast;
    arrow (ax, ay): direction of the train the signal governs, drawn beside the head"""
    hx, hy = x + dx, y + dy
    s.l(x, y, hx, hy, '#808183', 2)
    n = 2 if kind == 'e' else 1; w = 13 * n + 4
    s.r(hx - w / 2, hy - 8, w, 16, HD, HD, 1, 8)
    for i in range(n): s.c(hx - w / 2 + 8.5 + 13 * i, hy, 4.4, R_, R_, .6)
    if kind == 'm': s.r(hx + w / 2 + 2, hy - 6, 12, 12, '#fff', HD, 1.1); s.t(hx + w / 2 + 8, hy + 4.5, 'A', 12, HD, 600, 'middle', 0)
    if kind == 's': s.c(hx, hy, 9.5, 'none', '#808183', 1, '2 2')
    s.ar(hx + ax[0], hy + ax[1], hx + ay[0], hy + ay[1], GR, 1.5)
    s.t(*lab)

# ---------------- triangle or wye, one pattern
t = S(560, 392)
t.p('M0 262H560', TK, 5)
t.p('M140 262C220 262 280 180 280 100', TK, 5); t.p('M420 262C340 262 280 180 280 100', TK, 5); t.p('M280 100V8', TK, 5)
for x, y in ((140, 262), (420, 262), (280, 100)): t.c(x, y, 6, '#fff', BL, 2)
t.t(140, 286, 'base turnout', 12, BL, 600, 'middle'); t.t(420, 286, 'base turnout', 12, BL, 600, 'middle'); t.t(298, 104, 'apex turnout', 12, BL, 600)
t.t(4, 252, 'outer track', 12, GR); t.t(556, 252, 'outer track', 12, GR, a='end'); t.t(292, 22, 'apex track', 12, GR)
t.t(280, 252, 'base leg', 12, GR, a='middle')
sig(t, 56, 262, 'e', 0, 42, (56, 334, 'entry', 12, INK, 600, 'middle'), (18, 0), (36, 0))
sig(t, 504, 262, 'e', 0, 42, (504, 334, 'entry', 12, INK, 600, 'middle'), (-18, 0), (-36, 0))
sig(t, 222, 262, 'm', 0, 42, (222, 334, 'main', 12, INK, 600, 'middle'), (-14, 0), (-32, 0))
sig(t, 338, 262, 'm', 0, 42, (338, 334, 'main', 12, INK, 600, 'middle'), (26, 0), (44, 0))
sig(t, 224, 228, 's', -44, -18, (150, 214, 'siding', 12, INK, 600, 'end'), (-12, 14), (-24, 24))
sig(t, 336, 228, 's', 44, -18, (410, 214, 'siding', 12, INK, 600, 'start'), (12, 14), (24, 24))
sig(t, 280, 50, 'e', -40, 0, (240, 30, 'entry', 12, INK, 600, 'middle'), (-30, 12), (-30, 30))
sig(t, 269, 159, 'm', -46, 0, (196, 140, 'main or siding', 12, INK, 600, 'middle'), (-14, 30), (-4, 14))
sig(t, 291, 159, 's', 42, 0, (364, 140, 'siding or main', 12, INK, 600, 'middle'), (14, 30), (4, 14))
t.r(0, 356, 560, 1, LG, 'none', 0)
t.r(2, 368, 30, 16, HD, HD, 1, 8); t.c(10.5, 376, 4.4, R_, R_, .6); t.c(23.5, 376, 4.4, R_, R_, .6); t.t(38, 381, 'entry: high mast, two sets', 12, GR)
t.r(206, 368, 17, 16, HD, HD, 1, 8); t.c(214.5, 376, 4.4, R_, R_, .6); t.r(225, 370, 12, 12, '#fff', HD, 1.1); t.t(231, 380.5, 'A', 12, HD, 600, 'middle', 0); t.t(242, 381, 'main: one set, A plate', 12, GR)
t.c(390, 376, 9.5, 'none', '#808183', 1, '2 2'); t.r(381.5, 368, 17, 16, HD, HD, 1, 8); t.c(390, 376, 4.4, R_, R_, .6); t.t(404, 381, 'siding: short mast', 12, GR)
t.ar(500, 376, 520, 376, GR, 1.5); t.t(524, 381, 'train', 12, GR)
t.tt(330, 52, ['Apex legs: which is straight depends on', 'the apex turnout chosen; both curved', '(wye turnout) makes every route Slow'], 12, GR, dy=14, head=0)
t.tt(4, 30, ['9 signals, 36 lights', 'per triangle'], 13, INK, dy=16, hc=INK)
t.t(4, 66, 'Drawn at 439 Stop', 12, GR)

# ---------------- beer siding in the kitchen: siding joined to the main line at both ends (layout map: two turnouts per siding)
k = S(380, 186)
k.p('M0 56H380', TK, 5); k.p('M90 56C125 56 125 122 160 122H230C265 122 265 56 300 56', TK, 5)
for x in (90, 300): k.c(x, 56, 6, '#fff', BL, 2); k.t(x, 40, 'turnout', 12, BL, 600, 'middle')
k.r(172, 112, 46, 20, 'none', BL, 1.3, 3, '4 3'); k.t(195, 88, 'unloading,', 12, BL, 600, 'middle'); k.t(195, 102, 'proposed option', 12, BL, 400, 'middle')
sig(k, 30, 56, 'e', 0, 30, (30, 116, 'entry', 12, INK, 600, 'middle'), (16, 20), (34, 20))
sig(k, 360, 56, 'e', 0, 30, (360, 116, 'entry', 12, INK, 600, 'middle'), (-16, 20), (-34, 20))
sig(k, 150, 56, 'm', 0, -26, (160, 14, 'main', 12, INK, 600, 'middle'), (-14, -16), (-32, -16))
sig(k, 240, 56, 'm', 0, -26, (230, 14, 'main', 12, INK, 600, 'middle'), (14, -16), (32, -16))
sig(k, 150, 120, 's', 0, 30, (150, 180, 'siding', 12, INK, 600, 'middle'), (-16, 14), (-32, 14))
sig(k, 240, 120, 's', 0, 30, (240, 180, 'siding', 12, INK, 600, 'middle'), (16, 14), (32, 14))
k.t(4, 46, 'main line', 12, GR)

bl = ul(['<b>Into the siding</b> (either end): entry 438 (red over flashing red) or 439 only; main route: normal aspects.',
         '<b>Out of the siding:</b> siding signal 439 until unloading is complete, then 438 (flashing red), beer train only; never 431 or 435.',
         '<b>Same at each:</b> Creston (kitchen east wall, staff lockers) and Nelson, both proposed unloading options; the siding at C if used for delivery.',
         '<b>Not designed:</b> unloading equipment there and its barrier arm.'])
asp = ul(['<b>Through the base leg</b>, both base turnouts straight: normal route, 405, 409 or 411 by the next signal.',
          '<b>Into the triangle</b> to change direction of travel: Slow route, 431 or 435.',
          '<b>Reversing section unfed or locked:</b> signals into it show 439; the hut reads the next track output dead, and EX-RAIL sends no proceed.',
          '<b>Leg toward unused track</b> (roughed in): its signal stays at 439.'])
left = f'<div><h2>Triangle or Wye: One Pattern <span>(base leg drawn below, apex above)</span></h2>{t.html()}</div>'
right = f'<div style="flex:1"><h2>Aspects at a Triangle</h2>{asp}<h2 style="margin-top:6px">Beer Siding in the Kitchen</h2>{k.html()}{bl}</div>'
rows = [('Lounge triangle', 'beside the wellness room; apex TN toward the wellness loop', 'TW, TL base; TN apex', 'Phase 1 (turning, recommended)'),
        ('Fort Langley wye', 'north-west corner of the kitchen; apex toward the kitchen west side', '3, names not set', 'roughed in, Phase 2; in use, Phase 3'),
        ('South triangle', 'south end of the kitchen west side, where the office line joins; aligned with the wye. Place confirmed by the host; geometry proposed, not measured', '3, names not set', 'roughed in, Phase 2'),
        ('Kitchen beer sidings', 'Creston and Nelson, kitchen east wall; siding length not known (coordinator)', '2 each, one at each end', 'proposed options')]
tb = table(['Junction', 'Where', 'Turnouts', 'Phase'], rows, (132, 470, 140, None)).replace('<table>', '<table style="font-size:11.6px;line-height:1.15">', 1)
body = f'<div class="row" style="gap:22px">{left}{right}</div><div style="margin-top:2px"><h2>Junctions <span>(where these signals are needed, and from which phase)</span></h2>{tb}</div>'
foot = ('All signals on this page ' + st('proposed') + ': coordinator\'s design from the turnout signal rules; not reviewed. Schematic, not to scale; positions beside the track (room side or wall side) not known. '
        'Open: legs of 1.56 to 1.97 m (lounge triangle, map estimates) against trains of 1.84 m in Phase 1 (FREIGHT-01, 6 cars) and up to 5.1 m later (FREIGHT-01, 20 cars; PASS-01 4.9 m): a leg shorter than the train lets one train bridge both gaps; whether a train may stop on a leg, or the route through is set end to end as at two turnouts joined directly; polarity change of the reversing sections not designed; rail cuts where the final layout needs them.<br>'
        'Sources: turnout signal rules (signal design document, open; host decisions of 25 December); layout facts (lounge triangle map, host marks of 27 December, host answers of 28 December); signal rules for unused track (host decision of 25 December).')
finish(__file__, land('Signals at the Triangles, the Wye and Kitchen Sidings', body, foot=foot))
