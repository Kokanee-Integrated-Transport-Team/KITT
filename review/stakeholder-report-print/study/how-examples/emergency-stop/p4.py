# page: what the relay contacts interrupt, power side, and the hatch circuit
from kit import *
def make():
    s = S(); t, l = s.t, s.l
    t(0, 62, 'Machines and hatches: six floating 24 V supplies', 14, INK, 600)
    X = (150, 226, 296)
    R = [('4 A', 'fridge', '2.0 A', 'a'), ('4 A', 'loading lift', '3.0 A', 'a'), ('1 A', 'hatch 1', '0.6 A', 'a'), ('4 A', 'unloader', '1.6 A', 'b'), ('4 A', 'wall lift', '2.2 A', 'b'), ('1 A', 'hatch 2', '0.6 A', 'b')]
    for i, (f, n, a, g) in enumerate(R):
        y = 104 + i*25 + (20 if i > 2 else 0)
        s.r(0, y-9, 92, 18, BG, INK, 1.2, 2); t(46, y+4.5, '120 V / 24 V', 12, INK, 400, 'middle', 0)
        s.row(y, 92, 356, [('fuse', X[0]), ('no', X[1]), ('no', X[2]), ('ter', 356)], INK, 2.2); t(131, y-6, f, 12, GR, 400, 'end'); t(366, y+4.5, n, 12.5, INK, 600); t(478, y+4.5, a, 12.5, INK, 400, 'end')
    for g, y in (('a', 104), ('b', 199)):
        for k, x in ((1, X[1]), (2, X[2])): l(f'M{x} {y-13}V{y+44}', INK, 1.1, '5 3'); t(x, y-17, f'K-S{k}{g}', 12.5, INK, 600, 'middle')
    t(150, 87, 'fuse', 12, GR, 400, 'middle'); t(480, 87, 'design load', 12, GR, 400, 'end')
    # 15 V
    t(520, 62, 'Track: two 15 V, 5 A supplies', 14, INK, 600)
    for y, n, a, k in ((112, 'command station', '3.40 A', 1), (192, 'booster', '4.15 A', 2)):
        s.r(520, y-9, 92, 18, BG, INK, 1.2, 2); t(566, y+4.5, '120 V / 15 V', 12, INK, 400, 'middle', 0)
        s.row(y, 612, 846, [('no', 724), ('no', 794)], GN, 2.6); s.r(846, y-17, 114, 34, '#fff', INK, 1.5, 3); t(903, y-2, n, 12.5, INK, 600, 'middle', 0); t(903, y+12.5, a, 12.5, INK, 400, 'middle', 0)
        s.dot(640, y, GN); l(f'M640 {y}V{y+34}H652', INK, 1.3); s.res(664, y+34); l(f'M676 {y+34}H710', INK, 1.3); s.r(710, y+25, 16, 18, '#fff', INK, 1.5); l(f'M726 {y+34}H738M738 {y+28}V{y+40}', INK, 1.5); t(664, y+53, '100 Ω', 12, GR, 400, 'middle'); t(745, y+38.5, f'**K-V{k}**, 12 V coil: “supply present”', 12)
    for x, n in ((724, 'K-T1'), (794, 'K-T2')): t(x, 95, n, 12.5, INK, 600, 'middle'); l(f'M{x} 99V188', INK, 1.1, '5 3') if 0 else l(f'M{x} 99V106M{x} 177V187', INK, 1.1, '5 3')
    t(724, 173, 'K-T1', 12.5, INK, 600, 'middle'); t(794, 173, 'K-T2', 12.5, INK, 600, 'middle')
    # hatch
    y0 = 293
    t(0, y0-14, 'Wall hatch: the stop button cuts both poles of the hatch supply', 14, INK, 600)
    P, N = y0+34, y0+116
    s.row(P, 26, 480, [('ter', 26), ('fuse', 62), ('nc', 112)], INK, 2); s.row(N, 26, 480, [('ter', 26), ('nc', 112)], INK, 2)
    l(f'M112 {P-22}V{N}', RD, 1.2, '4 3'); s.mush(112, P-22, 14); t(132, P-24, 'hatch stop', 12.5, RD, 600); t(0, P-9, '24 V, 1 A', 12, GR); t(0, N+17, '0 V', 12, GR)
    l(f'M190 {P}V{P+10}', INK); s.dot(190, P); s.dot(190, N)
    s.r(178, P+22, 24, 38, LG, INK, 1.5); l(f'M190 {P+10}V{P+22}M190 {P+60}V{N}', INK); s.tt(208, P+37, ['holding magnet,', '0.25 A or less'], 12)
    s.dot(330, P); s.dot(330, N); s.r(316, P+16, 62, 50, BG, INK, 1.5, 3); t(347, P+37, 'SR1', 13, INK, 600, 'middle', 0); t(347, P+52, 'relay', 12, GR, 400, 'middle', 0); l(f'M330 {P}V{P+16}M330 {P+66}V{N}', INK)
    for k, yy in ((1, P+28), (2, P+54)):
        l(f'M378 {yy}H398', BL); s.no(409, yy, BL); l(f'M420 {yy}H432M432 {yy-6}V{yy+6}', BL)
    s.tt(440, P+32, ['switches', '“open” A, B'], 12)
    # K4
    t(520, y0-14, 'What a hatch relay switches', 14, INK, 600)
    for i, n in enumerate(('K4a', 'K4b')):
        y = y0+18+i*30; s.row(y, 566, 700, [('ter', 566), ('no', 600), ('no', 656)], BL, 1.6); s.r(700, y-10, 16, 20, '#fff', BL, 1.5); l(f'M716 {y}H726M726 {y-6}V{y+6}', BL, 1.6); t(734, y+4.5, f'**{n}**, 20.8 mA', 12)
    t(520, y0+22, '24 V of', 12, GR); t(520, y0+36, 'hatch 1', 12, GR); t(600, y0+4, 'SR1', 12, INK, 600, 'middle'); t(656, y0+4, 'SR2', 12, INK, 600, 'middle')
    for k in (0, 1): s.row(y0+92+k*20, 640, 880, [('no', 690), ('no', 760)], GN, 2.8)
    t(690, y0+79, 'K4a', 12.5, INK, 600, 'middle'); t(760, y0+79, 'K4b', 12.5, INK, 600, 'middle'); s.tt(632, y0+94, ['track output that', 'feeds the hatches'], 12, INK, 400, 'end', 14.5); s.tt(888, y0+94, ['both rails,', '15 V DCC'], 12, INK, 400)
    t(830, y0+22, 'third contacts:', 12); t(830, y0+36, 'channels of SR-T', 12)
    svg = s.svg(0, 46, 960, 384)
    rows = [
     ['Fed by one contact pair', 'Voltage and largest load', 'Contact limit, Omron G7SA', 'Loss in the pair at 0.1 Ω'],
    ]
    T1 = table(['Relay pair', 'Coil', 'Interrupts, contacts in series', 'Largest load', 'Loss at 0.1 Ω'], [
     ['K-S1, K-S2 (4 relays)', '24 V, 15 mA', 'six 24 V lines, 2 each', '24 V, 3.0 A', '0.60 V'],
     ['K-T1, K-T2', '24 V, 15 mA', 'two 15 V lines, 2 each', '15 V, 4.15 A', '0.83 V'],
     ['K4a, K4b', '24 V, 20.8 mA', 'both rails, 2 in each; SR-T', '15 V, 2.0 or 3.0 A', 'see below'],
     ['K-V1, K-V2', '12 V, 30 mA', 'nothing: only opens SR-T', '24 V, 0.05 A', 'negligible']], (124, 82, 176, 108, 80))
    T2 = table(['Cut made at', 'Time', 'Speeds stored for the trains'], [
     ['120 V side', '0.1 to 2 s', 'lost; about 2 J drain slowly'],
     ['Rails only', '0.05 s', '<i>kept: trains drive off at power-on</i>'],
     ['15 V and 24 V outputs', '&lt; 0.25 s', '<b>lost, chosen;</b> to be proven by test']], (118, 66, 176))
    return page('What does each stop relay interrupt?', 'The supply outputs, 15 V and 24 V. Two relays stand in series in every line, so one that sticks cannot keep a line on.',
        svg + box(0, 434, 570, T1) + box(600, 434, 360, T2) +
        box(0, 536, 570, '<h2>Contact loading</h2><ul><li>Limit 6 A at 30 V DC resistive, 1 A inductive at 24 V DC, 0.1 Ω at most (data sheet).</li><li>24 V lines feed capacitors and a 0.5 A coil, so neither limit fits exactly: 1,000 test closings.</li><li>When K-S closes, 4 to 8 m of lead and only 9.5 µF on the board can swing toward 48 V. 100 µF and a clamp at each machine are to hold this below 38 V, the limit of the board.</li><li>A panel that leaves “open” drops K4a and K4b in 30 ms. It overlaps its switches by 30 mm (1 1/4 in), so the track is dead in time up to a panel speed of 1 m/s. To be proven by hand push.</li></ul>') +
        box(600, 524, 360, '<h2>Why not a fuse in the 15 V lines</h2><ul><li>The supply should limit itself near 5 A; a 5 A fuse, 83 % loaded at the booster, would open no sooner. If a short-circuit test shows more, one fuse per line goes in ahead of K-T1.</li></ul><h2 style="margin-top:5px">Rail contacts of K4</h2><ul><li>Eight contacts lie in the path to A and B. Of 1 V allowed, the wires use 0.76 V at 3.0 A: 0.010 Ω is left per contact. If more is measured, K4 keeps only its contacts in SR-T.</li></ul>'),
        'Drawn at rest. Loads are the worst-case sums of the design, not measured. SR1 and SR2: safety relays of the two hatches. Not drawn: the “open” button and the relay that feeds the magnet. Designed on paper. Not selected yet: SR1, SR2, K-V1, K-V2, magnet, clamp.')
