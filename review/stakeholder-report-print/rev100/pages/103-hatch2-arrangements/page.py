import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
# Track geometry of the hatch 2 width study (read only): study/hatch-review/hatch-2-smaller/sweep2.py, check_sweep.py, through how-examples/hatch-2-options/geo.py
ST_ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'study'))
sys.path.insert(0, os.path.join(ST_, 'hatch-review', 'hatch-2-smaller')); sys.path.insert(0, os.path.join(ST_, 'how-examples', 'hatch-2-options'))
import geo

CW, k = 160, .085
# hatch 2 triangle (leg TB) against each arrangement: hatch 2 width study notes line 73; option sheet page 3 (fits as drawn with 1 and 6, moves with 2a, not checked otherwise)
TBF = {'1': 'Triangle: fits as drawn.', '6': 'Triangle: fits as drawn.', '2a': 'Triangle: 0.08 m further west.'}
def plan(s, ox, oy, n, name, west, east, size, leg, toe, panel, note, hw2=0, ll=''):
    """plan at one scale. x from 1130 west to -580 east (0 = kitchen track); y (s) from -600 inside the room to 1118 outside"""
    X = lambda x: ox + 2 + (1130 - x)*k; Y = lambda y: oy + 18 + (y + 800)*k; P = lambda p: 'M' + 'L'.join(f'{X(x):.1f} {Y(y):.1f}' for y, x in p)
    top, bot, R, Lf = Y(-800), Y(1118), X(-457), X(1130)
    s.t(ox + 2, oy + 12, f'**{n}**  {name}', 12.5)
    s.r(Lf, top, R - Lf, Y(-59) - top, '#eef2fb'); s.r(R, top, X(-560) - R, bot - top, '#5a5c61')
    s.r(X(457), Y(-59), R - X(457), 118*k, '#5a5c61'); s.r(Lf, Y(-24), X(457) - Lf, 48*k, '#b9d6e8', '#7fa6bd', .7)
    s.r(X(west), Y(-59), (west + east)*k, 118*k, '#f6d5da', RD, 1.3)
    if hw2:
        # hatch design drawing HW-2: legs straight from a point 270 mm inside the room face, 95 apart at the panel
        s0, sp = -58.75 - 270, -78.75; sl = 47.5/(sp - s0); c0 = 47.5
        for sg, col in ((1, BL), (-1, GN)):
            q = [(s0, c0), (58.75, c0 + sg*sl*(58.75 - s0))]; q2 = [q[1], (300, c0 + sg*sl*(300 - s0))]
            s.p(P([(-800, c0), (s0, c0)]), '#fbe3b0', 66*k)
            s.p(P(q), '#fbe3b0', 66*k)
        s.p(P([(-800, c0), (s0, c0)]), BL, 2.2)
        for sg, col, d in ((1, BL, ''), (-1, GN, '6 4')):
            q = [(s0, c0), (58.75, c0 + sg*sl*(58.75 - s0))]; q2 = [q[1], (330, c0 + sg*sl*(330 - s0))]
            s.p(P(q), col, 2.2, dash=d); s.p(P(q2), GR, 1.4, dash='2 3')
        s.c(X(c0), Y(s0), 3.6, '#fff', INK, 1.6)
    else:
        a, b = geo.opt(n); one = n[0] == '5'
        A = geo.cut(a.p, -800, 1118, 1130); B = geo.cut(b.p, -800 if one else toe, 1118, 1130)
        for q in ((A,) if one else (A, B)): s.p(P(q), '#fbe3b0', 66*k)
        if one: s.p(P([q for q in A if q[0] < 260]), BL, 2.2); s.p(P([q for q in A if q[0] >= 250]), GR, 1.4, dash='3 4')
        else: s.p(P(B), GN, 2, dash='6 4'); s.p(P(A), BL, 2.2); s.c(X(next(x for y, x in a.p if y >= toe)), Y(toe), 3.6, '#fff', INK, 1.6)
    # parked panel with drive, on the side with more room
    side, need, room, ok = panel
    if need:
        c = GN if ok == 1 else RD if ok == 0 else AMD
        e = {'east': east, 'glass': west}[side]; near = {'1': 150, '4b': 125, '5a': 133}.get(n, 145); x0, x1 = (-near, -need) if side == 'east' else (near, need)
        s.r(min(X(x0), X(x1)), Y(-59) - 7, abs(x1 - x0)*k, 5.5, c, c, .6)
        s.t(Lf + 3, top + 13, f'panel, drive: {need}', 12, c, 600); s.t(Lf + 3, top + 26, f'room: {room}', 12, GR)
    else:
        s.t(Lf + 3, top + 13, 'frame: 715 along wall', 12, INK, 600); s.t(Lf + 3, top + 26, 'fit: not checked', 12, GR)
    for x in (west, -east): s.l(X(x), Y(-59), X(x), Y(-59) - 22, RD, .9)
    yy = Y(-59) - 18; w = (west + east)*k
    s.ar(X(west), yy, X(-east), yy, RD, 1.2, 1)
    s.t(X(west) - 3, yy + 4, size, 12.5, RD, 600, 'end')
    if leg:
        s.ar(X(1000), Y(9), X(1000), Y(leg) - 1, INK, 1, 1); s.t(X(975), Y(max(leg/2, 300)) + 8, ll, 12.5, INK, 600)
    for i, l in enumerate(note): s.t(ox + 2, bot + 15 + i*14, l, 12, INK, halo=0)
    s.t(ox + 2, bot + 15 + len(note)*14, TBF.get(n, 'Triangle: not checked.'), 12, BL, 600, halo=0)

O = [  # (n, name, west, east, size, leg (mm, study geometry), toe, (side, needed, room there, fits), note, hw2, lounge label)
    ('1', 'inside, current plan', 350, 100, '450', 518, -538, ('east', 520, '438 to 457', 0),
     ['Turnout 0.17 m nearer B than', 'on the map; ends 200 before', 'the panel, 150 required.', 'Needs 370 (411 if 50 further in).'], 0, '0.52 m'),
    ('HW-2', 'hatch design drawing', 222.5, 127.5, '350', 0, 0, ('', 0, '', 0),
     ['95 apart at the panel, legs', 'straight from 270 inside.', 'Coordinator check: needs 370;', '350 is 14 short to 4 clear.'], 1, ''),
    ('3', 'inside, two parallel', 160, 90, '250', 900, -600, ('east', 465, '438 to 457', 0),
     ['Reverse curve: tracks parallel,', '61 apart, before the wall.', 'One train at a time. 6-car beer', 'train (1.34 m) on the turnout.'], 0, '0.90 m'),
    ('6', 'where the map draws it', 200, 100, '300', 518, -368, ('east', 450, '438 to 457', 2),
     ['Turnout radius about 790,', 'ends 31 before the panel,', '150 required. Panel fit lies', 'within the reading error.'], 0, '0.52 m'),
    ('5a', 'slanted, 10°', 100, 100, '200', None, 100, ('glass', 395, '457 to 476', 1),
     ['One straight track at 10°:', '118 x tan 10° = 21 wider.', 'Turnout and lounge track', 'not placed (dotted).'], 0, ''),
    ('5b', 'slanted, 20°', 113, 112, '225', None, 100, ('glass', 395, '457 to 476', 1),
     ['As 5a at 20°. Panel and', 'drive fit on the glass side', 'only (east needs 445).', 'Not placed on the map.'], 0, ''),
    ('2a', 'outside, curve 900', 100, 100, '200', 1071, 100, ('glass', 405, '457 to 476', 1),
     ['Toe 100 outside the wall', 'centre. One straight track', 'in the wall: needs 179,', 'finished 134.'], 0, '1.07 m'),
    ('2b', 'outside, curve 700', 100, 100, '200', 912, 100, ('glass', 405, '457 to 476', 1),
     ['Same opening as 2a: the', 'radius acts only beyond', 'the turnout. Lounge track', '0.16 m nearer the wall.'], 0, '0.91 m'),
    ('2c', 'outside, curve 560', 100, 100, '200', 801, 100, ('glass', 405, '457 to 476', 1),
     ['At the 560 (22 in) minimum,', 'only where space limits it.', 'Lounge track 0.27 m nearer', 'the wall than in 2a.'], 0, '0.80 m'),
    ('4a', 'curve from inside, 12°', 104, 96, '200', 1065, 100, ('glass', 405, '457 to 476', 1),
     ['Curve begins 0.09 m inside,', 'turnout outside. Needs 193.', 'Not simulated.'], 0, '1.07 m'),
    ('4b', 'curve from inside, 24°', 157, 68, '225', 870, 100, ('east', 395, '438 to 457', 1),
     ['Curve begins 0.27 m inside.', 'Kitchen track lands 0.18 m', 'west, S-bend back.', 'Needs 220.'], 0, '0.87 m'),
]
s = S(960, 562)
s.t(2, 14, 'Turnout inside the room or on the wall line; slanted crossings', 13, GR, 600)
s.t(2, 296, 'Turnout outside the wall: one straight or turning track in the opening', 13, GR, 600)
for i, o in enumerate(O):
    n, name, w, e, size, leg, toe, pan, note, hw2, ll = o
    r, c = (0, i) if i < 6 else (1, i - 6)
    plan(s, c*CW, 20 + r*282, n, name, w, e, size, leg, toe, pan, note, hw2, ll)
# legend in the free cell
lx, ly = 5*CW + 6, 322
s.t(lx, ly, 'Key', 12.5, INK, 600)
s.l(lx, ly + 16, lx + 26, ly + 16, BL, 2.2); s.t(lx + 32, ly + 20, 'to the lounge, Phase 1', 12)
s.l(lx, ly + 34, lx + 26, ly + 34, GN, 2, '6 4'); s.t(lx + 32, ly + 38, 'to the kitchen, Phase 2', 12)
s.r(lx, ly + 47, 26, 8, '#fbe3b0'); s.t(lx + 32, ly + 56, 'width of the beer car', 12)
s.c(lx + 13, ly + 70, 3.6, '#fff', INK, 1.6); s.t(lx + 32, ly + 74, 'start of the turnout', 12)
s.r(lx, ly + 84, 26, 10, '#f6d5da', RD, 1.3); s.t(lx + 32, ly + 93, 'rough opening, mm', 12)
s.r(lx, ly + 104, 26, 5.5, GN, GN, .6); s.t(lx + 32, ly + 111, 'parked panel and drive', 12)
s.tt(lx + 32, ly + 125, ['fits / does not fit /', 'within reading error'], 12, GR, dy=13, head=0)
s.r(lx, ly + 150, 26, 8, '#b9d6e8', '#7fa6bd', .7); s.t(lx + 32, ly + 158, 'glass', 12)
s.ar(lx + 13, ly + 166, lx + 13, ly + 192, INK, 1, 1); s.tt(lx + 32, ly + 178, ['wall centre to the', 'lounge track'], 12, INK, dy=13, head=0)

lead = (f'Status: arrangements 1 to 6 {st("proposed")} (coordinator&rsquo;s width study, none chosen); hatch 2 triangle {st("proposed")}, checked against 1, 2a and 6 only (blue text under each plan); '
        f'HW-2 {st("designed")}, frozen in the hatch design until the track plan is chosen. Nothing measured on site.')
body = f'<div style="margin:0 0 4px">{lead}</div>' + s.html()
foot = ('Plan views at one scale, wellness room at the top, dimensions in mm. Rough opening on a straight track = finished (half can 33 + sway 4 + track position 5 + finger gap 25 each side) '
        '+ 12 lining + 10 framing each side, rounded up to the next nominal size. Panel and drive needed: half the finished opening + 75 overlap + panel (finished + 40) + 20 jamb + 60 drive; '
        'room beside the opening read from plans, &plusmn;50 mm. Lounge track distance: from the study geometry. All values estimates. '
        'Sources: hatch 2 width study and option sheets of 25 December; hatch design of 27 December (HW-2); coordinator check of the hatch design.')
finish(__file__, land('Hatch 2: Track Arrangements Through the Wall', body, foot=foot))
