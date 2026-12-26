"""Pair 3: permission, sensors, empty."""
from scene import *
from f2 import C1
def a():
    s = S(960, 196); L = lambda x, y, *q, c=INK, a='middle': s.tt(x, y, list(q), 12, c, a, head=0)
    # permission chain, all machine contacts closed (rest), relays without power
    y1, y2, y3 = 30, 72, 51
    s.ter(20, y3); s.t(12, y3 - 12, '24 V', 12.5, BL, 600); s.p(f'M23 {y3}H46V{y1}M46 {y3}V{y2}', BL, 1.6); s.dot(46, y3, BL)
    def ct(x, y, op=0): s.no(x, y, BL, 1.7, 0 if op else 1); s.dot(x - 11, y, BL); s.dot(x + 11, y, BL); return x - 11, x + 11
    def wire(y, x0, x1, xs, op=()):
        p = x0
        for i, x in enumerate(xs): q, r = ct(x, y, i in op); s.p(f'M{p} {y}H{q}', BL, 1.6); p = r
        s.p(f'M{p} {y}H{x1}', BL, 1.6)
    wire(y1, 46, 372, [110]); wire(y2, 46, 372, [170, 300]); s.p(f'M372 {y1}V{y2}', BL, 1.6); s.dot(372, y3, BL); wire(y3, 372, 524, [440]); s.coil(532, y3, BL, 1.7); s.p(f'M540 {y3}H566', BL, 1.6); s.zero(566, y3, BL)
    s.n(70, y1, 1); s.n(70, y2, 2); s.n(396, y3, 3); s.n(506, y3 - 19, 4)
    L(130, y1 - 8, 'barrel at \u201chome\u201d', a='start'); L(170, y2 - 9, 'cart at the bottom'); L(300, y2 - 9, 'guard of the lift shut'); L(440, y3 - 9, 'door shut'); s.t(532, y3 + 26, 'motor relay', 12.5, INK, 600, 'middle')
    # motor and brake
    def pw(y, lab, fuse, end):
        s.ter(20, y); s.t(12, y - 11, '24 V', 12.5, INK, 600); s.p(f'M23 {y}H62', INK, 1.9); s.fuse(62, y, INK, 1.9); s.t(62, y + 17, fuse, 12, GR, 400, 'middle'); p = 62
        for x in (170, 440, 556): s.no(x, y, INK, 1.9); s.p(f'M{p} {y}H{x-11}', INK, 1.9); p = x + 11
        s.p(f'M{p} {y}H{end}', INK, 1.9)
    pw(124, 'm', '3 A', 640); pw(168, 'b', '1 A', 640)
    for x, k, t in ((170, 5, 'emergency stop at A'), (440, 4, 'motor relay'), (556, 6, 'program alive')): s.p(f'M{x} 119V164', GR, 1, dash='4 3'); s.t(x, 147, t, 12, INK, 400, 'middle'); s.n(x - 26, 124 - 10, k)
    s.p(f'M440 119V96H532V{y3+32}', GR, 1, dash='4 3')
    s.r(640, 111, 62, 26, BG, INK, 1.3, 2); s.t(671, 128, 'driver', 12, INK, 400, 'middle', 0); s.p('M702 124H716', INK, 1.9); s.c(731, 124, 15, '#fff', INK, 1.8); s.t(731, 128.5, 'M', 13, INK, 600, 'middle', 0); s.t(731, 104, 'barrel motor', 12, INK, 400, 'middle')
    s.r(640, 157, 62, 22, BG, INK, 1.3, 2); s.t(671, 172, 'brake coil', 12, INK, 400, 'middle', 0); s.p('M702 168H724', INK, 1.9); s.zero(724, 168); s.t(738, 172, 'no current: spring brakes', 12)
    s.tt(600, 20, ['Drawn at rest, relays without power.', 'Current must pass from 24 V to the relay,', 'by path 1 or by path 2, and through the door.', 'Then the relay closes the motor and brake line.', '5 and 6 open the same two lines.'], 12, head=0)
    # place of the sensors
    q = S(300, 236); K = .7; vx, vy = 0, 700
    q.add(f'<svg x="0" y="0" width="300" height="230" viewBox="{vx} {vy} {300/K:.0f} {230/K:.0f}">' + scene([(186, 844.8), (119.4, 837.5), CANS[-5], CANS[-4]], 0, flap(14.5)) + '</svg>'); q.r(0, 0, 300, 230, 'none', '#b9bbc2', 1.1)
    P = lambda x, y: ((x - vx)*K, (y - vy)*K)
    for k, x, y in (('A', 172, 935), ('B', 214, 962), ('C', 128, 992), ('D', 190, 812), ('E', 272, 905), ('F', 350, 992), ('G', 350, 930), ('H', 52, 735)): u, v = P(x, y); q.c(u, v, 9, BL, '#fff', 1.4); q.t(u, v + 4.4, k, 12.5, '#fff', 600, 'middle', 0)
    T = table(['', 'Sensor', 'Type and place', 'What it is used for', 'Cut wire reads'], [
      ['A, B', '<b>Barrel \u201chome\u201d, \u201cload\u201d</b>', 'lever switches on cams, warm side, outside the back', 'path 1; ends of the two strokes', 'not in position: stops'],
      ['C', '<b>Door</b>', 'at the clear door, in front; two contacts', 'contact 3; the board compares both', 'open: stops'],
      ['D', '<b>Can waiting</b>', 'type not selected, above the barrel', 'a can is ready; empty or jammed if not', 'no can: orders wait'],
      ['E', '<b>Outlet jammed</b>', 'type not selected, at the flap', 'no next stroke while the flap is up', 'to be made \u201cjammed\u201d'],
      ['F', '<b>Cart at the bottom</b>', 'own contact on the bottom switch of the lift', 'path 2, with the guard', 'cart missing: stops'],
      ['G', '<b>Can on cart</b>', 'switch on the lift cart', 'proof of delivery, count \u2212 1', 'to be made \u201cno can\u201d'],
      ['H', '<b>Temperature</b>', '10 k\u03a9 sensor in the box', 'see the pages on cooling', 'fault, message']], (32, 120, 196, 168, 124))
    E = table(['Count of the computer', 'Switch D sees a can', 'Switch D sees no can'], [
      ['<b>1 or more</b>', 'normal: next order may be served', 'jam, or wrong count: order held, operator called'],
      ['<b>0</b>', 'wrong count: shown as \u201cno reading\u201d', '<b>empty:</b> orders wait until a refill is entered']], (110, 160, 200))
    B = ul(['<b>Count</b> = cans entered at the refill \u2212 cans seen on the cart. Not the strokes of the barrel are counted: a stroke without a can would count one too many.',
            '<b>Why two paths:</b> path 1 is closed at rest, so the board can test relay and brake. As soon as the barrel leaves \u201chome\u201d, only path 2 is left: no cart, no stroke.',
            '<b>No drop without a cart:</b> if the cart leaves or a door opens during the stroke, the relay falls off and the spring brakes, without any program.'])
    return page('What lets the barrel turn, and how does the fridge know that it is empty?', 'Contacts give the permission, not the program: cart at the bottom, guard and door shut. \u201cEmpty\u201d needs two witnesses: a switch and a count.',
        s.at(0, 48) + q.at(0, 256) + box(318, 254, 642, T) + '<div class="bx" style="left:0;top:506px;width:470px"><h2>Is it empty?</h2>' + E + '</div>' + box(494, 506, 466, B), NEXT + 'Sensor places in the picture: principle. Circuit designed on paper. \u201cProgram alive\u201d: a relay that falls off 0.1 s after the program stops sending pulses. Rule for the count: proposed; how a refill is entered is open.')
def b():
    # full chain
    s = S(960, 206); y1, y2, y3 = 34, 88, 61
    c = BL
    s.ter(16, y3, c); s.t(8, y3 - 12, '24 V', 12.5, c, 600); s.p(f'M19 {y3}H40V{y1}M40 {y3}V{y2}', c, 1.6); s.dot(40, y3, c)
    def R(y, x0, x1, els):
        p = x0
        for k, x in els:
            if k == 'ct': s.no(x, y, c, 1.7, 1); s.dot(x - 11, y, c); s.dot(x + 11, y, c); q, r = x - 11, x + 11
            else: q, r = getattr(s, k)(x, y, c, 1.6)
            s.p(f'M{p} {y}H{q}', c, 1.6); p = r
        s.p(f'M{p} {y}H{x1}', c, 1.6)
    R(y1, 40, 372, [('ct', 110), ('dio', 334)]); R(y2, 40, 372, [('ct', 110), ('ct', 214), ('dio', 334)]); s.p(f'M372 {y1}V{y2}', c, 1.6); s.dot(372, y3, c)
    R(y3, 372, 506, [('ct', 424)]); s.no(517, y3, c, 1.7); R(y3, 528, 640, []); s.coil(648, y3, c, 1.7); s.p(f'M656 {y3}H684', c, 1.6); s.zero(684, y3, c)
    for x, y, t in ((110, y1 - 10, 'barrel \u201chome\u201d'), (110, y2 + 19, 'cart at bottom'), (214, y2 + 19, 'guard, contact 3'), (424, y3 - 11, 'door'), (517, y3 - 15, 'K-RUN'), (648, y3 - 16, 'K-P, 15 mA')): s.t(x, y, t, 12, INK, 400, 'middle')
    # copies to the board
    for y in (y1, y2):
        s.dot(268, y, c); yy = y + 0; s.p(f'M268 {y}V{y+(20 if y == y1 else 26)}', c, 1.2)
    s.r(246, y1 + 18, 44, 15, '#fff', c, 1.2, 2); s.t(268, y1 + 30, 'opto', 12, c, 400, 'middle', 0); s.r(246, y2 + 24, 44, 15, '#fff', c, 1.2, 2); s.t(268, y2 + 36, 'opto', 12, c, 400, 'middle', 0); s.t(296, y1 + 30, 'IN4', 12, GR); s.t(296, y2 + 36, 'IN3', 12, GR)
    # alive relay
    ya = 132; s.ter(424, ya, c); s.t(408, ya - 10, '24 V', 12, c, 600); s.p(f'M427 {ya}H463', c, 1.6); s.nc(474, ya, c, 1.6); s.p(f'M485 {ya}H640', c, 1.6); s.coil(648, ya, c, 1.7); s.p(f'M656 {ya}H700', c, 1.6); s.t(474, ya + 18, 'K-P at rest', 12, INK, 400, 'middle'); s.t(648, ya + 26, 'K-RUN, 15 mA', 12, INK, 400, 'middle')
    s.dot(560, y3, c); s.p(f'M560 {y3}V{ya}', c, 1.6); s.dot(560, ya, c)
    for yy in (88, 106): s.p(f'M553.5 {yy-5}H566.5L560 {yy+6}z', c, 1.2, '#fff'); s.p(f'M553.5 {yy+6}H566.5', c, 1.4)
    s.t(574, 101, 'hold', 12, GR)
    s.r(700, ya - 13, 60, 26, BG, INK, 1.2, 2); s.t(730, ya + 4, 'timer', 12, INK, 400, 'middle', 0); s.p(f'M730 {ya+13}V{ya+24}', INK, 1.2); s.t(730, ya + 38, 'pulses from', 12, INK, 400, 'middle'); s.t(730, ya + 52, 'the program', 12, INK, 400, 'middle')
    s.tt(790, 20, ['K-P: motor relay', '4 poles, 24 V, 6 A at 30 V DC', 'K-RUN: alive relay, same family', 'Type: Omron G7SA, proposed'], 12, dy=14.5)
    s.tt(790, 92, ['Each relay watches the other', 'K-RUN can close only while K-P', 'rests; then K-P may close and', 'holds K-RUN. A welded K-P keeps', 'K-RUN out: motor off, brake on.'], 12, dy=14.5)
    s.t(8, 158, 'Current through the contacts: 34 mA, from the fridge\u2019s own 24 V supply', 12.5, INK, 600); s.tt(8, 174, ['K-P 15, K-RUN 15, opto 4. An opto passes a signal by light,', 'so the 24 V never touches the 3.3 V of the board.', 'Diodes: neither path can feed the copy of the other.'], 12, head=0, dy=14.5)
    # input ladder
    d = S(316, 170); d.ter(20, 16); d.t(28, 14, '3.3 V', 12, INK, 600); d.p('M20 19V30', INK, 1.4); d.r(15, 30, 10, 26, '#fff', INK, 1.3); d.t(30, 47, '10 k\u03a9', 12); d.p('M20 56V70H70', INK, 1.4); d.dot(20, 70); d.p('M20 70V136', INK, 1.4); d.res(84, 70); d.p('M97 70H130', INK, 1.4); d.t(84, 60, '4.7 k\u03a9', 12, INK, 400, 'middle'); d.r(130, 58, 58, 24, BG, INK, 1.2, 2); d.t(159, 74, 'board', 12, INK, 400, 'middle', 0); d.p('M112 70V88M104 88H120M104 92H120M112 92V100', INK, 1.3); d.zero(112, 100); d.t(124, 97, '100 nF', 12)
    d.p('M20 136H34', INK, 1.4); d.res(47, 136); d.p('M60 136H92', INK, 1.4); d.t(47, 126, '2.2', 12, INK, 400, 'middle')
    for x, n, R_ in ((112, 'a', '4.7'), (196, 'b', '10')):
        d.no(x + 8, 136, INK, 1.6); d.p(f'M{x-20} 136H{x-3}M{x+19} 136H{x+64 if n == "a" else x+44}', INK, 1.4); d.t(x + 8, 120, n, 12.5, INK, 600, 'middle'); d.p(f'M{x-10} 136V156H{x-5}M{x+21} 156H{x+26}V136', INK, 1.3); d.r(x - 5, 151.5, 26, 9, '#fff', INK, 1.3); d.t(x + 30, 160, R_, 12)
    d.zero(240, 136)
    V = table(['Switches', 'Volts'], [['shorted wire', '0'], ['a and b closed', '0.60'], ['a open', '1.35'], ['b open', '1.81'], ['both open', '2.07'], ['cut wire', '3.3']], (100, 40), (1,))
    I = table(['Input', 'a', 'b'], [['IN1', '\u201chome\u201d', '\u201cload\u201d'], ['IN2', 'door, contact 2', 'can waiting'], ['IN3', 'outlet jammed', 'cart at bottom, copy'], ['IN4', '\u201chome\u201d, copy', 'motor feed present'], ['IN6', 'temperature', 'alone, volts']], (42, 104, 124))
    M = table(['Time *', 'Message on the lift cable', 'Condition'], [
      ['\u221280 s', 'computer to fridge: CAN, order number', 'cart at bottom, train coming'],
      ['\u221279 s', 'fridge tests itself: pulses off for 0.3 s', 'motor feed goes off, returns'],
      ['\u221270 s', 'lift to computer: CAN ON CART', 'steady for 1 s'],
      ['else', 'lift to computer: NO BEER after 30 s', 'no second can; operator']], (52, 236, 172))
    F = table(['Fault', 'Effect', 'Found by'], [
      ['\u201cHome\u201d contact stuck closed', 'stroke possible without a cart', 'its copy must open in every stroke: next stroke refused'],
      ['Cart contact stuck closed', 'the same', 'copy compared with the position of the lift, every can'],
      ['Door contact stuck closed', 'barrel can turn with an open door', 'two contacts compared at every refill'],
      ['K-P welded', 'none: K-RUN stays out', 'feed does not return'],
      ['Program frozen', 'relays fall off after 0.1 s, brake on', 'fridge silent for 3 s'],
      ['Power returns', 'nothing moves: position unknown', 'operator resets; slow run to \u201chome\u201d']], (150, 150, 160))
    TT = ul(['<b>Each contact</b> opened by hand during a stroke: motor off and brake on without program.', '<b>Program frozen</b> with the motor turning: off within 0.2 s.', '<b>Two-switch inputs:</b> 1,000 changes with a long cable and running motor.', '<b>Count:</b> 24 cans in, 24 out; then one taken by hand: \u201cno reading\u201d must appear.'])
    return page('What lets the barrel turn, and how does the fridge know that it is empty? In detail', 'Two relays that watch each other, five board inputs for nine signals, and a test before every can.',
        s.at(0, 50) + box(0, 262, 320, '<h2>Two switches on one pair of wires</h2>') + d.at(0, 276) + box(340, 262, 140, V) + box(0, 444, 480, I) +
        box(500, 262, 460, M) + box(500, 374, 460, F) + box(0, 565, 480, '<h2>Tests</h2>' + TT), '* Before the train stands at A. Board: Rev H machine board, five working inputs. a, b: switches; resistors in k\u03a9 across them. Opto: optocoupler. Lift cable: shared data cable, 19,200 bit/s; fridge has address 2. Program not written; nothing constructed or tested.')
