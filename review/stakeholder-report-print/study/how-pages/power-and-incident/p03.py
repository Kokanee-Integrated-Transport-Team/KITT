# page 2 A: 15 V to the rails, DCC, short circuit
from kit import *
def make():
    s = S(); t, l = s.t, s.l
    # supply and stop relays
    yp, ym = 92, 196
    s.r(0, 100, 62, 88, '#fff', INK, 1.5, 3); s.tt(31, 128, ['supply', '120 V to', '15 V, 5 A'], 12.5, INK, 400, 'middle', 16, 0)
    l(f'M31 100V{yp}H76M96 {yp}H106M126 {yp}H172', BL, 2); s.no(86, yp, RD, 1.9, 10); s.no(116, yp, RD, 1.9, 10); t(101, yp-15, 'K-T1, K-T2', 12, INK, 600, 'middle'); t(74, yp+17, 'stop relays', 12, GR)
    l(f'M31 188V{ym}H172', BL, 2); t(78, ym-6, '0 V', 12, BL, 600)
    # command station: H bridge
    s.r(150, 56, 214, 176, 'none', INK, 1.6, 4); t(257, 73, 'Command station', 13, INK, 600, 'middle')
    l(f'M172 {yp}H342M172 {ym}H342', BL, 2); t(158, yp+15, '+15 V', 12, BL, 600, halo=1)
    for x, a, b in ((236, 1, 2), (318, 3, 4)):
        l(f'M{x} {yp}V104M{x} 126V162M{x} 184V{ym}', BL, 1.8)
        for y, n, on in ((115, a, a == 1), (173, b, b == 4)):
            l(f'M{x} {y+11}L{x-(0 if on else 10)} {y-10}', RD if 0 else INK, 2); s.c(x, y-11, 2.3, '#fff', INK, 1.2); s.c(x, y+11, 2.3, '#fff', INK, 1.2); t(x-14, y+5, str(n), 12.5, INK, 600, 'end')
    s.dot(236, 138, GN); s.dot(318, 150, GN)
    l('M236 138H318M322 138H470', GN, 2.2); l('M318 138H322', GN, 2.2); l('M318 150H470', GN, 2.2)
    t(257, 226, '4 electronic switches, chip DRV8874', 12, GR, 400, 'middle')
    # hatch relays, bus
    for x in (390, 424):
        for y in (138, 150): s.r(x-9, y-2, 18, 4, '#fff', 'none', 0); s.no(x, y, RD, 1.7, 9)
    t(407, 120, 'K4a, K4b', 12, INK, 600, 'middle'); s.tt(407, 168, ['open when a wall', 'hatch is not open'], 12, GR, 400, 'middle', 14)
    l('M470 138H930M470 150H930', GN, 3); t(700, 129, 'cable along the track, 2.1 mm² (14 AWG), 10 m (33 ft)', 12, GN, 400, 'middle')
    # rails, feeders
    ra, rb = 216, 236
    l(f'M500 {ra}H960M500 {rb}H960', GN, 4)
    for x in (540, 900): l(f'M{x} 138V{ra}', GN, 1.8); l(f'M{x+14} 150V{rb}', GN, 1.8); s.dot(x, 138, GN); s.dot(x+14, 150, GN)
    s.tt(562, 168, ['feeder 0.52 mm² (20 AWG),', '300 mm (12 in) at most, every 1.5 m (5 ft)'], 12, GN)
    s.a(f'<ellipse cx="540" cy="190" rx="11" ry="4.5" fill="none" stroke="{INK}" stroke-width="3.4"/>'); l('M540 186V190', GN, 1.8); s.tt(424, 200, ['train detector', '(BD20): a ring', 'senses current'], 12, INK, 400, 'start', 14) ; l('M508 197L528 191', GR, .9)
    # loco
    s.r(660, 188, 190, 62, '#fff', INK, 1.6, 6); t(755, 184, 'locomotive', 12.5, INK, 600, 'middle')
    for i, (a, b) in enumerate((('4 diodes', 'make DC'), ('processor', 'reads bits'), ('motor', 'switch'))): 
        s.r(668+i*60, 200, 54, 38, BG, GR, 1.1, 2); s.tt(695+i*60, 216, [a, b], 12, INK, 400, 'middle', 14, 0)
    s.arrow('M722 219H727', INK, 1.3); s.arrow('M782 219H787', INK, 1.3)
    # waveform
    wx, wy = 40, 296; k = .82
    t(0, 262, 'Voltage between the two rails: power and message in one', 13.5, INK, 600)
    l(f'M{wx} {wy}H470', GR, 1, '4 3'); s.tt(30, wy-14, ['+15'], 12, INK, 400, 'end'); t(30, wy+4, '0', 12, INK, 400, 'end'); t(30, wy+22, '-15 V', 12, INK, 400, 'end')
    x = wx; d = f'M{x} {wy-18}'
    marks = []
    for b in (1, 1, 0, 1, 0):
        h = (58 if b else 100)*k*.62; marks.append((x, x+2*h, b)); d += f'V{wy-18}H{x+h:.1f}V{wy+18}H{x+2*h:.1f}'; x += 2*h
    l(d + f'V{wy-18}h10', GN, 2.2)
    for a, b, v in marks: l(f'M{a:.1f} {wy+24}V{wy+34}M{b:.1f} {wy+24}V{wy+34}', GR, 1); t((a+b)/2, wy+36, '1' if v else '0', 13, INK, 600, 'middle')
    s.tt(500, 262, ['**Switches 1 and 4 closed:** upper rail +15 V. **2 and 3 closed:** lower rail +15 V.'], 12.5)
    s.tt(500, 280, ['**A 1** is two halves of 58 µs, **a 0** two halves of 100 µs or more: the train reads', 'the time between two reversals, not the voltage (standard NMRA S-9.1).', '**A message** is an address, a command and a check byte. Each train obeys only its own', 'address; four diodes give it 15 V DC, whichever rail is positive.'], 12.5, INK, 400, 'start', 15.5)
    svg = s.svg(0, 46, 960, 294)
    T = table(['', 'Short circuit on the rails', 'What acts on what', 'Value', 'If this step fails'], [
      ['1', '0', 'A derailed wheel joins both rails. Only the resistance of the path limits the current', '11.5 A possible at the loading lift: 15 V / 1.3 Ω', ''],
      ['2', '3 µs', 'The chip measures its own current, opens its switches and tries again every 2 ms', '6 A at least, 10 A typical', 'The supply limits near its 5 A; its behaviour is not known yet'],
      ['3', '5 to 100 ms', 'The program sees the fault line of the chip (5 ms) or only a current above its limit (100 ms) and switches the output off', '3.0 A command station, 2.0 A booster', 'Step 2 goes on; the track stop button opens K-T1 and K-T2'],
      ['4', '+ 40 ms', 'The maker’s program would switch on again by itself. The KITT program answers that one attempt by switching off for good', 'one pulse of a few ms', 'Track retries again and again: found in the bench test'],
      ['5', '+ 250 ms', 'Every hut misses the messages and reports “track dead”. All signals go to stop, all speeds are set to 0', '', 'Signals also go to stop when a hut is silent'],
      ['6', 'by hand', 'The operator removes the cause, then “clear stop”, then “power on”', '', 'No train starts by itself: speeds are 0']], (18, 88, 420, 190, 244))
    return page('How does 15 V become power and commands on two rails?', 'Four electronic switches reverse the 15 V thousands of times per second. The length of each half carries the message.',
        svg + box(0, 350, 960, T) + box(0, 602, 470, ul('<b>Booster:</b> a second board of the same type. It copies the reversals of the command station and adds two more track outputs of 2.0 A.')) + box(490, 602, 470, ul('<b>Why 3.0 and 2.0 A:</b> as shipped each output trips at 5.0 A, more than two outputs may take from one 5 A supply.')),
        '<span class="bl">Blue: 15 V DC.</span> <span class="gn">Green: track voltage.</span> <i>Red: stop contacts.</i> Not to scale; one of four track outputs drawn. Boards ordered; the KITT program for them is not written. Which output feeds Phase 1 is not decided. Times: maker’s program and data sheet, not measured.' + NEXT)
