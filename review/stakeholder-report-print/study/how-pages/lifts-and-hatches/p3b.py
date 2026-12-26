from kit import *
def make():
    s = S(); t = s.t
    t(0, 62, 'Program alive: how a frozen program loses its contacts', 13.5, INK, 600)
    y = 98; s.p(f'M0 {y+8}' + ''.join(f'h7v-16h7v16' for i in range(5)) + 'h8', BL, 1.6); t(0, y + 27, 'pin D7, pulse from', 12, INK); t(0, y + 40, 'the main loop only', 12, INK)
    s.l(78, y, 104, y, BL, 1.5); s.r(104, y - 18, 78, 36, BG, INK, 1.3, 3); s.tt(143, y - 3, ['timer', '0.1 s'], 12.2, a='middle', halo=0)
    s.row(y, 182, 238, [('coil', 218)]); s.zero(238, y); t(218, y - 16, 'K-KA', 12.2, INK, 600, 'middle')
    y2 = 162; t(182, y2 + 4, '5 V', 12.2); s.row(y2, 206, 300, [('ct', 230, dict(on=0))]); s.l(218, y + 11, 230, y2 - 8, GR, 1, '3 2'); s.dot(262, y2); s.p(f'M262 {y2}V{y2+26}H200', BL, 1.3); s.ar(204, y2 + 26, 172, y2 + 26, BL, 1.3); t(0, y2 + 30, 'pin D29 sees that K-KA lets go', 12, INK)
    s.l(300, 86, 300, 206, BL, 1.8); t(306, 78, 'switched 5 V', 12.2, BL, 600)
    for i, (p, a, b) in enumerate((('D6', 'K-H, hold relay', 'open: rails dead'), ('D23', 'CS, car in place', 'open: lift motor off'), ('D37, D38', 'T1, T2, test contacts', 'open: clear lines without feed'))):
        yy = 98 + i*38; s.l(300, yy, 316, yy, BL, 1.5); s.r(316, yy - 12, 62, 24, '#fff', INK, 1.2, 2); t(347, yy + 4, p, 12.2, INK, 400, 'middle', 0); t(386, yy - 1, a, 12.4, INK, 600); t(386, yy + 13, b, 12, GR)
    # freeze chart
    x0 = 700; k = 780; X = lambda v: x0 + v*k
    t(560, 62, 'What follows when the program freezes', 13.5, INK, 600)
    for v in (0, .1, .2, .3): s.l(X(v), 76, X(v), 196, LG, 1); t(X(v), 210, f'{v:g} s' if v else '0', 12, GR, 400, 'middle')
    for i, (a, v, c) in enumerate((('last pulse', 0, BL), ('timer and K-KA', .11, BL), ('K-H and CS open', .13, BL), ('track off, motor off', .15, RD), ('main computer knows', .25, INK))):
        yy = 86 + i*24; t(560, yy + 4, a, 12.2); s.r(X(0) - 8 if i else X(0) - 8, yy - 5, X(v) - X(0) + 8, 10, '#dfe1fb' if c != RD else GN, 'none')
        s.l(X(v), yy - 8, X(v), yy + 8, c, 2); t(X(v) + 6, yy + 4, {0: '', .11: '0.1 s + release', .13: '', .15: 'below 0.2 s, to be measured', .25: '250 ms'}[v], 12, GR if c != RD else RD)
    P = '<h2>Inputs and outputs, and what a broken wire reads as</h2>' + table(['Function', 'Pins at A and B', 'Only at A', 'Only at B', 'Broken wire'], [
        ['Car beams, can beam', 'D10, D25, D26 send; D34, D35 see', 'A6 “opening”', 'D27, D36 can beam', 'dark: blocked'],
        ['Tag reader; second reader', 'D18, D19', 'D16, D17', '', 'no tag'],
        ['Track voltage; detector', 'D3, A12; D32, self-test D11', '', '', 'no voltage; occupied'],
        ['Clear lines', 'D28, D30, D41, D42', '', '', 'not clear'],
        ['Rail relays at rest', 'D31, D4', '', '', 'not at rest'],
        ['Received by the lift', 'A4 track off, A5 car in place', '', 'A6 release point', 'not received'],
        ['Timer, points; ready relays', '', 'D24, D27, D33, D36', 'D24, D33', 'fault'],
        ['Contacts, sign of life', 'D6, D23, D37, D38; D7, D29', '', '', 'contacts open'],
        ['Guard beams at B', '', '', 'D16', 'found by next train'],
        ['Arms, signals, lamps', '21 pins, see barrier arms', '', '', 'arm stands still'],
        ['Data cable, RESET, address', 'D2, D50 to D53; D22; five straps', '', '', 'message missing'],
        ['Used of 65', 'A 65, B 64: both full', '', '', '']], (150, 176, 98, 98, 102))
    P = P.replace('A 65, B 64: both full</td><td class=""></td><td class=""></td><td class=""></td>', 'A 65, B 64: both are full</td><td></td><td></td><td></td>')
    Q = '<h2>Power</h2>' + table(['', 'Value'], [
        ['Normal', '0.75 A at 12 V, with arms'], ['Both arm motors blocked', '1.7 A; fuse 2 A, supply 3.34 A'], ['Cable, 7 m of 0.82 mm² (18 AWG)', '0.29 Ω: 0.2 V, blocked 0.5 V (4 %); allowed 8 %']], (128, 184))
    M = '<h2>Messages</h2>' + table(['', 'Content'], [
        ['Order, by rail', 'address 119 for A, 120 for B: one direction HOLD, the other RELEASE'], ['Report, by cable', 'state, all clear lines, relays, taps, beams, detector with self-test, tag, fault code, counter'],
        ['Mode', '“stop expected” after every start; “pass” by order for one train only, else a passing freight train would be cut off after 35 s']], (90, 222))
    F = '<h2>What if</h2>' + table(['Fault', 'Result'], [
        ['Restart under a train', 'K-H open: track off until RELEASE'], ['Order lost in the rails', 'state does not change: train waits'], ['Data cable cut', 'state unknown after 250 ms: all trains stop'], ['Wrong decision of the program', '<i>the car could stand wrong, or be the wrong one; the rails still stay dead while the lift is in the way</i>']], (196, 428))
    return page('What does the zone controller do at a lift? In detail', 'All its contacts hang on a supply that a frozen program loses within 0.2 s. A broken wire always reads as the cautious answer.', s,
        [box(0, 222, 624, P), box(648, 222, 312, Q), box(648, 356, 312, M), box(0, 536, 624, F)],
        'Controller: Arduino Mega 2560, 68 pins, 65 usable. K-KA, K-H: Omron G2R-2, 5 V. Timer: 74HC123, set to 0.1 s on the bench. Currents: sums of the design. Cable: 0.021 Ω per metre, both ways. Direction of the address not fixed yet. On paper, program not written.')
