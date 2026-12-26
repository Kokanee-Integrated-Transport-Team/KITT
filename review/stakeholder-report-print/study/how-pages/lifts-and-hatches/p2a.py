from kit import *
def make():
    s = S(); t = s.t; R = (92, 114)
    s.r(0, 74, 104, 58, BG, INK, 1.4, 4); s.tt(52, 96, ['Track power', '15 V, trips at', '2 or 3 A'], 12.4, a='middle', halo=0)
    for y in R:
        s.row(y, 104, 700, [('ct', 200), ('ct', 250), ('ct', 446), ('ct', 496)], GN); s.l(700, y, 760, y, GN, 1.5)
    s.p(f'M700 {R[1]}H760', GN, 1.5)
    for x, a in ((225, 'hatch relays'), (471, 'rail relays')): t(x, 62, a, 12.4, INK, 600, 'middle')
    for x, a in ((200, 'K4a'), (250, 'K4b'), (446, 'K-R1'), (496, 'K-R2')): t(x, 79, a, 12, GR, 400, 'middle'); s.l(x, R[0] - 4, x, R[1] - 4, GR, 1, '3 2')
    t(348, 86, 'supply line, 10 m (33 ft)', 12, GR, 400, 'middle')
    # detector on one rail wire
    s.r(600, 80, 76, 24, '#fff', INK, 1.3, 2); t(638, 96, 'detector', 12.4, INK, 600, 'middle', 0); t(638, 74, 'trips at 8 mA', 12, GR, 400, 'middle')
    # track, plan view
    P = (226, 248)
    for y in P: s.r(330, y - 2, 110, 4, GN); s.r(444, y - 2, 396, 4, GN); s.r(844, y - 2, 116, 4, GN)
    for x in range(338, 960, 14): s.r(x, 219, 4, 36, LG)
    for y in P: s.r(330, y - 2, 109, 4, GN); s.r(445, y - 2, 394, 4, GN); s.r(845, y - 2, 115, 4, GN)
    for x in (442, 842): s.l(x, 212, x, 262, RD, 2)
    s.p(f'M760 {R[0]}H790V{P[0]-2}M760 {R[1]}H774V{P[1]-2}', GN, 1.5); s.c(774, P[0], 5, '#fff', '#fff', 0); s.r(766, P[0] - 2, 16, 4, GN); s.p(f'M774 {P[0]-14}V{P[1]-2}', GN, 1.5)
    s.p(f'M350 {R[0]}V{P[0]-2}M364 {R[1]}V{P[1]-2}', GN, 1.5); s.dot(350, R[0], GN); s.dot(364, R[1], GN)
    s.r(386, 214, 92, 46, '#e9eaee', INK, 1.3, 5); s.add(f'<rect x="386" y="214" width="92" height="46" rx="5" fill="none" stroke="{INK}"/>')
    for x in (400, 412, 452, 464):
        for y in P: s.c(x, y, 3, INK, INK, 0)
    t(432, 241, 'locomotive', 12, INK, 600, 'middle', 0); s.ar(484, 237, 508, 237, INK, 1.6)
    s.tt(552, 176, ['Track section at the lift', 'A 2.0 m (6 ft 7 in), B 2.2 m (7 ft 3 in)'], 12.4)
    s.lead(442, 276, 442, 262, RD); s.tt(442, 290, ['Both rails cut, opposite each other', 'wheels still on live track bridge the cut'], 12.2, a='middle', hc=RD)
    t(842, 276, 'second cut', 12.2, RD, 600, 'middle'); t(960, 208, 'live track', 12.2, GN, 400, 'end'); t(842, 290, 'the same', 12.2, INK, 400, 'middle')
    # zone controller
    s.r(0, 196, 250, 108, BG, INK, 1.4, 4); s.tt(12, 216, ['Zone controller', 'compares four readings; none', 'of them alone says “track off”:', 'tap 1, tap 2, rail relays at rest,', 'detector and beams'], 12.4, dy=17, halo=0)
    for x, y0, y1, xb, a in ((140, R[1], None, 140, 'tap 1'), (540, R[1], 176, 224, 'tap 2'), (471, R[1] + 12, 160, 196, ''), (638, 104, 144, 168, '')):
        if y1 is None: s.dot(x, y0); s.ar(x, y0, x, 196, BL, 1.3)
        else: s.p(f'M{x} {y0}V{y1}H{xb}', BL, 1.3); s.ar(xb, y1, xb, 196, BL, 1.3)
        if a == 'tap 2': s.dot(x, y0)
    t(133, 150, 'tap 1', 12.2, BL, 600, 'end'); t(546, 132, 'tap 2', 12.2, BL, 600); t(384, 172, 'tap 2: voltage arrives', 12, BL); t(384, 156, 'both rail relays at rest', 12, BL); t(384, 140, 'detector', 12, BL)
    s.r(462, R[1] + 8, 18, 7, BL, 'none')
    T = table(['State', 'Tap 1, ahead', 'Tap 2, behind', 'Rail relays', 'What it means', 'What follows'], [
        ['Live', 'voltage', 'voltage', 'both in', 'track at the lift is on', 'a train may be sent, once detector and beams have been clear for 3 s'],
        ['Held', 'voltage', 'none', 'both at rest', 'switched off, by an order or by a contact of lift, plates or arms', 'counts as occupied. Rest state of A; only the order RELEASE ends it'],
        ['Machine', 'voltage', 'none', 'both at rest', 'as held, and a clear line is open: lift or plate stands in the way', 'counts as occupied'],
        ['Feed broken', 'voltage', 'none', 'both in', 'a hatch has just left “open”, or the supply line is cut', 'K-H opens; compared with the report of the hatch'],
        ['All track off', 'none', 'none', 'any', 'a stop, a hatch or a supply has cut all track', 'K-H opens; restart by an operator'],
        ['Unknown', 'any other reading, or no message for 250 ms', '', '', 'a contact, a wire or the controller is faulty', '<i>all trains stop, operator called</i>']], (84, 88, 92, 84, 292, 320))
    T = T.replace('<td class="">any other reading, or no message for 250&nbsp;ms</td><td class=""></td><td class=""></td>', '<td colspan="3">any other reading, or no message for 250&nbsp;ms</td>')
    b1 = ul(['<b>Why both rails:</b> current needs both. One bridged contact, or a stray feed on one rail, cannot keep the section on.', '<b>Why the detector cannot prove “empty”:</b> it measures the current a train takes. Dead track carries none, so it always reads empty.', '<b>How fast:</b> 70 ms at most from the order to dead track; read back after 250 ms.'])
    b2 = ul(['<b>Why tap 2:</b> a locomotive on the cut makes the section live again through its own wheels. Tap 2 sees it, “car in place” is withdrawn and the lift stops.', '<b>How long the section must be:</b> longer than the train needs to go dead and roll out; see the page on trains that do not stop.'])
    return page('How is the track at a lift switched off, and proven off?', 'Two relays open both rails. Then voltage is measured ahead of them and behind them, so “off” is read on the track and not taken from the order.', s,
        [box(0, 326, 960, T), box(0, 532, 466, b1), box(496, 532, 464, b2)],
        'Schematic, drawn with the track on. Tap: a branch through two resistors to a light coupler. Detector: train detector BD20. The same circuit stands at A and at B, where switching the track off is recommended, not decided. Designed on paper.', 1)
