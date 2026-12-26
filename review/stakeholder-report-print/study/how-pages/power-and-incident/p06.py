# page 3 B: conductor size chart, fuse coordination, surge, faults, tests
from kit import *
def make():
    q = S(); x0, y0, kx, ky = 40, 222, 13.6, 18.5; X = lambda m: x0+m*kx; Yv = lambda v: y0-v*ky
    q.t(0, 14, 'Loss at 3.0 A against the length of the cable', 14, INK, 600)
    for v in range(0, 11, 2): q.l(f'M{x0} {Yv(v)}H{X(30)}', LG if v else INK, 1.1); q.t(x0-6, Yv(v)+4, f'{v}' + (' %' if v == 10 else ''), 12, INK, 400, 'end')
    for m in range(0, 31, 5): q.l(f'M{X(m)} {y0}v5', INK, 1.1); q.t(X(m), y0+18, f'{m}' + (' m' if m == 30 else ''), 12, INK, 400, 'middle')
    q.l(f'M{x0} {Yv(8)}H{X(30)}', RD, 1.7); q.t(X(.4), Yv(8)-5, 'limit 8 %', 12, RD, 600); q.l(f'M{x0} {Yv(5)}H{X(30)}', RD, 1.4, '5 4'); q.t(X(.4), Yv(5)-5, 'target 5 %', 12, RD, 600)
    for r, lab, m, p in ((.0210, '0.82 mm² (18)', 19, 0), (.0132, '1.3 mm² (16)', 30, 12), (.0083, '2.1 mm² (14)', 30, 20), (.0052, '3.3 mm² (12)', 30, 30)):
        f = lambda a: 2*r*3*a/24*100
        q.l(f'M{X(0)} {Yv(0)}L{X(m)} {Yv(f(m)):.1f}', BL, 2)
        yy = Yv(f(m)); q.t(X(m)+5, yy+4, lab, 12, BL)
        if p: q.c(X(p), Yv(f(p)), 4, BL); q.t(X(p)+6, Yv(f(p))+14, f'{f(p):.1f} %', 12, INK, 600)
    q.c(X(8.5), Yv(2.8), 4.2, '#fff', INK, 1.8); q.t(X(8.5)-6, Yv(2.8)-6, 'Phase 1: 2.8 %', 12, INK, 600, 'end')
    ch = fig(q, 548, 242)
    W = table(['Conductor', 'Ω per m, 20 °C', 'Used up to', 'Longest at 5 %', 'at 8 %'], [
      ['0.82 mm² (18 AWG)', '0.0210', 'hatches only', '9.5 m (31 ft)', '15 m (50 ft)'], ['1.3 mm² (16 AWG)', '0.0132', '12 m (39 ft)', '15 m (50 ft)', '24 m (79 ft)'], ['2.1 mm² (14 AWG)', '0.0083', '20 m (66 ft)', '24 m (79 ft)', '39 m (127 ft)'], ['3.3 mm² (12 AWG)', '0.0052', '30 m (98 ft)', '39 m (126 ft)', '62 m (202 ft)']], (116, 82, 74, 72, 62))
    wb = W + ul('<b>Sum:</b> loss = 2 x length x Ω per m x 3.0 A / 24 V. The factor 2: out and back.', '<b>Why “used up to” is shorter:</b> about 1 % stays in hand for warm copper, which has 16 % more resistance at 60 °C, and for the clamps.', '<b>Why 3.0 A for all:</b> the largest load, and the value of the fuse on the machine board. A machine can then be replaced without a new cable.', '<b>The two contacts</b> add up to 0.60 V, 2.5 %, if they are as bad as allowed. New contacts should be far better: to be measured.')
    # surge picture
    r = S(); t, l = r.t, r.l
    t(0, 14, 'When K-S closes: voltage at the board', 14, INK, 600)
    ax, ay = 40, 150; vy = lambda v: ay-v*2.4
    l(f'M{ax} {ay}H330', INK, 1.2); l(f'M{ax} {ay}V26', INK, 1.2)
    for v in (0, 24, 38, 48): t(ax-6, vy(v)+4, f'{v}' + (' V' if v == 48 else ''), 12, RD if v == 38 else INK, 400, 'end')
    l(f'M{ax} {vy(38)}H330', RD, 1.5); t(330, vy(38)-5, 'limit of the converter', 12, RD, 400, 'end'); l(f'M{ax} {vy(24)}H330', LG, 1)
    import math
    c1 = [(ax+i, vy(24*(1-math.exp(-i/70)*math.cos(i/9)))) for i in range(0, 250, 2)]; c2 = [(ax+i, vy(24*(1-math.exp(-i/16)*math.cos(i/26)))) for i in range(0, 250, 2)]
    l('M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in c1), GR, 1.3); l('M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in c2), BL, 2.2)
    t(82, vy(47), '9.5 µF alone: toward 48 V', 12, GR); t(118, vy(9), 'with 100 µF: damped', 12, BL, 600); t(330, ay+15, 'time, shape only: not calculated', 12, GR, 400, 'end')
    sg = fig(r, 340, 168)
    sgt = ul('<b>Cause:</b> the inductance of the cable and the small capacitor of the board swing like a mass on a spring.', '<b>100 µF,</b> ordinary aluminum type: its internal resistance is the damper.', '<b>Clamp:</b> conducts below 38 V and takes the rest.')
    P = table(['Protection, from supply to load', 'Opens at', 'What it really protects'], [
      ['Class 2 supply', '100 VA: 4.2 A at 24 V', 'The cable. A short at 8.5 m has 0.42 Ω and would draw 57 A; the supply cannot give it'],
      ['Fuse at the supply, 4 A', 'above 4 A, slowly', 'Nothing while the supply is Class 2: it never sees enough current. It guards against a stronger supply fitted later'],
      ['Fuse on the machine board, 3 A slow', 'above 3 A', 'Board and motor driver; carries 1.8 A at most'],
      ['Branch fuses, 1 A each', 'above 1 A', 'Brake 0.5 A, relays and sensors 0.4 A, panel 0.3 A. One branch may fail without the board going silent']], (134, 90, 182))
    F = table(['Single fault', 'Effect', 'Found'], [
      ['Plus conductor breaks', 'Machine dead, brake grips or spring opens', 'board silent: no answer, no new order'],
      ['24 V touches the metal shelf', 'Nothing flows: the supply floats. A second fault to the shelf would then join two circuits', 'yearly measurement to ground, 1 MΩ or more'],
      ['24 V touches the track cable', 'Rails could carry steady 24 V, and a locomotive could start by itself', 'prevented: own cable, own plug type, 50 mm (2 in) apart'],
      ['One K-S contact welds', 'The other relay still cuts', 'RESET M is refused'],
      ['Clamp fails as a short', 'Supply limits, that machine is dead', 'at once'], ['100 µF dries out', 'Swing returns at the next RESET', 'only by the test below, repeated']], (132, 222, 186))
    T = table(['Test', 'Accepted when'], [
      ['Current of each machine, full can, motor starting', 'below the sum on the page before'], ['Voltage at each terminal block at that current', '22.8 V or more (5 %)'],
      ['K-S closes onto the longest cable, oscilloscope', 'below 30 V, 1,000 times, no weld'], ['Falling load drives the motor as a generator', 'below 28 V: rating of the driver module']], (232, 174))
    return page('How does 24 V reach each machine, and what is lost on the way? In detail', 'The length of the cable sets its size. The supply, not the fuse, limits a short circuit.',
        col(0, 48, 540, 602, ch, f'<div style="display:flex;gap:14px"><div>{sg}</div><div style="padding-top:4px">{nb(sgt)}</div></div>', F) + col(554, 48, 406, 602, wb, P, T, ul('<b>5 V for the relay card</b> of each machine: a converter with its own fuse is needed; not drawn yet.', '<b>Hatch motors</b> belong to the design since December 25. Their current is not known yet, so fuse and supply of the hatches are open.')),
        'AWG: American Wire Gauge; a smaller number is a thicker conductor. Calculated, copper at 20 °C, 0.39 % more per K. Lengths beyond Phase 1 are estimates. Inputs: 9.5 µF, 38 V and 28 V from board drawing and data sheets. Weld limit of K-S: 6 A resistive, 1 A inductive at 24 V (Omron G7SA).')
