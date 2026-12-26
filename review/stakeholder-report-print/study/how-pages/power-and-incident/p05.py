# page 3 A: 24 V to one machine, voltage along the line, loads
from kit import *
def make():
    s = S(); t, l = s.t, s.l
    Y, Z = 104, 204
    s.r(0, Y-20, 74, Z-Y+40, '#fff', INK, 1.5, 3); s.tt(37, Y+10, ['supply', '120 V to', '24 V,', '3.5 to 4.2 A,', 'Class 2'], 12.5, INK, 400, 'middle', 16, 0)
    t(80, Y-7, '+24 V', 12, BL, 600); t(80, Z-7, '0 V', 12, BL, 600)
    l(f'M74 {Y}H168M190 {Y}H214M234 {Y}H470', BL, 2.2); l(f'M74 {Z}H470', BL, 2.2)
    s.fuse(134, Y, BL); t(134, Y-9, '4 A', 12.5, INK, 600, 'middle')
    for x, n in ((179, 'K-S1'), (224, 'K-S2')): s.no(x, Y, RD, 1.9, 10); t(x, Y-15, n, 12.5, INK, 600, 'middle')
    t(201, Y+18, 'stop relays', 12, GR, 400, 'middle')
    s.r(112, 62, 142, 182, 'none', GR, 1.2, 4, '5 4'); t(183, 77, 'control enclosure', 12, GR, 400, 'middle') if 0 else t(183, 238, 'control enclosure', 12, GR, 400, 'middle')
    for x in (290, 420): 
        for yy in (Y, Z): l(f'M{x} {yy-5}l5 10', BL, 1.2)
    s.tt(355, 142, ['one pair per machine', '1.3 mm² (16 AWG)', '4 to 8 m (13 to 26 ft)'], 12.5, BL, 400, 'middle', 16)
    # terminal block
    for yy in (Y, Z): s.c(470, yy, 4.5, '#fff', BL, 1.8)
    t(470, Y-28, 'terminal block', 12.5, INK, 600, 'middle'); t(470, Y-14, 'at the machine', 12, GR, 400, 'middle')
    l(f'M474 {Y}H640M474 {Z}H930', BL, 2.2)
    for x in (510, 556): s.dot(x, Y, BL); s.dot(x, Z, BL)
    l(f'M510 {Y}V148M510 156V{Z}', BL, 1.6); l('M500 148H520M500 156H520', INK, 2); s.tt(504, 128, ['100 µF'], 12, INK, 600, 'end') if 0 else t(516, 172, '100 µF', 12, INK, 600)
    l(f'M556 {Y}V145M556 159V{Z}', BL, 1.6); l('M548 159L556 145L564 159zM546 147L549 145H563L566 143', INK, 1.4); s.tt(568, 148, ['clamp,', 'below 38 V'], 12, INK, 400, 'start', 14)
    # branches
    l(f'M640 {Y}V76M640 {Y}V188', BL, 1.8); s.dot(640, Y, BL)
    br = ((76, '3 A', 'motor driver', '1.0 A', 'through safety relay, K-P, K-RUN'), (Y, '', 'board: 5 V converter, lamps', '0.8 A', 'same 3 A fuse, ahead of the contacts'), (132, '1 A', 'brake coil', '0.5 A', 'springs grip without current'), (160, '1 A', 'relays, sensors', '0.4 A', ''), (188, '1 A', 'display panel', '0.3 A', ''))
    for y, f, n, a, w in br:
        l(f'M640 {y}H712', BL, 1.8)
        if f: s.fuse(674, y, BL); t(674, y-7, f, 12, INK, 400, 'middle')
        t(718, y+4, f'**{n}** {a}', 12.5); 
        if w: t(718, y+18, w, 12, GR)
    t(640, 62, 'Loading lift, the largest load: 3.0 A', 13, INK, 600) if 0 else t(718, 58, 'Loading lift, largest load: 3.0 A', 13, INK, 600)
    # voltage profile
    py = lambda v: 262 + (24-v)*30
    t(0, 262, 'Voltage at 3.0 A', 13, INK, 600)
    pts = [(74, 24), (170, 24), (190, 23.7), (214, 23.7), (234, 23.4), (254, 23.36), (470, 22.73), (930, 22.73)]
    for v, lab, c in ((22.8, '5 % lost: 22.8 V', GR), (22.08, '8 % lost: 22.1 V, limit', RD)): l(f'M74 {py(v):.1f}H930', c, 1.2, '5 4'); t(76, py(v)+(-4 if v < 22.5 else 14), lab, 12, c)
    l('M' + 'L'.join(f'{a} {py(b):.1f}' for a, b in pts), BL, 2.6)
    for x in (134,): t(x, py(24)-6, '24.0 V', 12.5, BL, 600, 'middle')
    t(202, py(23.7)-8, '23.7', 12.5, BL, 600); t(244, py(23.4)-6, '23.4', 12.5, BL, 600); t(560, py(22.73)-14, '22.7 V at the machine: 5.3 % lost', 12.5, BL, 600)
    s.tt(262, py(23.95), ['0.3 V in each contact, if it has the', '0.1 Ω that the data sheet allows'], 12, INK, 400, 'start', 14.5); t(500, py(23.6), '0.67 V in 8.5 m of cable, there and back', 12)
    svg = s.svg(0, 46, 960, 282)
    T = table(['Machine, one supply each', 'Motor', 'Board, lamps', 'Brake or magnet', 'Relays, sensors, panel', 'Worst sum', 'Lost in the cable', 'With contacts', 'Without 24 V'], [
      ['Fridge machine', '1.0 A', '0.3 A', '0.5 A', '0.2 A', '<b>2.0 A</b>', '1.9 %', '3.5 %', 'brake grips'],
      ['Loading lift', '1.0 A', '0.8 A', '0.5 A', '0.7 A', '<b>3.0 A</b>', '2.8 %', '5.3 %', 'brake grips, holds a full can'],
      ['Unloader', '1.0 A', '0.2 A', 'none', '0.4 A', '<b>1.6 A</b>', '1.5 %', '2.8 %', 'spring opens the plates'],
      ['Wall lift', '1.0 A', '0.4 A', '0.5 A', '0.3 A', '<b>2.2 A</b>', '2.1 %', '3.9 %', 'brake grips'],
      ['Wall hatch, two of them', 'open', 'none', '0.25 A', '0.35 A', '<b>0.6 A</b> + motor', '0.6 %', '1.1 %', 'magnet lets go, hatch opens, all track dead']], (138, 54, 74, 94, 124, 92, 92, 78, 214))
    N = box(0, 484, 470, '<h2>Why one supply for each machine</h2>' + ul('<b>A crushed cable stops one machine.</b> On one common supply it would stop all six and leave a full can in the lift.', '<b>Little energy for a fault:</b> a Class 2 supply is built to deliver 100 VA at most. One common supply for six would have to deliver 432 W, enough to overheat a cable on a timber shelf.', '<b>No shared return conductor:</b> motor pulses of one machine cannot shift the 0 V of another.', '<b>Price:</b> six supplies in place of one, more space and heat. See Decisions Required.'))
    M = box(490, 484, 470, '<h2>Why these parts stand in the line</h2>' + ul('<b>4 A fuse ahead of the stop relays:</b> it also protects the relays and their wiring.', '<b>Two relays in series:</b> if one sticks, the other cuts. The stuck one is found at the next RESET, which is refused.', '<b>100 µF and clamp:</b> when the relays close, the voltage at the end of the cable can swing toward 48 V. The converter of the board tolerates 38 V.', '<b>Limits 5 and 8 %:</b> project limits. The motor needs its voltage for speed; the brake coil needs it to open.'))
    return page('How does 24 V reach each machine, and what is lost on the way?', 'One supply, one fuse, two stop contacts and one cable per machine. The loading lift, the worst case, receives 22.7 of 24 V.',
        svg + box(0, 336, 960, T) + N + M,
        '<span class="bl">Blue: 24 V DC.</span> <i>Red: stop contacts and limit.</i> Not to scale. Currents: worst case of the design, no motor measured yet. Losses calculated for 8.5 m (28 ft), hatch 12 m (39 ft) there and back, copper at 20 °C, contacts at the data sheet limit. Supplies, clamp and capacitor are not selected.' + NEXT)
