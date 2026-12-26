from kit import *
def a():
    s = D(960, 344); k = 1.72; P = turnout(s, 178, 158, k)
    X = lambda x, y=0: P(x, y)
    # tie bar, link, servo, switches
    tx = 10; x, y = X(tx); s.r(x - 5, y - 40, 10, 84, '#55585f', INK, 1, 2)
    s.r(x - 92, y - 104, 62, 34, '#d9dade', INK, 1.4, 2); s.c(x - 44, y - 87, 8, '#fff', INK, 1.3); s.l(x - 44, y - 87, x - 22, y - 74, INK, 4); s.p(f'M{x-22} {y-74}q8 4 6 -6q-8 -8 -8 4q2 10 16 18l8 21', GR, 2)
    s.r(x + 12, y - 48, 34, 16, LB, BL, 1.5, 2); s.l(x + 5, y - 36, x + 12, y - 40, BL, 2.2)
    s.r(x + 12, y + 32, 34, 16, LB, BL, 1.5, 2); s.l(x + 5, y + 39, x + 12, y + 39, BL, 2.6)
    # beams
    def beam(cx, cy, dy=0):
        (a, b), (c, e) = X(cx, cy - 25), X(cx, cy + 25); s.l(a, b, c, e, BL, 1.8, '5 4'); s.r(a - 4, b - 9, 8, 10, INK); s.r(c - 4, e - 1, 8, 10, INK)
    beam(-55, 0)
    for cy in (0, off(313)):
        (a, b), (c, e) = X(313, cy - 19), X(313, cy + 19); s.l(a, b, c, e, BL, 1.8, '5 4'); s.r(a - 4, b - 7, 8, 8, INK); s.r(c - 4, e - 1, 8, 8, INK)
    # dimensions
    d = X(0, 0)[1] + 114
    for q in (-55, 0, 258, 313): s.l(X(q)[0], d - 8, X(q)[0], d + 5, GR, .9)
    s.dim(X(-55)[0], d, X(0)[0], d, '55'); s.dim(X(0)[0], d, X(258)[0], d, 'turnout, approximately 258 mm (10 in) long, 12°', X(150)[0]); s.dim(X(258)[0], d, X(313)[0], d, '55')
    # callouts
    s.n(9, 15, 2); s.tt(24, 19, ['Light beam at each end', 'three beams: a car blocks the light']); s.lead(64, 38, X(-55)[0], X(-55, -18)[1])
    s.n(253, 15, 4); s.tt(268, 19, ['Servo, glued to the board', 'small motor that turns to a set angle;', 'steel link with a loop as a spring'], 12.5); s.lead(264, 42, x - 34, y - 98)
    s.n(505, 15, 5); s.tt(520, 19, ['Siding switch', 'pressed when the points', 'are set for the siding'], 12.5, hc=BL); s.lead(516, 50, x + 40, y - 46)
    s.n(360, 303, 5); s.tt(375, 307, ['Main switch, pressed here', 'the points are drawn set for the main track'], 12.5, hc=BL); s.lead(356, 294, x + 34, y + 48)
    s.n(690, 15, 3); s.n(712, 15, 7); s.tt(727, 19, ['Frog, with its own feed', 'the metal piece where the rails', 'cross; two relays connect it to the', 'rail that fits the route, or to none'], 12.5, hc=GN); s.lead(708, 48, X(XF, 6)[0], X(0, 4)[1])
    s.n(9, 303, 6); s.tt(24, 307, ['Points, tie bar and spring', 'two moving rails joined by a bar; the', 'turnout has a spring that holds either end'], 12.5); s.lead(174, 296, x - 3, y + 38)
    s.t(X(330)[0] + 26, X(0, 0)[1] + 4, 'main track', 12.5, GR); s.t(X(330)[0] + 26, X(0, off(338))[1] + 6, 'siding', 12.5, GR)
    s.n(727, 303, 1); s.tt(742, 307, ['Turnout hut, not drawn', 'beside the track, 250 mm (10 in) long;', 'takes the order, checks, switches'], 12.5)
    T = table(['', 'What happens', 'How it works', 'Time', 'If this step fails'], [
        ('1', '<b>Order arrives</b>', 'The command station sends it once, as a data packet on the supply of the rails (DCC). A light coupler passes it into the hut: no wire joins the 15 V of the rails to the 5 V of the controller', '0.03 s', 'Nothing moves. Alarm after 5 s, no repeat'),
        ('2', '<b>Hut checks</b>', 'All three beams clear; all signals of this turnout at Stop, for 30 s already; no other move under way', '0.03 s', 'Order refused and discarded'),
        ('3', '<b>Frog off</b>', 'The feed relay opens. Halfway, the points fit neither route, so a live frog could short the two rails', '0.03 s', 'Contact welded: a wheel at the frog may short the rails, the supply trips'),
        ('4', '<b>Servo moves</b>', 'The servo relay switches on 5 V, then the program turns the servo slowly to the other end. The link moves the tie bar', '1 s*', 'Jam: servo off after 2 s at most, position unknown, no train'),
        ('5', '<b>Switch proves</b>', 'The tie bar presses the switch of the new end; the other one must be released', '0.02 s', 'None or both pressed: not proven, frog dead'),
        ('6', '<b>Servo off</b>', 'The relay opens. From now on only the spring of the turnout holds the points', '0.02 s', 'Relay stuck on: seen at the servo supply'),
        ('7', '<b>Frog on, report</b>', 'The feed relay closes. The hut reports the position on the network; only then may a signal clear', '0.08 s', 'No report: the route stays closed')], (16, 108, None, 46, 242))
    body = s.html() + T + '<div class="c2 mt"><div>' + ul(['<b>A car breaks a beam during the move:</b> servo off at once, frog stays dead, position unknown. A new order is needed once the beams are clear.']) + '</div><div>' + ul(['<b>Why switches at the tie bar:</b> the servo reports nothing back. A link that slipped off would go unnoticed at the servo, not at the tie bar.']) + '</div></div>'
    return page('How Does a Turnout Change Its Route?', 'A servo moves the points, a spring holds them, a switch proves them. Order to proof: approximately 1.2 s. No proof, no train.', body,
        pair('Plan, along the track to scale; servo and switches enlarged. * Allowance, not measured; the other times are calculated or planned. Turnout Peco SL-E88 or SL-E89, length as published by the maker, not measured. Turnouts and servos are installed on the test track, the rest is designed on paper.'))
def b():
    s = D(960, 288); x0, pps = 196, 590; T = lambda t: x0 + t*pps; H = 20
    ev = [0, .0295, .0595, .0845, .0995, 1.0995, 1.1195, 1.1445, 1.1595, 1.2]
    s.t(0, 12, 'One move from main to siding, drawn over time', 13.5, INK, 600)
    for i in range(0, 13, 2): s.l(T(i/10), 22, T(i/10), 256, LG, .9); s.t(T(i/10), 272, f'{i/10:.1f}' + (' s' if i == 12 else ''), 12, GR, 400, 'middle')
    rows = [('Order on the rails', INK, [(0, .0295)], 'four copies, 29.5 ms'), ('Beams read, one at a time', BL, 'beams', ''), ('Frog permission, pin D8', BL, [(-.02, .0595), (1.1445, 1.25)], ''), ('Servo pulse, pin D9', BL, [(.0845, 1.1395)], 'first the present end, then a slow ramp to the new end'), ('Servo supply, pin D6', BL, [(.0845, 1.1195)], 'off after 2 s at the latest, whatever happens'),
        ('Points', INK, 'ramp', ''), ('Wire A: main switch', BL, [(-.02, .17)], ''), ('Wire B: main switch released', BL, [(.17, 1.25)], ''), ('Wire X: exactly one end proven', BL, [(-.02, .17), (1.0995, 1.25)], 'dead while the points travel: the frog cannot be live'), ('Rail relay, by wire B and X', GN, [(1.1145, 1.25)], ''), ('Frog live', GN, [(-.02, .0645), (1.1595, 1.25)], '')]
    for i, (n, c, d, note) in enumerate(rows):
        y = 40 + i*H; s.t(0, y, n, 12.5, INK, 400)
        if d == 'beams':
            for j in range(26):
                for m in range(3): s.r(T(.0295 + j*.0435 + m*.0125), y - 9 + m*3.4, 4, 2.6, c)
            continue
        if d == 'ramp': s.p(f'M{T(-.02):.1f} {y+1}H{T(.0995):.1f}L{T(1.0995):.1f} {y-11}H{T(1.25):.1f}', c, 1.8); s.t(T(.03), y - 4, 'main', 12, GR); s.t(T(1.25), y - 14, 'siding', 12, GR, 400, 'end'); continue
        s.l(T(-.02), y + 1, T(1.25), y + 1, LG, 1)
        hb = 14 if i in (3, 4) else 10
        for a1, a2 in d: s.r(T(a1), y + 1 - hb, max(3, (a2 - a1)*pps), hb, c)
        if note: s.t(T(.0295) + 8 if i == 0 else T(.45), y - 1 if i in (0, 8) else y - 2, note, 12, GR if i in (0, 8) else '#fff', 400, 'start', 1 if i in (0, 8) else 0)
    y = 256; s.l(T(1.0995), 24, T(1.0995), y, RD, 1, '4 3'); s.t(T(1.0995) - 5, 32, 'siding switch closes', 12, RD, 400, 'end')
    bud = table(['Time from the order to a proven route', 's', 'Basis'], [('Order, four copies of the packet', '0.030', 'calculated from the packet length'), ('Three beams read', '0.030', '3 x 10 ms, allowance'), ('Wait until the feed relay is open', '0.025', 'planned, to be measured'), ('Servo relay closes', '0.015', 'data sheet, maximum'), ('Servo travel, programmed ramp', '1.000', 'allowance, bench test'), ('Switch steady', '0.020', 'planned'), ('Report on the network and at the main computer', '0.032', 'calculated, 20 ms of it allowance'), ('Command station reads the proof', '0.050', 'its cycle, from the program code'), ('<b>Sum</b>', '<b>1.20</b>', 'frog live at 1.16 s')], (None, 44, 178), (1,))
    ref = table(['The hut refuses an order while', 'Reason'], [('a signal of this turnout shows more than Stop, or did in the last 30 s', 'a train may be on its way; 30 s is proposed'), ('a beam is blocked, or its state is unknown', 'unknown always counts as occupied'), ('a beam was blocked since the last clear signal, and beams and train detector have not since read clear together', 'a car may stand between the beams'), ('the hut has restarted and has not yet seen all clear', 'nothing moves at power-up'), ('another move runs, or the 5 V for the servo is low', 'half a move is worse than none')], (264, None))
    body = s.html() + f'<div class="c2 mt"><div>{bud}</div><div>{ref}</div></div>'
    body += '<div class="c2 mt"><div>' + ul(['<b>Beams during the move:</b> each one is read at least every 50 ms. At 30 scale mph (154 mm/s) a car moves 8 mm in that time.', '<b>Where the points rest after a stopped move</b> is not known yet. Test: push the tie bar to the middle with the servo off, let go, note the end it takes.']) + '</div><div>' + ul(['<b>Why the pulse comes first:</b> without a pulse the servo could jump when its supply comes on. Whether it still twitches is a bench test.', '<b>Why the order is never repeated or stored:</b> points that move minutes later, when a beam clears by chance, could move in front of a train.']) + '</div></div>'
    return page('How Does a Turnout Change Its Route? In Detail', 'Eleven signals over 1.2 s: what is switched, what is read, and in which order.', body, 'Bars: on, or live. Point travel drawn as a straight line; the moment a switch lets go depends on its travel and is not known yet. Pins: numbers of the controller, an Arduino Mega 2560. Calculated from the design of the test track; nothing measured, program not written.')
