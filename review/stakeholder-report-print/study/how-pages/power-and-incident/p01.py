# page 1 A: from the 120 V receptacle to every load, one-line diagram
from kit import *
def make():
    s = S(); t, l = s.t, s.l; Y0 = 86; H = 26.5
    y = lambda i: Y0 + i*H
    for x, h in ((0, '120 V, 15 A circuit'), (128, 'GFCI'), (232, 'Power supply and rating'), (478, 'Stop relays'), (560, 'Fuse'), (624, 'Load, with its worst current')): t(x, 62, h, 12.5, GR, 600)
    l('M0 68H960', GR, 1.4)
    # receptacle and 120 V bus
    s.r(2, y(4)-17, 44, 34, BG, INK, 1.5, 4); l(f'M15 {y(4)-7}v9M33 {y(4)-9}v11', INK, 2.4); s.c(24, y(4)+8, 3, '#fff', INK, 1.3)
    l(f'M46 {y(4)}H100', INK, 2.2); l(f'M100 {y(2)}V{y(9)}', INK, 2.2)
    t(4, y(4)+32, 'other circuit:', 12, GR); s.r(2, y(10)-15, 44, 30, BG, INK, 1.5, 4); l(f'M15 {y(10)-6}v8M33 {y(10)-8}v10', INK, 2.4); s.c(24, y(10)+7, 3, '#fff', INK, 1.3); l(f'M46 {y(10)}H128', INK, 2.2)
    s.o.pop(-7) if 0 else None
    G = ((2, 'G1', 0, 4), (5.5, 'G2', 5, 6), (7.5, 'G3', 7, 8), (9, 'G4', 9, 9))
    for m, n, a, b in G:
        l(f'M100 {y(m)}H128', INK, 2.2); s.gfi(128, y(m), n, 40); 
        if b > a: l(f'M168 {y(m)}H200M200 {y(a)}V{y(b)}', INK, 2.2)
        else: l(f'M168 {y(m)}H604', INK, 2.2)
    s.gfi(128, y(10), 'own', 40); l(f'M168 {y(10)}H604', INK, 2.2)
    rows = [('5.1 V, 5 A', 1, '', '', '**Main computer,** 4 USB isolators; the screen has its own 120 V cord'),
            ('12 V, 3.34 A', 4, '', '6 x 2 A', '**2 turnout huts** 1.34 A each, **2 hatch controllers** 0.6 A, **lift zones A and B** 1.7 A'),
            ('24 V, 1 A', 1, '', '1 A', '**Stop loops:** 2 safety relays, 6 relay coils, 0.34 A'),
            ('9 V, 1 A', 1, '', '', '**Status panel** (hut 0), 0.10 A'),
            ('13.6 V, 0.3 A', 1, '', '1 A', '**Alarm battery:** lamps and sounder still work without 120 V'),
            ('15 V, 5 A', 1, 'K-T1, K-T2', '', '**Command station** 3.40 A, feeds the rails'),
            ('15 V, 5 A', 1, 'K-T1, K-T2', '', '**Booster** 4.15 A, second amplifier for more track'),
            ('24 V, 3.5 to 4.2 A', 4, 'K-S1, K-S2', '4 x 4 A', '**Fridge machine** 2.0 A, **loading lift** 3.0 A, **unloader** 1.6 A, **wall lift** 2.2 A'),
            ('24 V, 1 to 3 A', 2, 'K-S1, K-S2', '2 x 1 A', '**2 wall hatches** 0.6 A each without their motor')]
    for i, (v, n, k, f, ld) in enumerate(rows):
        c = GN if i in (5, 6) else BL; Y = y(i)
        l(f'M200 {Y}H232', INK, 2.2); s.sup(232, Y); t(270, Y-3, (f'{n} x ' if n > 1 else '') + v, 12.5, INK, 600)
        l(f'M262 {Y}H604', BL, 1.8)
        if k: s.r(482, Y-12, 58, 20, '#fff', 'none', 0); l(f'M470 {Y}H482', BL, 1.8); s.no(494, Y, RD, 1.8, 9); s.no(524, Y, RD, 1.8, 9); l(f'M503 {Y}H515M533 {Y}H604', BL, 1.8)
        if f: s.fuse(574, Y, BL); t(574, Y-7, f, 12, INK, 400, 'middle')
        s.arrow(f'M596 {Y}H618', BL, 1.8); t(624, Y+4, ld, 12)
    t(486, y(5)-13, 'K-T1  K-T2', 12, INK, 600); t(486, y(7)-13, 'K-S1  K-S2', 12, INK, 600)
    s.arrow(f'M596 {y(9)}H618', INK, 2); s.arrow(f'M596 {y(10)}H618', INK, 2)
    t(624, y(9)+4, '**Receptacle for corded tools,** nothing else on it', 12); t(624, y(10)+4, '**Fridge compressor,** 120 V; no stop button cuts it', 12)
    t(270, y(9)-4, 'no supply: 120 V straight through', 12, GR); t(270, y(10)-4, 'no supply: 120 V straight through', 12, GR)
    svg = s.svg(0, 46, 960, 326)
    T = table(['Fault', 'What opens the circuit, and how', 'Value', 'What goes dark'], [
      ['120 V leaks to ground, for example through a person', 'GFCI: a ring core around both conductors compares the current out with the current back. A difference trips its contacts', '4 to 6 mA', 'Only its own group: G1 stops everything, G2 the trains, G3 the machines, G4 the tool'],
      ['Short circuit on the rails', 'The track amplifier limits, then its program switches the output off. An operator switches it on again', '3.0 or 2.0 A, in 5 to 100 ms', 'All track'],
      ['Short circuit in a machine cable', 'The supply itself: limited power (Class 2, 100 VA at most). The 4 A fuse is the second barrier, in case a stronger supply is ever fitted', '100 VA; 4 A', 'One machine; the other five supplies run on'],
      ['Short circuit in the 12 V cable of a hut', '2 A fuse in that cable, or the supply, which switches off and retries by itself above 3.5 to 5.0 A', '2 A', 'Up to two controllers on one supply'],
      ['A stop button is pressed', 'Relays behind the supplies: two contacts in series in each line, so one that sticks does not matter', '0.25 s at most', '15 V and 24 V. 120 V, 12 V and the computer stay on and report']], (206, 420, 132, 202))
    N = box(0, 588, 470, ul('<b>Why no 120 V along the track:</b> every supply stands in the control enclosure. Outside it nothing carries more than 24 V, so a damaged cable cannot put 120 V on a rail.')) + box(490, 588, 470, ul('<b>Why so many supplies:</b> each output floats, meaning no conductor of it is tied to ground or to another supply. One fault then has no path back and stays where it is.'))
    return page('How does 120 V become 15, 24, 12 and 5 V?', 'One 120 V circuit, four ground-fault groups and 16 small supplies in one enclosure. Only low voltage leaves it.',
        svg + box(0, 374, 960, T) + N,
        '<span style="color:#2f3034">Black: 120 V.</span> <span class="bl">Blue: low voltage DC.</span> <i>Red: opens in a fault or a stop.</i> Phase 1, designed on paper. Currents: calculated worst case of the design, not measured. The two 15 V supplies are ordered; GFCI devices and 24 V supplies are not selected. Number of GFCI groups: see Decisions Required.' + NEXT)
