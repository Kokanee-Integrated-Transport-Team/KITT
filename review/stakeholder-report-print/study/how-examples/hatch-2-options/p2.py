from kit import *
import geo
W0, H0, k = 231, 232, .135
def plan(s, ox, oy, n, name, west, east, size, leg, toe, panel, note):
    """x from 1130 west to -580 east, s from -600 inside to 1118 outside"""
    X = lambda x: ox + (1130 - x)*k; Y = lambda y: oy + 20 + (y + 600)*k; P = lambda p: 'M' + 'L'.join(f'{X(x):.1f} {Y(y):.1f}' for y, x in p)
    top, bot, R, Lf = Y(-600), Y(1118), X(-457), X(1130)
    s.t(ox, oy + 11, f'**{n}**&ensp;**{name}**' if n else f'**{name}**', 13)
    s.r(Lf, top, R - Lf, Y(-59) - top, '#eef2fb'); s.r(R, top, X(-560) - R, bot - top, '#5a5c61')
    s.r(X(457), Y(-59), R - X(457), 118*k, '#5a5c61'); s.r(Lf, Y(-24), X(457) - Lf, 48*k, '#b9d6e8', '#7fa6bd', .7)
    s.r(X(west), Y(-59), (west + east)*k, 118*k, '#f6d5da', RD, 1.4)
    a, b = geo.opt(n); one = n[0] == '5'
    A = geo.cut(a.p, -600, 1118, 1130); B = geo.cut(b.p, -600 if one else toe, 1118, 1130)
    for q in ((A,) if one else (A, B)): s.p(P(q), '#fbe3b0', 66*k)
    if one: s.p(P([q for q in A if q[0] < 260]), BL, 2.4); s.p(P([q for q in A if q[0] >= 250]), GR, 1.6, dash='3 4')
    else: s.p(P(B), GN, 2.2, dash='6 4'); s.p(P(A), BL, 2.4); s.c(X(next(x for y, x in a.p if y >= toe)), Y(toe), 4, '#fff', INK, 1.8)
    # parked panel with drive, on the better side
    side, need, room, ok = panel; c = GN if ok == 1 else RD if ok == 0 else AMD
    e = {'east': east, 'glass': west}[side]; near = {'1': 150, '4b': 125, '5a': 133}.get(n, 145); x0, x1 = (-near, -need) if side == 'east' else (near, need)
    s.r(min(X(x0), X(x1)), Y(-59) - 7.5, abs(x1 - x0)*k, 6, c, c, .6)
    s.t(Lf + 4, top + 14, f'panel and drive: {need}', 12, c, 600); s.t(Lf + 4, top + 28, f'available: {room}', 12, GR)
    # opening
    for x in (west, -east): s.l(X(x), Y(-59), X(x), Y(-59) - 26, RD, .9)
    yy = Y(-59) - 21; w = (west + east)*k
    if w > 30: s.ar(X(west), yy, X(-east), yy, RD, 1.3, 1)
    else: s.ar(X(west) - 14, yy, X(west), yy, RD, 1.3); s.ar(X(-east) + 14, yy, X(-east), yy, RD, 1.3)
    s.t(X(west) - (16 if w <= 30 else 5), yy + 4, size, 13, RD, 600, 'end')
    if leg:
        s.ar(X(1000), Y(9), X(1000), Y(leg) - 1, INK, 1, 1); s.t(X(975), Y(max(leg/2, 260)) + 8, f'{leg/1000:.2f} m ({leg/25.4:.0f} in)', 12.5, INK, 600)
    for i, l in enumerate(note): s.t(ox, bot + 15 + i*13.8, l, 12, INK, halo=0)
def make():
    s = S(960, 600); p = 243
    O = [('1', 'Inside, current plan', 350, 100, '450 (18 in)', 518, -538, ('east', 520, '438 to 457', 0), ['0.17 m nearer to B than on the map: ends', '200 mm before the panel, 150 is required.', 'Drawn R 1007, as simulated; sized for R 900.']),
     ('2a', 'Outside, curve 900', 100, 100, '200 (8 in)', 1071, 100, ('glass', 405, '457 to 476', 1), ['Turnout starts 100 mm outside the wall', 'centre, just past the 99 mm for half the', 'wall, trim and gap. One track in the wall.']),
     ('2b', 'Outside, curve 700', 100, 100, '200 (8 in)', 912, 100, ('glass', 405, '457 to 476', 1), ['Same opening as 2a: the radius acts only', 'beyond the turnout. The lounge track stays', '0.16 m nearer to the wall than in 2a.']),
     ('2c', 'Outside, curve 559', 100, 100, '200 (8 in)', 801, 100, ('glass', 405, '457 to 476', 1), ['Smallest radius proposed for the layout.', 'The lounge track stays 0.27 m nearer to', 'the wall than in 2a.']),
     ('3', 'Further inside, two parallel', 160, 90, '250 (10 in)', 900, -600, ('east', 465, '438 to 457', 0), ['A reverse curve brings both tracks parallel,', '61 mm apart, before the wall. Only one', 'train at a time can use them.']),
     ('4', 'Curve begins inside, 24°', 157, 68, '225 (9 in)', 870, 100, ('east', 395, '438 to 457', 1), ['One track, already turning in the wall. The', 'kitchen track lands 0.18 m further west', 'and returns with an S-bend.']),
     ('5', 'Slanted crossing, 10°', 100, 100, '200 (8 in)', None, 100, ('glass', 395, '457 to 476', 1), ['One straight track, not square to the wall:', '118 mm × tan 10° = 21 mm wider. Turnout', 'and lounge track not placed (dotted).']),
     ('6', 'Left where the map draws it', 200, 100, '300 (12 in)', 518, -368, ('east', 450, '438 to 457', 2), ['Turnout ends only 31 mm before the panel,', 'not the 150 mm required. The fit of the', 'panel lies within the reading error.'])]
    for i, (n, name, w, e, size, leg, toe, pan, note) in enumerate(O):
        plan(s, (i % 4)*p, (i//4)*301, {'4': '4b', '5': '5a'}.get(n, n), name, w, e, size, leg, toe, pan, note)
    return page('Which track plans are possible at hatch 2?', 'Six arrangements. The opening is narrow whenever the turnout stands outside the wall, and wide when it stands inside.',
        s.html(), 'Plan views at one scale, wellness room at the top, dimensions in mm. <span class="bl">Blue: to loading, Phase 1.</span> <span class="gn">Green dashed: to the kitchen, Phase 2.</span> Yellow: width of the beer car. White dot: start of the turnout. Red box: rough opening. Black arrow: wall centre to lounge track. Bar at the wall: parked panel with drive, needed from the track centre, on the side with more room. Light blue: glass.')
