from kit import *
def make():
    s = S(); t = s.t; k = 1.18; X = lambda x: 6 + (x - 20)*k; Z = lambda z: 236 - z*k
    def bx(x0, x1, z0, z1, f='#fff', st=INK, sw=1.1, dash=''): s.r(X(x0), Z(z1), (x1 - x0)*k, (z1 - z0)*k, f, st, sw, 0, dash)
    def poly(pts, st, sw=2.2, dash='', dx=0, f='none'): s.p('M' + 'L'.join(f'{X(x + dx):.1f} {Z(z):.1f}' for x, z in pts), st, sw, f, dash)
    bx(135, 300, -24, -4, '#ecebe6', GR); 
    for x in (185, 201): bx(x - 1.5, x + 1.5, -4, 0, GN, GN, .5)
    bx(170.5, 215.5, 0, 80, 'none', RD, 1.2, '5 3')
    bx(175, 211, 9.7, 13, LG); [s.c(X(x), Z(4.8), 4.6*k, INK, INK, 0) for x in (185, 201)]
    s.c(X(193), Z(47), 33*k, AM, AMD, 1.5); t(X(193), Z(47) + 5, 'can', 13, INK, 600, 'middle', 0)
    # plates, open and closed (29.5 mm further in)
    for dx, d, w in ((0, '', 4), (29.5, '4 3', 1.3)): poly([(161.9, 20), (138, 18.6)], BL, w, d, dx); poly([(227.4, 21), (253, 21)], BL, w, d, -dx)
    for x0, x1, xt in ((133, 178, 0), (225, 293, 0)): bx(x0, x1, 92, 110, '#d9dade', GR)
    for x in (141, 248): bx(x - 3, x + 3, 22, 92, '#b9bcc4', GR, .8)
    t(X(259), Z(98), 'one motor', 12.2, INK, 400, 'middle', 0)
    # wall lift cart and ghost can
    bx(20, 32, -40, 118, '#d9dade', 'none'); t(X(26), Z(125), 'wall', 12.2, GR, 400, 'middle')
    poly([(56, 60), (56, 10), (112, 12), (112, 16), (131, 15)], INK, 2.2); s.c(X(92), Z(45.5), 33*k, 'none', AMD, 1.2, '5 4')
    s.tt(X(92), Z(-14), ['wall lift, at', 'the top and empty'], 12.2, a='middle', head=0)
    s.ar(X(262), Z(33), X(240), Z(33), BL, 1.6); s.ar(X(122), Z(33), X(146), Z(33), BL, 1.6)
    s.l(X(161.9), Z(21), X(161.9), 292, GR, .8); s.l(X(227.4), Z(21), X(227.4), 292, GR, .8); s.l(X(170.5), Z(0), X(170.5), 280, RD, .8); s.l(X(215.5), Z(0), X(215.5), 280, RD, .8)
    t(X(161.9) - 5, 285, '8.6', 12.2, INK, 600, 'end'); t(X(227.4) + 5, 285, '11.9 mm free, plates open', 12.2, INK, 600); t(X(193), 278, '45', 12.2, RD, 400, 'middle'); t(X(193), Z(83), 'space for trains', 12.2, RD, 400, 'middle')
    # permission circuit
    x0 = 372; ya, yb, yc = 112, 178, 238; t(x0, 62, 'Three ways lead to the motor; one must be closed', 13.5, INK, 600)
    t(x0, yb + 4, '24 V'); s.p(f'M{x0+28} {yb}H{x0+40}M{x0+40} {ya}V{yb}', BL, 1.5); s.dot(x0 + 40, yb)
    def nm(x, y, a, b='', c=INK): t(x, y - 15, a, 12.2, c, 600, 'middle'); t(x, y + 18, b, 12, GR, 400, 'middle')
    s.row(ya, x0 + 40, 812, [('ct', 492), ('ct', 566)]); nm(492, ya, 'left open', 'K-C1'); nm(566, ya, 'right open', 'K-C2'); s.n(424, ya, 1, BL)
    s.row(yb, x0 + 40, 812, [('ct', 452, dict(on=0)), ('ct', 520, dict(on=0)), ('ct', 612, dict(on=0)), ('ct', 688, dict(on=0)), ('ct', 762, dict(on=0))])
    nm(452, yb, 'K-R1', 'at rest'); nm(520, yb, 'K-R2', 'at rest'); nm(612, yb, 'car in place', 'CS'); nm(688, yb, 'lift at top', 'and empty, 1'); nm(762, yb, 'lift at top', 'and empty, 2')
    s.dot(560, yb); s.p(f'M560 {yb}V{yc}', BL, 1.5); s.row(yc, 560, 812, [('ct', 662, dict(on=0))]); nm(662, yc, 'can past the release point', 'REL'); s.n(579, yb, 2, BL); s.n(579, yc, 3, BL)
    s.p(f'M812 {ya}V{yc}', BL, 1.5); s.dot(812, yb); s.row(yb, 812, 936, [('ct', 846), ('coil', 906)]); nm(846, yb, 'plates', 'coupled'); t(906, yb - 17, 'K-P', 12.2, INK, 600, 'middle'); s.zero(936, yb); s.tt(870, yb + 26, ['permission:', 'motor supply'], 12.2, head=0)
    s.tt(x0, 270, ['Drawn with the plates open and a train passing: way 1 is closed, the track is on, the motor stands.', 'If the plates start by mistake, way 1 opens after 2 mm; ways 2 and 3 are open while the track is on: motor off.'], 12.2, head=0)
    T = table(['', 'What happens', 'Allowed', 'Way that feeds the motor', 'Track at B', 'If a proof is missing'], [
        ['1', 'Train stops, track goes off, car is proven', '0 to 2 s', '1: both plates stand open', 'off: both rail relays at rest', 'plates stay open, train is held'],
        ['2', 'One motor closes both plates, 29.5 mm each; their edges lift the can', '2 to 10 s', '2: track off, car in place, wall lift at the top and empty by two sensors', 'off, now also by the plates', 'motor off, spring opens the plates, can sinks back onto the car'],
        ['3', 'At 27.2 mm the can tips over the left edge and rolls onto the wall lift', '10 to 20 s', '3: track off and release point passed; the arriving can opens way 2', 'off', 'no “arrived” from two sensors: train is held, operator called'],
        ['4', 'Motor driver off; the spring opens the plates', '20 to 26 s', 'none after 2 mm: REL opens; way 1 closes again when both stand open', 'off', 'not open within 3 s: rails stay dead, operator called'],
        ['5', 'Both plates open, car seen empty; order RELEASE', '27.5 s', '1', 'on, tested relay by relay', 'train is held']], (16, 236, 66, 256, 168, 218))
    b1 = ul(['<b>Why each plate has its own relay:</b> K-C1 stands in clear line 1, K-C2 in clear line 2. One stuck switch still leaves one rail relay open.'])
    b2 = ul(['<b>Why a spring for every return:</b> the way out without power is tried with every can, not only in an emergency.'])
    return page('How does the unloader at B stay clear of the train?', 'Its plates close only over dead track, under the right car and toward an empty wall lift. A spring opens them after every can.', s,
        [box(0, 308, 960, T), box(0, 562, 466, b1), box(496, 562, 464, b2), box(0, 602, 960, '<b>Price:</b> B lies on the only main line. If the unloader stops half way, a stop button is pressed or the 24 V fails there, the whole loop waits for an operator.')],
        'End view to scale, mm, sizes from the design files of the unloader; dashed blue: plates closed. Times are allowances. K-C1, K-C2: relays fed by the two “plate open” switches. Switching the track off at B is recommended, not decided. Switch at the release point: see the next page. On paper.', 1)
