from kit import *
def a():
    s = D(960, 332)
    # chain
    y = 66; s.t(0, 14, 'The program must prove every 0.1 s that it is alive', 13.5, INK, 600)
    s.box(0, 38, 128, 56, ['Controller', 'program, one round', 'in under 5 ms'], BG, INK); s.p('M128 66H196', GR, 1.8, dash='6 4', ex='marker-end="url(#m6c6d6f)"'); s.t(162, 58, 'pulses, D7', 12.5, BL, 600, 'middle'); s.t(162, 82, 'one a round', 12, GR, 400, 'middle')
    s.ar(190, 66, 198, 66, GR, 1.8)
    s.box(200, 38, 128, 56, ['Timer', 'each pulse starts', '0.1 s again'], LB, BL); s.wi((328, 66), (382, 66)); s.coil(410, 66, 'K-KA', 1, 56, 28); s.t(410, 94, 'keep-alive', 12.5, INK, 600, 'middle'); s.t(410, 108, 'relay', 12.5, INK, 600, 'middle')
    s.box(200, 128, 128, 56, ['Voltage monitor', 'below 4.55 V it', 'stops the timer'], LB, BL); s.wi((264, 128), (264, 94)); s.t(270, 116, 'reset', 12, BL)
    # power path
    s.box(24, 214, 118, 50, ['5 V supply no. 2', '1.5 A'], '#fff', INK); s.wi((142, 239), (396, 239), c=BL, w=2.6); s.no(410, 239, 1); s.t(410, 262, 'contact of K-KA', 12.5, INK, 600, 'middle'); s.l(410, 112, 410, 228, INK, 1.2, '5 4')
    s.wi((422, 239), (468, 239), c=BL, w=2.6); s.wi((468, 60), (468, 304), c=BL, w=2.6)
    L = [(60, 'Servo relay, servo', 'points stay; spring holds them', ''), (121, 'Signals and block lights', 'dark; a dark signal means Stop', ''), (182, 'Position switches', 'read 0: position not proven', ''), (243, 'Frog relays', 'open; the frog is dead', ''), (304, 'Power light P', 'dark: do not trust the lights', '')]
    s.t(484, 14, 'What the relay feeds', 13.5, INK, 600); s.t(684, 14, 'and what happens without it', 13.5, RD, 600)
    for yy, n, r, _ in L: s.wi((468, yy), (484, yy), c=BL, w=2.6); s.box(484, yy - 15, 180, 30, [n], '#fff', BL); s.t(684, yy + 4.5, r, 12.5)
    s.tt(24, 290, ['Not behind the relay: controller, network, light beams and', 'the yellow light 5, which flashes when the relay has dropped'], 12.5, head=0)
    T = table(['', 'What fails', 'How it is noticed', 'Until power is off', 'After it is repaired'], [
        ('1', '<b>Program frozen</b>', 'Pulses stop, or one level stays on the pin. The timer needs changes, so a pin stuck at 5 V does not help it', '0.1 s, plus the relay', 'watchdog restarts the controller; nothing moves by itself'),
        ('2', '<b>Voltage too low</b>', 'The monitor compares the 5 V of the controller with its own reference. It cuts before the controller makes mistakes (it stops itself at 4.3 V)', 'release of the relay only', 'monitor waits, then lets the timer start again'),
        ('3', '<b>Controller restarts</b>', 'All its pins float for a moment; resistors pull the relay inputs to “off”', '0.1 s, plus the relay', 'the hut reads the position, asks for clear beams, reports'),
        ('4', '<b>5 V supply no. 2 lost</b>', 'The controller has its own supply and goes on; it reads “no 5 V” at pin D29', 'at once', 'hut reports the fault; no move'),
        ('5', '<b>Hut without 12 V</b>', 'Network and lights are dead; the main computer misses the report', 'at once', 'its tracks count as occupied until then')], (16, 128, None, 128, 236))
    body = s.html() + T + '<div class="c2 mt"><div>' + ul(['<b>Why a relay and not the program:</b> a frozen program can leave a green signal on and hold the frog live. It cannot switch itself off.', ]) + '</div><div>' + ul(['<b>Why nothing moves when it drops:</b> the spring in the turnout keeps the points where they are. Losing power is not a move.']) + '</div></div>'
    return page('What Happens if the Program in a Hut Freezes?', 'A timer outside the controller waits for pulses. If none comes for 0.1 s, a relay takes the 5 V from servo, signals, position switches and frog together.', body,
        pair('K-KA: keep-alive relay, drawn while the program runs. Grey dashed: comes from the program. Hut: the enclosure of the turnout controller, one per turnout. 0.1 s: design value; 4.55 V: data sheet. Designed on paper, not tested.'))
def b():
    s = D(960, 280)
    s.t(0, 14, 'Timer and monitor, with pins', 13.5, INK, 600)
    s.box(150, 40, 150, 104, [''], LB, BL); s.t(225, 60, 'CD74HC123E', 12.5, INK, 600, 'middle', 0); s.t(225, 75, 'timer, one of two', 12, INK, 400, 'middle', 0)
    s.t(156, 100, '2  B', 12, INK, 400, 'start', 0); s.t(156, 122, '1  A', 12, INK, 400, 'start', 0); s.t(294, 100, 'Q  13', 12, INK, 400, 'end', 0); s.t(225, 138, 'R 3', 12, INK, 400, 'middle', 0); s.t(294, 68, '', 12)
    s.t(0, 100, 'D7', 12.5, BL, 600); s.wi((18, 96), (150, 96)); s.dot(70, 96); s.wi((70, 96), (70, 108)); s.res(70, 121, '', RD, 26, vert=1); s.gnd(70, 134, INK, ''); s.t(80, 126, '10 kohm', 12, RD); s.wi((150, 118), (138, 118), (138, 150)); s.gnd(138, 150, INK, '')
    s.box(150, 186, 150, 54, ['TL7705ACP', 'monitor, 4.5 to 4.6 V'], LB, BL, 12); s.wi((225, 186), (225, 144)); s.t(219, 170, 'pin 5', 12, GR, 400, 'end'); s.dot(225, 162); s.wi((225, 162), (262, 162)); s.res(275, 162, '', RD); s.t(294, 166, '4.7 kohm to 5 V', 12, RD)
    s.wi((300, 96), (413, 96)); s.tr(424, 96, 'transistor'); s.wi((424, 72), (424, 87)); s.coil(424, 60, 'K-KA', 1, 56); s.wi((424, 49), (424, 34)); s.t(424, 28, '5 V, 0.106 A', 12, BL, 600, 'middle'); s.wi((435, 96), (456, 96), c=INK); s.gnd(456, 96, INK, '')
    s.t(306, 48, 'Rx 220 kohm', 12, INK); s.t(306, 62, 'Cx 1 µF', 12, INK); s.t(0, 256, 'Time = 0.45 x Rx x Cx = 0.45 x 220 000 x 0.000 001 = 0.099 s', 12.5, INK, 600)
    # voltage ladder
    x0 = 500; s.t(x0, 14, 'Which part acts at which voltage', 13.5, INK, 600); Y = lambda v: 34 + (5.3 - v)*96
    for v in (5.0, 4.5, 4.0, 3.5): s.l(x0 + 34, Y(v), 960, Y(v), LG, 1); s.t(x0, Y(v) + 4, f'{v:.1f} V', 12, GR)
    for x, a, b, c, n, e in ((542, 5.2, 4.8, '#9b9ca0', '5 V supply', '4.8 to 5.2'), (650, 4.6, 4.5, BL, 'monitor cuts', '4.5 to 4.6'), (758, 4.5, 4.1, RD, 'controller stops itself', '4.1 to 4.5, set to 4.3'), (866, 3.55, 3.45, INK, 'relay coil', 'from 3.5, cold')):
        s.r(x, Y(a), 74, Y(b) - Y(a), c); s.t(x, Y(b) + 16, n, 12.5, INK, 600); s.t(x, Y(b) + 30, e, 12, GR)
    s.tt(x0, 262, ['Between supply and monitor: 0.2 V. Monitor and controller touch', 'at 4.5 V in the worst case: a test must show that the relay opens first.'], 12, head=0)
    su = table(['', 'Order at power-up', 'State'], [('1', '<b>12 V comes on</b>', 'all controller pins float; resistors hold servo, frog and light relays off'), ('2', '<b>Monitor releases</b>', '1.3 ms after 4.55 V (0.1 µF at its pin CT)'), ('3', '<b>Program starts</b>', 'relay drivers set to off first; then pulses on D7, K-KA pulls in'), ('4', '<b>Position is read</b>', 'signals to Stop; frog live only if one end is proven'), ('5', '<b>First clear reading</b>', 'three beams and train detector clear together: moves allowed')], (16, 130, None))
    co = table(['Correction from the check on paper', 'What it prevents'], [('10 kohm from D7 to 0 V', 'noise on the open pin holds the relay in while the controller restarts'), ('Unused half of the timer tied to 0 V', 'undefined behaviour; demanded by the maker'), ('Pull-up at the reset pin 2.2 to 4.7 kohm, not 10', 'edge slower than the 500 ns the timer allows'), ('Capacitors at the monitor: 0.1 µF at three pins', 'cuts on short dips; none is on the parts list yet'), ('Stronger transistor at the coils of K-KA and servo relay', 'only 4.15 V left at the coil; a hot relay may need 4.3 V'), ('4.7 kohm across the switched 5 V', 'D29 could read “present” on a dead line')], (238, None))
    body = s.html() + f'<div class="c2 mt"><div>{su}<div class="mt">' + ul(['<b>Longest time with a green signal after a freeze:</b> 0.10 s timer + release of the relay (5 ms at most without a diode, longer with one, not published): approximately 0.12 s, to be measured.', '<b>A program that hangs but still pulses</b> is the gap of this circuit. Rule: the pulse is made only at the end of a complete round, after every check, never by a timer in the controller.']) + f'</div></div><div>{co}<div class="mt">' + ul(['<b>Tests:</b> stop the program by force; hold the controller in reset; lower the 5 V slowly to 4.0 V; pull the 12 V plug. Every time: relay open before 4.3 V, no movement at the points, light 5 flashes if 12 V is present.']) + '</div></div></div>'
    return page('What Happens if the Program in a Hut Freezes? In Detail', 'Two chips and one relay: values, voltages, start-up order, and six corrections found when the circuit was checked.', body, 'Red: added by the check, not on the parts list yet. D29: input of the controller that reads the switched 5 V. Keep-alive relay: Omron G2R-2 DC5, 2 x 5 A; its second contact feeds light 5. Values from the data sheets of Texas Instruments, Omron and Microchip; calculated, not tested.')
