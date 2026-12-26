# page 2 B: outputs, voltage drop, booster input, standing load, tests
from kit import *
def make():
    # chart: loss against length
    q = S(); x0, y0, kx, ky = 44, 196, 9.6, 68; X = lambda m: x0+m*kx; Y = lambda v: y0-v*ky
    q.t(0, 14, 'Voltage lost in the track cable, there and back', 14, INK, 600)
    for v in (0, .5, 1, 1.5, 2): q.l(f'M{x0} {Y(v)}H{X(40)}', LG if v else INK, 1.1); q.t(x0-6, Y(v)+4, f'{v:g}' + (' V' if v == 2 else ''), 12, INK, 400, 'end')
    for m in range(0, 41, 10): q.l(f'M{X(m)} {y0}v5', INK, 1.1); q.t(X(m), y0+18, f'{m}' + (' m' if m == 40 else ''), 12, INK, 400, 'middle')
    q.l(f'M{x0} {Y(1)}H{X(40)}', RD, 1.8); q.t(X(1), Y(1)-6, 'allowed: 1 V', 12, RD, 600)
    for r, I, c, dsh, lab in ((.0083, 3, BL, '', '2.1 mm², 3.0 A'), (.0083, 2, BL, '6 4', '2.1 mm², 2.0 A'), (.0132, 2, GR, '', '1.3 mm², 2.0 A')):
        m = min(40, 2.05/(2*r*I)); q.l(f'M{X(0)} {Y(0)}L{X(m):.1f} {Y(2*r*I*m):.1f}', c, 2, dsh)
    q.t(X(40)+4, Y(2*.0083*2*40)+4, '2.1 mm², 2.0 A', 12, BL); q.t(X(35.5), Y(2)+30, '2.1 mm², 3.0 A', 12, BL, 400, 'start'); q.t(X(27), Y(2)+3, '1.3 mm², 2.0 A', 12, GR, 400, 'end')
    q.c(X(10), Y(.498), 4, BL); q.t(X(10)+7, Y(.498)+15, 'Phase 1: 10 m, 0.50 V', 12, INK, 600)
    for m, r, I in ((20.1, .0083, 3), (30.1, .0083, 2), (18.9, .0132, 2)): q.c(X(m), Y(1), 3, '#fff', RD)
    q.t(X(18.9)-2, Y(1)+15, '19', 12, RD, 400, 'end'); q.t(X(20.1)+4, Y(1)+15, '20', 12, RD); q.t(X(30.1)+4, Y(1)+15, '30 m', 12, RD)
    ch = fig(q, 540, 216)
    DR = table(['Path to the loading lift', 'Conductor', 'Both ways', '3.0 A', '2.0 A'], [
      ['Board to hatch relays, 0.5 m', '1.3 mm² (16 AWG)', '0.013 Ω', '0.04 V', '0.03 V'], ['Track cable, 10 m (33 ft)', '2.1 mm² (14 AWG)', '0.166 Ω', '0.50 V', '0.33 V'], ['Branch, 2 m (7 ft)', '1.3 mm² (16 AWG)', '0.053 Ω', '0.16 V', '0.11 V'], ['Feeder, 0.3 m (1 ft)', '0.52 mm² (20 AWG)', '0.020 Ω', '0.06 V', '0.04 V'],
      ['<b>Wires</b>', '', '<b>0.252 Ω</b>', '<b>0.76 V</b>', '<b>0.50 V</b>'], ['8 relay contacts at 0.1 Ω, the data sheet limit', '4 x K4, 4 x K-R', '0.80 Ω', '<i>2.40 V</i>', '<i>1.60 V</i>'], ['Left for each contact under the 1 V rule', '', '', '0.010 Ω', '0.031 Ω']], (168, 100, 54, 42, 42))
    dr = DR + '<div style="margin-top:4px">' + ul('<b>Consequence:</b> 2.0 A is recommended for Phase 1. At 3.0 A the rule holds only if every contact measures 0.010 Ω or less.', '<b>A short still trips:</b> 0.25 + 0.80 + 0.25 Ω (switches of the board, hot) = 1.30 Ω: 11.5 A.') + '</div>'
    O = table(['Board and output', 'Limit', 'Load on its 15 V supply', 'Use'], [
      ['Command station, main', '3.0 A', '3.00 + 0.25 + 0.15 = 3.40 A, 68 % of 5 A', 'track'], ['Command station, second', '0.25 A', 'included above', 'separate piece of track to set up a locomotive'],
      ['Booster, outputs A and B', '2.0 A each', '2 x 2.00 + 0.15 = 4.15 A, 83 % of 5 A', 'further track; not assigned in Phase 1'], ['As shipped, all outputs', '5.0 A each', '<i>up to 5.40 and 10.15 A</i>', '<i>no feeder is connected before both programs are changed</i>']], (138, 60, 200, 142))
    ST = table(['Load with no train moving, at 15 V', 'Phase 1', 'All phases'], [['Resistor axles that make cars visible to the detectors, 3.3 kΩ: 4.55 mA each', '28: 0.13 A', '152: 0.69 A'], ['Taps by which controllers read the messages: 14 mA each', '12: 0.17 A', '40: 0.56 A'], ['<b>Sum, before the first locomotive</b>', '<b>0.30 A</b>', '<b>1.25 A</b> on 3 outputs']], (340, 86, 114))
    # railsync
    r = S(); t, l = r.t, r.l
    t(0, 14, 'How the booster copies the command station', 14, INK, 600)
    l('M10 52H52M76 52H170M10 112H170', GN, 2); r.res(64, 52, GN); t(64, 40, '1.8 kΩ', 12, INK, 600, 'middle'); r.tt(0, 78, ['from the main', 'output, 15 V'], 12, GN)
    r.r(150, 24, 256, 112, 'none', INK, 1.5, 4); t(398, 40, 'booster', 12.5, INK, 600, 'end')
    l('M170 52H176M200 52H232V66M232 88V112H170', GN, 2); r.res(188, 52, GN); t(188, 40, '1 kΩ', 12, INK, 600, 'middle')
    l('M224 68L240 68L232 82zM223 82H241', GN, 1.5); l('M232 66V68M232 82V90', GN, 2); r.dot(212, 52, GN); r.dot(212, 112, GN); l('M212 52V74M212 86V112', GN, 1.4); l('M205 86H219L212 74zM205 74H219', GN, 1.3)
    l('M246 70l14 -5M246 78l14 -5', INK, 1.2, ex='marker-end="url(#ar2f3034)"'); r.r(268, 56, 66, 38, BG, INK, 1.2, 2); r.tt(301, 72, ['light', 'receiver'], 12, INK, 400, 'middle', 14, 0); l('M334 75H346', INK, 1.4); r.tt(350, 72, ['copies to', 'A and B'], 12)
    rs = fig(r, 406, 136)
    rst = ul('<b>Forward half:</b> (15 - 1.6 V) / 2.8 kΩ = 4.8 mA lights the diode; recommended 2 to 6 mA, limit 10 mA. Without the added 1.8 kΩ: 13 mA, too much.', '<b>Reverse half:</b> 5.2 mA through the diode beside it.', '<b>No signal for 100 ms:</b> the booster switches both outputs off.', '<b>Barrier:</b> only light crosses; tested 3,750 V AC.')
    TS = table(['Test on the bench', 'Accepted when'], [
      ['Overload each output with 1.3 x its limit: 3.9 Ω at 3.0 A, 5.6 Ω at 2.0 A', 'off after 0.1 s; one pulse under 10 ms; then off for good'],
      ['Dead short on each output', 'off after 5 ms; the board does not restart with the track on'],
      ['Contacts of K4, K-R, K-T, milliohm meter', 'sum of the path loses 1 V or less at the chosen limit'],
      ['K-T closes onto the empty board (330 µF) 1,000 times', 'no weld. Contact limit 6 A; peak not known yet: surge limiter if needed'],
      ['Metal bar across the rails at the far end of every section', 'output trips: loop below 15 V / (2 x limit) = 2.5 Ω at 3.0 A, 3.75 Ω at 2.0 A']], (262, 278))
    return page('How does 15 V become power and commands on two rails? In detail', 'The wires may lose 1 V at the trip current. In Phase 1 they do; whether the relay contacts do as well decides the test.',
        col(0, 48, 540, 602, ch, O, ST, TS) + col(554, 48, 406, 602, dr, rs + rst, head('What else can go wrong') + ul('<b>15 V plug pulled and returned:</b> relays K-V1, K-V2 drop; the track stays off until RESET T.', '<b>One feeder breaks:</b> the next one carries on. Not reported; found by the metal bar test.', '<b>USB lead with a 5 V wire</b> keeps the board awake in a stop, old speeds stored. A lead without that wire is required, not ordered yet.')),
        'Copper at 20 °C: 0.0083 Ω/m (14 AWG), 0.0132 (16 AWG). Lengths are estimates until measured on site. Not known yet: running current of each locomotive, resistance of the rails, what the 15 V supplies do in a short. Sources: Omron G7SA, TI DRV8874, Toshiba TLP2361 data sheets.')
