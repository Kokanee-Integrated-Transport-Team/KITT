from kit import *
import geo, math
AMF, GF = '#fbe3b0', '#b9bcc4'
def make():
    s = S(480, 598); k = .56; X = lambda x: 16 + (560 - x)*k; Y = lambda y: 4 + (y + 520)*k
    P = lambda pts: 'M' + 'L'.join(f'{X(x):.1f} {Y(y):.1f}' for y, x in pts)
    xl, xr = X(560), X(-230); top, bot = Y(-520), Y(270)
    s.add(f'<clipPath id="h2c"><rect x="{xl}" y="{top}" width="{xr-xl:.1f}" height="{bot-top:.1f}"/></clipPath>')
    s.r(xl, top, xr - xl, Y(-58.75) - top, '#eef2fb')
    leg, st = geo.K.leg(-538, 900), geo.K.straight()
    s.add('<g clip-path="url(#h2c)">')
    for car, col, step in (('can60', AMF, 14), ('85ft', GF, 14)):
        s.add(f'<g fill="{col}">')
        for t in (leg, st):
            for bx, *_ in geo.bodies(t, car, 700, 2150, step):
                for b in bx: s.add('<path d="' + P(b) + 'z"/>')
        s.add('</g>')
    s.add('</g>')
    # wall with the rough opening and the finished faces
    for a, b in ((560, 350), (-100, -230)): s.r(X(a), Y(-58.75), X(b) - X(a), 117.5*k, '#5a5c61')
    for q in ([(-58.75, 350), (58.75, 350), (58.75, 275), (-58.75, 175)], [(-58.75, -100), (58.75, -100), (58.75, -75), (-58.75, -75)]): s.p(P(q) + 'z', RD, 1, '#f6d5da')
    # centre lines
    s.add('<g clip-path="url(#h2c)">'); s.p(P([(-600, 0), (-538, 0)]), BL, 2.4); s.p(P([leg.at(960 + i*10)[:2] for i in range(1, 96)]), BL, 2.4); s.p(P([(-538, 0), (400, 0)]), GN, 2.2, dash='9 5'); s.add('</g>')
    # one position of each car: the middle of the car at the far face
    f = lambda car, y: min(geo.bodies(leg, car, 1300, 2000, 2), key=lambda b: abs(b[1][0] - y))
    for car, y, c in (('can60', 58.75, AMD), ('85ft', -330, INK)):
        bx, m, tr = f(car, y)
        for b in bx: s.p(P(b) + 'z', c, 1.5, 'none')
        for q in tr: s.c(X(q[1]), Y(q[0]), 2.6, c, c, 0)
    # labels
    s.t(xl + 6, top + 16, '**Wellness room**', 13); s.t(xl + 6, bot - 6, '**Lounge**', 13)
    s.tt(xl + 6, Y(-24), ['wall,', '117.5 mm'], 12.5, '#fff', head=0); s.o[-1] = s.o[-1].replace(' stroke="#fff" stroke-width="3.2"', ''); s.o[-2] = s.o[-2].replace(' stroke="#fff" stroke-width="3.2"', '')
    s.tt(xl + 6, Y(-400), ['Turnout starts 538 mm', 'before the wall centre'], 12.5, INK); s.lead(xl + 140, Y(-395), X(6), Y(-519))
    s.tt(xl + 6, Y(-290), ['85 ft passenger car', '298 × 37 mm, trucks', '208 mm apart'], 12.5, INK); s.lead(xl + 122, Y(-290), X(45), Y(-345))
    s.tt(xl + 6, Y(122), ['Beer car', 'can lying across', 'the trucks, 66 x 122'], 12.5, AMD) if 0 else s.tt(xl + 6, Y(118), ['Beer car, can on its', 'side, 66 × 122 mm'], 12.5, AMD); s.lead(xl + 122, Y(112), X(238), Y(98), AMD)
    s.t(X(150), Y(232), 'to loading, R 900 mm', 12.5, BL, a='middle') 
    s.tt(X(-52), Y(150), ['to the', 'kitchen', '(Phase 2)'], 12.5, GN, head=0)
    # track distance at both faces
    for y, v in ((-58.75, 107.6), (58.75, 179.3)):
        yy = Y(y) + (-9 if y < 0 else 11); s.l(X(0), Y(y), X(0), yy, INK, .8); s.l(X(v), Y(y), X(v), yy, INK, .8); s.ar(X(v), yy, X(0), yy, INK, 1, 1); s.t((X(v) + X(0))/2, yy + (-4 if y < 0 else 14), f'{v:.0f} mm', 12.5, INK, 600, 'middle')
    s.t(X(-108), Y(-90), 'room face', 12, GR); s.t(X(-108), Y(84), 'far face', 12, GR)
    # strip: how the width adds up at the far face
    y0 = 484; q = 1.02; Z = lambda x: 10 + (350 - x)*q
    s.t(0, y0 - 22, '**The rough opening at the far face, term by term**', 13); s.t(480, y0 - 22, 'mm', 12, GR, a='end')
    west = [(179.3, '#dfe4fb', 'A'), (40.7, AM, 'B'), (4.6, '#c77c06', 'C'), (4, GR, 'D'), (5, LG, 'E'), (25, '#fff', 'F'), (12, '#ecb3bb', 'G'), (10, '#d9808d', 'H')]; east = [(33, AM, 'B'), (4, GR, 'D'), (5, LG, 'E'), (25, '#fff', 'F'), (12, '#ecb3bb', 'G'), (10, '#d9808d', 'H')]
    for seq, sg in ((west, 1), (east, -1)):
        x = 0
        for w, c, n in seq:
            a, b = (x + w, x) if sg > 0 else (-x, -x - w); s.r(Z(a), y0, w*q, 30, c, INK, .7)
            if w > 20: s.t(Z((a + b)/2), y0 + 19, f'**{n}**', 13, INK, a='middle', halo=0)
            x += w
    for a, b in ((350, 280.6), (-89, -100)): s.r(Z(a), y0, (a - b)*q, 30, 'url(#ha)', GR, .7)
    for x, h in ((0, 40),): s.l(Z(x), y0 - 18, Z(x), y0 + h, GN, 1.6, '5 3')
    s.t(Z(250) - 1, y0 - 5, 'C D E', 12, GR, a='middle') if 0 else None
    s.l(Z(222.3), y0, Z(222.3), y0 - 5, GR, .8); s.t(Z(224), y0 - 7, 'C D E', 12, GR, a='middle'); s.t(Z(270), y0 - 7, 'H G', 12, GR, a='middle'); s.t(Z(-39), y0 - 7, 'D E', 12, GR, a='middle'); s.t(Z(-79), y0 - 7, 'G H', 12, GR, a='middle')
    d1, d2, d3 = y0 + 46, y0 + 66, y0 + 86
    for a, b, yy, tx, c in ((258.6, -67, d1, 'finished, needed: 259 + 67 = 326', INK), (280.6, -89, d2, 'rough, needed: 281 + 89 = 370', INK), (350, -100, d3, 'rough, nominal: 350 + 100 = 450 (18 in)', RD)):
        for x in (a, b): s.l(Z(x), y0 + 30, Z(x), yy + 3, c, .7)
        s.ar(Z(a), yy, Z(b), yy, c, 1.1, 1); s.r(Z(125) - len(tx)*3.25, yy - 7, len(tx)*6.5, 14); s.t(Z(125), yy + 4, f'**{tx}**', 12.5, c, a='middle')
    s.t(Z(0), y0 - 22, 'kitchen track', 12, GN, a='middle')
    # overhang sketch
    o = S(150, 112); R = 105; cx, cy = 75, 122; pt = lambda r, d: (cx + r*math.sin(math.radians(d)), cy - r*math.cos(math.radians(d)))
    a0, a1 = pt(R, -42), pt(R, 42); o.p(f'M{a0[0]:.1f} {a0[1]:.1f}A{R} {R} 0 0 1 {a1[0]:.1f} {a1[1]:.1f}', BL, 2)
    h = 48; yb = cy - math.sqrt(R*R - h*h); o.r(cx - 69, yb - 11, 138, 22, '#e9eaef', INK, 1.2); o.p(f'M{a0[0]:.1f} {a0[1]:.1f}A{R} {R} 0 0 1 {a1[0]:.1f} {a1[1]:.1f}', BL, 2)
    for x in (-h, h): o.c(cx + x, yb, 3, INK, INK, 0)
    o.l(cx, yb, cx, cy - R, RD, 2.2); o.t(cx + 5, yb + 6, 'e<tspan font-size="12" dy="3">m</tspan>', 13, RD, 600); o.l(cx + 69, yb, cx + 69, cy - math.sqrt(R*R - 69*69), RD, 2.2); o.t(cx + 63, yb + 25, 'e<tspan font-size="12" dy="3">e</tspan>', 13, RD, 600, 'end')
    o.dim(cx - h, yb + 38, cx + h, yb + 38, 'a', ty=yb + 35); o.dim(cx - 69, yb + 56, cx + 69, yb + 56, 'L', ty=yb + 53)
    T = table(['', 'Term, mm', 'Two tracks:<br>room / far face', 'One<br>track', 'Basis'], [
        ['A', 'Distance between the tracks', '108 / 179', '0', '12° turnout, R 900'],
        ['B', 'Half the can, on the slant', '37 / 41', '33', '33 ÷ cos 27.0° / 35.8°'],
        ['C', 'Overhang on the curve', '4 / 5', '0 to 1', 'formula below'],
        ['D', 'Sway of the car', '4', '4', 'assumed, 3° of tilt'],
        ['E', 'Position of the laid track', '5', '5', 'assumed'],
        ['F', 'Finger gap', '25', '25', 'hatch design'],
        ['', 'Curved side', '183 / 259', '67 to 68', 'sum A to F'],
        ['', 'Straight side, B + D + E + F', '67 / 67', '67', '33 + 4 + 5 + 25'],
        ['', '<b>Finished width needed</b>', '<b>250 / 326</b>', '<b>134 / 135</b>', 'planned: 250 / 350; 140'],
        ['G H', 'Lining 12, framing 10', '44', '44', 'assumed, both sides'],
        ['', '<b>Rough width needed</b>', '<b>370</b>', '<b>179</b>', 'far face + 44, rounded']], (26, 168, 84, 54, 128))
    F = '<div style="display:flex;gap:10px;margin:7px 0 0">' + o.html() + '<div style="flex:1"><h2>C: a car is straight, the curve is not</h2><div style="margin:0 0 3px">Middle: <b>e<sub>m</sub> ≈ a² ÷ 8R</b> inwards. End: <b>e<sub>e</sub> ≈ (L² − a²) ÷ 8R</b></div>' + table(['mm', 'L', 'a', 'R 900', 'R 700', 'R 559'], [['85 ft car: e<sub>m</sub> / e<sub>e</sub>', '298', '208', '6.0 / 6.3', '7.7 / 8.1', '9.7 / 10.2'], ['Beer car: e<sub>m</sub>', '122', '155', '3.3', '4.3', '5.4']], (100, 26, 26, 50, 50, 52)) + '</div></div>'
    N = '<div style="margin-top:6px">' + ul(['<b>The beer car decides, not the longer car:</b> on the curve it reaches 33 + 3.3 = 36 mm from the track centre, the 85 ft car 18.5 + 6.3 = 25 mm. The can lies between the trucks and only swings inwards.', '<b>The turnout decides most:</b> 179 of the 370 mm is the distance between the tracks at the far face.', '<b>Tighter curve, wider opening:</b> 358 mm at 1007 mm radius, 407 at 700, 468 at 559.', '<b>Why 450 and not 400:</b> with the turnout laid 50 mm nearer to B, 411 mm is needed (50 mm nearer to the wall: 334). Next 50 mm step: 450 mm (18 in).', '<b>Height, all options:</b> 200 mm (8 in) rough, from 50 below to 150 above the rail. Finished 110 mm above it: car 80, tilt and rail 5, fingers 25.']) + '</div>'
    return page('Why does the opening at hatch 2 depend on the track plan?', 'The turnout after B stands inside the room, so two tracks pass the wall, already 108 to 179 mm apart. With one track, 200 mm (8 in) is enough.',
        '<div class="row">' + s.html() + '<div style="width:460px">' + T + F + N + '</div></div>',
        '<b>Method:</b> each car is moved along the track in steps, both truck centres on the track, and its outline is cut with the wall; a second, separate calculation agrees within 1 mm. Assumed: turnout 258 mm long, angle point 120 mm from its start. Car sizes from records or scaled. Finger gap: ISO 13854. Pink: closed to the finished width. Truck: swivelling wheel set.')
