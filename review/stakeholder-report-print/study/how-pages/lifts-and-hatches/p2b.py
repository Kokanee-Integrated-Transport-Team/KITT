from kit import *
W = [('relay tail', .013, '0.5 m, 1.3 mm² (16 AWG)'), ('K4, 4 contacts', None, ''), ('supply line', .166, '10 m, 2.1 mm² (14 AWG)'), ('K-R, 4 contacts', None, ''), ('to the section', .053, '2 m, 1.3 mm² (16 AWG)'), ('feeders', .020, '0.3 m, 0.52 mm² (20 AWG)')]
def make():
    s = S(); t = s.t
    t(0, 62, 'Voltage along the way to the track at the lift', 13.5, INK, 600)
    x0, y15, k = 74, 88, 32; X = [x0, 148, 250, 390, 492, 590, 660]; Y = lambda v: y15 + (15 - v)*k
    for v in (15, 14, 13, 12): s.l(x0, Y(v), 660, Y(v), LG, 1); t(x0 - 6, Y(v) + 4, f'{v} V', 12.2, GR, 400, 'end')
    s.r(x0, Y(15), 586, k, '#eaf4ec'); 
    for v in (15, 14): s.l(x0, Y(v), 660, Y(v), LG if v == 15 else GN, 1.2, '' if v == 15 else '5 3')
    for x, w in zip(X, W): s.l(x, Y(15) - 4, x, Y(11.7), LG, 1)
    ends = {}
    for nm, i, rc, c in (('a', 3, .1, RD), ('b', 3, .010, GN), ('c', 2, .031, BL)):
        v = 15; d = f'M{x0} {Y(15):.1f}'
        for j, w in enumerate(W): v -= i*(w[1] if w[1] is not None else 4*rc); d += f'L{X[j+1]} {Y(v):.1f}'
        s.p(d, c, 2.2); ends[nm] = v
    s.tt(670, Y(ends['a']) - 2, [f'{ends["a"]:.1f} V', '3 A, contacts at the limit', 'of the data sheet, 0.1 Ω'], 12.2, hc=RD)
    s.tt(670, Y(14) - 13, [f'14.0 V: 3 A at 0.010 Ω per contact,', '2 A at 0.031 Ω per contact'], 12.2, hc=GN)
    s.t(670, Y(15) + 4, '15 V at the command station or booster', 12.2, GR)
    for x1, x2, w in zip(X, X[1:], W): 
        a = w[0].split(', '); t((x1 + x2)/2, 212, a[0], 12, INK, 600, 'middle')
        t((x1 + x2)/2, 226, a[1] if len(a) > 1 else w[2].split(',')[0], 12, GR, 400, 'middle')
    # tap circuit
    ox = 0; t(0, 262, 'Tap: how voltage on the track is read without joining the circuits', 13.5, INK, 600)
    y = 294; t(0, y + 4, 'rail 1', 12.2); t(0, y + 44, 'rail 2', 12.2)
    s.row(y, 40, 214, [('fuse', 72), ('res', 126)]); s.row(y + 40, 40, 214, [('res', 126)])
    t(72, y - 9, '32 mA', 12, GR, 400, 'middle'); t(126, y - 9, '510 Ω', 12, GR, 400, 'middle'); t(126, y + 59, '510 Ω', 12, GR, 400, 'middle')
    s.r(206, y - 14, 92, 68, BG, INK, 1.3, 3); s.p(f'M214 {y}H228V{y+12}M214 {y+40}H228V{y+28}', BL, 1.4); s.p(f'M221 {y+12}H235L228 {y+26}zM221 {y+28}H235', BL, 1.3, '#fff')
    for q in (14, 21): s.ar(238, y + q, 256, y + q - 3, AMD, 1.2)
    s.r(260, y + 6, 14, 26, '#fff', INK, 1.2); s.l(274, y + 13, 322, y + 13, INK, 1.3); t(252, y + 68, 'light coupler', 12, INK, 400, 'middle'); s.tt(328, y + 10, ['input of the', 'zone controller'], 12.2, head=0)
    L = '<h2>What may the contacts lose?</h2>' + table(['Part of the way, there and back', 'Resistance', 'At 3.0 A', 'At 2.0 A'], [
        ['Relay tail, 0.5 m of 1.3 mm² (16 AWG)', '0.013 Ω', '0.04 V', '0.03 V'], ['Supply line, 10 m of 2.1 mm² (14 AWG)', '0.166 Ω', '0.50 V', '0.33 V'],
        ['To the section, 2 m of 1.3 mm² (16 AWG)', '0.053 Ω', '0.16 V', '0.11 V'], ['Feeders, 0.3 m of 0.52 mm² (20 AWG)', '0.020 Ω', '0.06 V', '0.04 V'],
        ['Wires together', '0.252 Ω', '0.76 V', '0.50 V'], ['Left of 1 V for eight contacts', '', '0.24 V', '0.50 V'], ['So each contact may have', '', '<b>0.010 Ω</b>', '<b>0.031 Ω</b>'],
        ['Contacts at the data sheet limit', '8 x 0.1 Ω', '<i>2.4 V</i>', '<i>1.6 V</i>']], (232, 80, 74, 74))
    C = '<h2>Calculation</h2>' + table(['Quantity', 'Sum', 'Consequence'], [
        ['Tap current', '(14.5 - 1.45 V) / 1020 Ω = 13 mA', 'more than the 8 mA of the detector, so tap 2 sits ahead of it'],
        ['Tap wires shorted', '15 V / 1020 Ω = 15 mA', 'cannot move a train; drives no relay'],
        ['One resistor bridged', '15 V / 510 Ω = 30 mA', 'fuse of 32 mA is the last limit'],
        ['Short at the lift', '15 V / 1.05 Ω = 14 A', 'far above 2 or 3 A: the supply trips even with poor contacts']], (112, 178, 190))
    D = '<h2>Switching on again, order RELEASE</h2>' + table(['Time', 'What happens', 'Read back'], [
        ['0 to 0.3 s', 'pulse of the zone controller pauses: its 5 V relay must let go', 'switched 5 V gone, then back'],
        ['0.3 to 0.8 s', 'K-H closes; K-R1 alone, none, K-R2 alone, none, 0.1 s each; then both', 'one relay in: tap 2 dark'],
        ['0.8 s', 'both in: track live', 'tap 1 and tap 2 lit'],
        ['up to 1.0 s', 'lost voltage is not judged for 0.7 s after RELEASE', 'then after 250 ms']], (74, 268, 138))
    b = ul(['<b>Advice of the design:</b> 2 A as trip current, if the measured locomotives allow it. At 3 A the 1 V rule probably fails.', '<b>If the contacts measure too high:</b> the four contacts of K4 may leave the rail path, because K4 also cuts all track supplies. Each remaining contact may then have 0.020 Ω at 3 A, 0.062 Ω at 2 A.'])
    b2 = ul(['<b>To be measured:</b> the resistance of every contact; the time from the order to dead track; the surge when the track returns under a sound locomotive, 20 times. If the surge trips the supply, the track must return more slowly.'])
    return page('How is the track at a lift switched off, and proven off? In detail', 'Eight contacts and 25 m of wire may lose 1 V in all. The readings are taken so that no tap can feed the track behind the relays.', s,
        [box(0, 372, 462, L), box(480, 250, 480, C), box(480, 392, 480, D), box(480, 546, 480, b2), box(0, 566, 462, b)],
        'Lengths from the plan, not measured; each counts twice in the resistance. 0.1 Ω: limit of the Omron sheet J120. 1 V: rule of KITT for the way to any track. 14.5 V: expected at the track, 1.45 V: light coupler. Type of the tap fuse not selected. K4: hatch relays, see the pages on the wall hatches. On paper.')
