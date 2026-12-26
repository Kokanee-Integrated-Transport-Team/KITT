from kit import *
def a():
    s = D(960, 338); k = 1.62; P = turnout(s, 166, 118, k, live=0); X = lambda x, y=0: P(x, y)
    # a car standing between the beams, and one in a beam
    def car(x, y, L, c, t):
        a, b = X(x, y - 17); s.r(a, b, L*k, 34*k, c, INK, 1.2, 3); s.t(a + L*k/2, b + 17*k + 4, t, 12.5, INK, 600, 'middle', 0)
    car(70, 0, 105, '#f6d9dc', 'car no beam sees')
    def beam(cx, cy, h, n, blocked=0):
        (a, b), (c, e) = X(cx, cy - h), X(cx, cy + h); s.l(a, b, c, e, BL, 2, '6 4'); s.r(a - 5, b - 11, 10, 12, INK); s.r(c - 5, e - 1, 10, 12, INK); return a, b, e
    q = beam(-55, 0, 25, 1); u = beam(313, 0, 19, 2); v = beam(313, off(313), 19, 3)
    s.t(q[0], q[1] - 16, 'beam 1', 12.5, BL, 600, 'middle'); s.t(u[0], u[1] - 16, 'beam 2', 12.5, BL, 600, 'middle'); s.t(v[0] + 10, v[2] + 14, 'beam 3', 12.5, BL, 600)
    d = 240
    for z in (-55, 0, 258, 313): s.l(X(z)[0], d - 8, X(z)[0], d + 5, GR, .9)
    s.dim(X(-55)[0], d, X(0)[0], d, '55'); s.dim(X(0)[0], d, X(258)[0], d, 'turnout, approximately 258'); s.dim(X(258)[0], d, X(313)[0], d, '55')
    s.dim(X(-55)[0], d + 22, X(313)[0], d + 22, 'approximately 370 mm (14.5 in) between the beams')
    s.t(X(-74)[0] - 8, X(0)[1] + 4, 'track', 12.5, GR, 400, 'end'); s.t(X(340)[0] + 8, X(0)[1] + 4, 'main', 12.5, GR); s.t(X(340)[0] + 8, X(0, off(340))[1] + 4, 'siding', 12.5, GR)
    s.tt(0, 294, ['Beam 1, before the points', 'a car here would be cut off from its train', 'or derail when the points move'], 12.5, hc=BL); s.tt(330, 294, ['Beams 2 and 3, one on each leg', 'a car standing too near the other track', 'would be hit by a train on it'], 12.5, hc=BL)
    # one beam in detail
    s.l(748, 4, 748, 332, LG, 1); s.t(762, 14, 'One beam, seen along the track', 13.5, INK, 600)
    s.r(766, 30, 14, 34, '#fff', BL, 1.5, 2); s.r(926, 30, 14, 34, BL, BL, 1.5, 2); s.l(780, 47, 926, 47, BL, 2, '6 4'); s.t(773, 80, 'sender', 12.5, INK, 400, 'middle'); s.t(960, 80, 'receiver', 12.5, INK, 400, 'end'); s.t(853, 40, 'clear: output 0 V', 12, BL, 400, 'middle')
    s.r(766, 100, 14, 34, '#fff', BL, 1.5, 2); s.r(926, 100, 14, 34, '#fff', BL, 1.5, 2); s.l(780, 117, 826, 117, BL, 2, '6 4'); s.r(826, 92, 54, 46, '#f6d9dc', INK, 1.3, 3); s.t(853, 119, 'car', 12.5, INK, 600, 'middle', 0); s.t(853, 153, 'blocked: output 5 V', 12, RD, 400, 'middle')
    s.t(762, 182, 'What the sender gives', 12.5, INK, 600)
    for g in range(3):
        for j in range(9): s.r(766 + g*66 + j*4.4, 196, 2.2, 16, BL)
        s.l(766 + g*66, 212, 766 + g*66 + 62, 212, BL, 1.2)
    s.tt(762, 230, ['38 000 flashes per second, infrared.', 'The receiver answers only to this', 'rhythm: sun and room light do not', 'count as a beam.'], 12.5, head=0)
    s.t(762, 300, 'One sender at a time, so that no', 12.5); s.t(762, 314, 'receiver sees the light of another.', 12.5)
    T = table(['The hut reads', 'when', 'and does'], [
        ('Clear', 'the receiver sees its own sender: output at 0 V', 'allows a move, if all three beams are clear and the train detector reports no train'),
        ('Blocked', 'a car, dust or a hand stands in the light: output at 5 V', 'refuses a move; in a move it cuts the servo and leaves the frog dead'),
        ('Blocked, too', 'the sender is dead, a wire is broken, the plug is out or the supply is lost: no light, output at 5 V', 'the same. A fault looks like a car: the safe side'),
        ('<span class="rd">Clear, wrongly</span>', 'the output wire touches 0 V', 'found by a test: with the sender off, the reading must change to blocked')], (100, 388, None))
    body = s.html() + T + '<div class="c2 mt"><div>' + ul(['<b>Why beams as well as the train detector:</b> the detector feels current between the rails. A car without lights and resistors draws none. A beam needs only a body.', '<b>When beams must be clear:</b> before the move, during it, and before a signal clears.']) + '</div><div>' + ul(['<span class="rd"><b>Blind spot:</b></span> a single car shorter than approximately 370 mm (14.5 in) that draws no current and stands between the beams is seen by nothing. To be measured and solved before unattended operation.', '<b>A train that has permission</b> may break the beams as it passes: its signal does not fall back to Stop.']) + '</div></div>'
    return page('How Do Light Beams See a Car on the Turnout?', 'Three infrared beams, one across each track that leaves the turnout. The points move only while all three are clear.', body,
        pair('Plan, along the track to scale, mm. Distances are the design values of the test track; the turnout length is published, not measured. The place of the middle post is open. Designed on paper, no part bought.'))
def b():
    s = D(960, 226)
    s.t(0, 14, 'Circuit of one beam (three alike)', 13.5, INK, 600); y = 60
    s.ter(16, y, BL); s.t(16, y - 12, '5 V', 12.5, BL, 600, 'middle'); s.wi((19, y), (44, y)); s.fuse(55, y, '0.25 A', BL); s.wi((66, y), (112, y)); s.dot(92, y); s.res(126, y, '180 ohm'); s.wi((139, y), (176, y)); s.led(183, y, BL, LB); s.t(183, y + 24, 'TSAL6200', 12, INK, 400, 'middle'); s.t(183, y + 38, '20 mA', 12, GR, 400, 'middle')
    s.wi((190, y), (249, y)); s.tr(260, y, 'D25, 26, 27'); s.t(260, y + 38, 'one per beam', 12, GR, 400, 'middle'); s.wi((271, y), (333, y)); s.tr(344, y, 'D10'); s.t(344, y + 38, '38 kHz, common', 12, GR, 400, 'middle'); s.wi((355, y), (392, y)); s.gnd(392, y)
    y2 = 158; s.wi((92, y), (92, y2 - 20), (150, y2 - 20)); s.box(150, y2 - 32, 104, 58, ['TSSP4038', 'receiver, 38 kHz'], LB, BL, 12); s.gnd(202, y2 + 26, INK, '0 V'); s.wi((254, y2), (392, y2)); s.dot(316, y2); s.wi((316, y2), (316, y2 - 14)); s.res(316, y2 - 27, '10 kohm to 5 V', RD, 26, vert=1); s.t(396, y2 + 4, 'D34, 35, 36', 12.5, BL, 600); s.tt(290, y2 + 22, ['added after the check: without it', 'a cut wire could read clear'], 12, RD, head=0)
    # timing
    x0 = 512; s.t(x0, 14, 'Reading cycle: one beam after the other, 10 ms each (allowance)', 13.5, INK, 600)
    for i in range(3):
        yy = 34 + i*24; s.t(x0, yy + 11, f'sender {i+1}', 12.5)
        s.l(x0 + 66, yy + 14, 960, yy + 14, LG, 1)
        for c in range(4):
            xx = x0 + 70 + c*3*31 + i*31
            if xx + 28 <= 960: s.r(xx, yy, 27, 13, BL)
    for t in range(0, 13, 3): s.t(x0 + 70 + t*31, 120, f'{t*10}' + (' ms' if t == 12 else ''), 12, GR, 400, 'middle' if t < 12 else 'end')
    s.t(x0, 146, 'How far does a train run while the points move?', 13.5, INK, 600)
    for i, (m, c) in enumerate(((10, BL), (20, '#9b9ca0'), (30, '#9b9ca0'))):
        v = m*.44704/87.1; d = v*1.03*1000; yy = 158 + i*20; s.t(x0, yy + 10, f'{m} scale mph', 12.5); s.r(x0 + 86, yy, d*1.9, 12, c); s.t(x0 + 92 + d*1.9, yy + 10, f'{d:.0f} mm' + (', covered by the 55 mm' if m == 10 else ''), 12.5, INK, 600)
    s.t(x0, 222, f'Speed x 1.03 s (order 0.03, travel 1.0). 30 scale mph = 154 mm/s.', 12, GR)
    va = table(['Quantity', 'Value', 'Basis'], [('Sender current', '(5 - 1.35 - 0.2) / 180 = 19 mA', 'data sheet; 100 mA allowed'), ('Current on average', '10 mA', 'on half the time at 38 kHz'), ('Reach', '12 m at 50 mA', 'data sheet; needed: the width of one track'), ('Output when clear', '0.1 V or less at 0.5 mA', 'data sheet; input needs 1.5 V or less'), ('Every beam read', 'every 30 ms; 50 ms at most in a move', 'design; 8 mm of travel at 30 scale mph'), ('Cable', '8 x 0.20 mm² (24 AWG), under 0.3 m', '5 V, 0 V, 3 senders, 3 outputs; plug with 8 contacts, not 6')], (116, 178, None))
    fa = table(['Fault', 'Reading', 'Found by'], [('Sender dead, or its wire cut', 'blocked', 'at once: no move'), ('Output wire cut', 'blocked with the 10 kohm; <i>undefined without</i>', 'at once'), ('Output wire touching 0 V', '<i>clear</i>', 'test with the sender off, in every cycle'), ('Beam reflected by a car side', '<i>clear</i>', 'bench test with a car in the beam'), ('Sender 1 seen by receiver 2', '<i>clear</i>', 'cannot happen while one sender works at a time; test at full length'), ('Strong sunlight', 'blocked, or unstable', 'bench test at the window')], (146, 150, None))
    body = s.html() + f'<div class="c2 mt"><div>{va}</div><div>{fa}</div></div><div class="c2 mt"><div>' + ul(['<b>What 55 mm is for:</b> a train just outside the beam when the order leaves runs 53 mm at 10 scale mph until the points have stopped, so it is not on them yet. Faster trains are held off by the route: the track before a turnout is reserved and its signals show Stop.', '<b>Limit for the posts:</b> 32 mm from the track centre must stay free. Between two tracks 61 mm apart only 30.5 mm remain on each side.']) + '</div><div>' + ul(['<span class="rd"><b>So the middle post does not fit yet:</b></span> it needs tracks 64 mm (2.5 in) apart plus its own width, or a place farther out. To be settled at the first turnout.', '<b>Blind spot:</b> the train detector covers cars with resistor axles. How many cars get them, and whether that is enough, is open. See Decisions Required.']) + '</div></div>'
    return page('How Do Light Beams See a Car on the Turnout? In Detail', 'Circuit, reading cycle, reach and faults of the three beams. Whatever could read “clear” by mistake gets its own test.', body, 'D numbers: pins of the controller. The transistor of one beam and the common 38 kHz transistor must both be on for a sender to flash. Clearance 32 mm: NMRA RP-7.3, straight track. Calculated from data sheets, nothing measured.')
