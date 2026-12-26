# pair 2: the circuit of one light, and why a fault leaves it dark
from kit import *
def a():
    s = D(960, 322); y = 62; X1, X2 = 512, 700
    s.r(1, 14, 500, 306, '#fafafc', GR, 1.2, 4); s.t(12, 32, 'Turnout hut', 13.5, INK, 600); s.r(X2, 14, 258, 226, '#fafafc', GR, 1.2, 4); s.t(X2 + 246, 32, 'Signal mast', 13.5, INK, 600, 'end'); s.t(606, 32, 'ribbon cable, 0.5 m', 12.5, INK, 600, 'middle'); s.t(606, 47, '0.08 mm² (28 AWG)', 12, GR, 400, 'middle')
    # +5 V path
    s.box(14, y - 18, 94, 36, ['5 V supply', '1.5 A'], '#fff'); s.wi((108, y), (176, y)); s.no(188, y, 1); s.wi((200, y), (290, y)); s.fuse(301, y); s.wi((312, y), (760, y)); s.t(188, y - 14, 'K1', 13, INK, 600, 'middle'); s.t(301, y - 12, '0.25 A', 12.5, INK, 600, 'middle'); s.t(340, y - 7, '+5 V for all lights', 12.5, BL)
    for x in (X1 - 11, X2): s.ter(x, y)
    # three lights: +5 V bus on the right, LED, resistor, cable, driver
    s.wi((760, y), (926, y), (926, 120), w=2.4)
    for i, (c, n, cur, on) in enumerate((('g', 'green', '3.8 mA', 1), ('y', 'yellow', '5.5 mA', 0), ('r', 'red', '6.3 mA', 0))):
        yy = 120 + i*46; w = BL if on else '#9b9ca0'; lw = 2.4 if on else 1.4
        if i: s.wi((926, yy - 46), (926, yy), c='#9b9ca0', w=1.4)
        s.wi((926, yy), (886, yy), c=w, w=lw); s.p(f'M886 {yy-6}L874 {yy}L886 {yy+6}zM874 {yy-6}V{yy+6}', INK, 1.3, LAMP[c] if on else '#fff'); s.l(879, yy - 8, 874, yy - 14, INK, 1); s.l(873, yy - 8, 868, yy - 14, INK, 1); s.t(862, yy - 9, n, 12.5, INK, 600, 'end')
        s.wi((874, yy), (432, yy), c=w, w=lw); s.res(746, yy, '', w=32); s.t(746, yy + 19, '470 ohm', 12.5, INK, 400, 'middle'); s.t(746, yy - 9, cur, 12.5, INK, 600, 'middle')
        s.ter(X1 - 11, yy); s.ter(X2, yy); s.tr(420, yy)
        if i == 0: s.wi((409, yy), (386, yy), (386, 262), c=w, w=lw)
        else: s.wi((409, yy), (386, yy), c=w, w=lw)
        s.wi((420, yy - 9), (420, yy - 18), (330, yy - 18), c=INK, w=1.3); s.ar(258, yy - 18, 330, yy - 18, INK, 1.3); s.t(264, yy - 23, ('5 V: on', '0 V: off', '0 V: off')[i], 12, BL if on else GR)
    s.gnd(386, 262, t=''); s.t(374, 274, '0 V', 12, GR, 400, 'end')
    s.tt(404, 256, ['Light driver', '8 transistors,', '0.4 A each;', 'input open = off'], 12.5); s.t(420, 306, '', 12.5)
    # controller
    s.r(118, 92, 140, 134, '#fff', GR, 1.3, 3); s.tt(188, 112, ['Controller', 'runs the hut program', 'and sets one pin per', 'light: 12 per turnout'], 12.5, a='middle'); s.t(188, 184, 'pin D7: a pulse in', 12.5, INK, 400, 'middle'); s.t(188, 199, 'every pass, under 5 ms', 12.5, INK, 400, 'middle')
    s.wi((188, 226), (188, 248), c=INK, w=1.4); s.ar(188, 226, 188, 249, INK, 1.4)
    s.box(130, 250, 116, 52, ['Timer', 'runs out after 0.1 s', 'without a pulse'], '#fff', INK); s.wi((130, 276), (96, 276), c=INK, w=1.4); s.ar(130, 276, 98, 276, INK, 1.4)
    s.coil(62, 276, 'coil K1', 1, 70, 26); s.p(f'M62 262V84H188V{y+8}', GR, 1.2, dash='4 3'); s.t(14, 306, 'held in by timer', 12, GR); s.t(68, 98, 'closes', 12, GR)
    s.box(276, 256, 92, 42, ['Voltage watch', 'under 4.55 V'], '#fff', INK, 12); s.ar(276, 282, 248, 282, INK, 1.4)
    # mast words
    s.tt(700, 262, ['In the mast: all plus legs of the LEDs joined.', 'In its foot: one resistor per light, 0.02 W.', 'Current = (5.0 V - LED voltage) / 473 ohm.'], 12.5, head=0)
    T = table(['Fault', 'What happens in the circuit', 'The signal shows', 'Who notices'], [
        ('Hut program stops or hangs', 'No pulse on pin D7. After 0.1 s the timer lets K1 go and its contact takes the +5 V off all lights', '<b>dark = Stop</b>', 'main computer, no report for 0.25 s'), ('Controller restarts', 'All pins are open inputs. A resistor inside the driver pulls each input to 0 V', '<b>dark, then red</b> until a fresh order', 'main computer'),
        ('5 V sags below 4.55 V', 'The voltage watch blocks the timer, K1 opens', '<b>dark = Stop</b>', 'main computer'), ('+5 V conductor cut, or shorted to 0 V', 'No voltage at the LEDs; a short opens the resettable fuse at 0.5 A', '<b>dark = Stop</b>', 'nobody by itself'),
        ('Light conductor cut, LED burnt out', 'No current through this one LED', '<b>one head dark</b>, counts as Stop', 'nobody: inspection'), ('<span class="rd">Light conductor touches 0 V</span>', 'The LED gets its 0 V without the transistor and lights', '<b class="rd">could show a false light</b>', 'nobody: next page'),
        ('<span class="rd">Contact of K1 welded</span>', 'A hung program no longer darkens the lights', '<b class="rd">last lights stay</b>', 'at the next start: pin D29 finds 5 V where none may be')], (196, None, 190, 220))
    return page('How Is a Light Switched, and Why Does a Fault Make It Dark?', 'Each light needs two things at once: +5 V through a relay that only a running program holds in, and 0 V through its own transistor.', s.html() + T + '<div class="c2 mt"><div>' + ul(['<b>Why the relay:</b> a program that hangs leaves its pins as they were, and a green would stay on. The relay needs new pulses all the time.', '<b>Why one resistor per light:</b> it sets the current and keeps a crossed conductor from burning an LED.']) + '</div><div>' + ul(['<b>Why +5 V is common and 0 V is switched:</b> the driver chip can only connect to 0 V. A light then needs a deliberate connection to come on.', '<b>One broken +5 V conductor</b> of the entry signal has no effect: four run side by side.']) + '</div></div>',
        pair('Drawn with the green light on (blue: current flows). Mega 2560 controller, driver TBD62083APG, timer CD74HC123E, relay G2R-2. Currents calculated with typical LED voltages of 2.0, 2.4 and 3.2 V; the LEDs are not selected. A dark signal counts as Stop (rule 27). Designed on paper, not constructed.'))
def b():
    s = D(960, 192); N = [('+5 V', ''), ('green', 'main'), ('+5 V', ''), ('green', 'siding'), ('+5 V', ''), ('yellow', 'siding'), ('yellow', 'main'), ('+5 V', ''), ('red', 'main'), ('red', 'siding')]; C = {'+5 V': '#fff', 'green': LAMP['g'], 'yellow': LAMP['y'], 'red': LAMP['r']}
    s.t(0, 12, 'Ribbon cable of the entry signal, cut across: 10 conductors, 1.27 mm apart. What does a bridge between two neighbours do?', 13.5, INK, 600)
    x = lambda i: 44 + i*97
    for i, (n, h) in enumerate(N):
        s.r(x(i) - 26, 30, 52, 26, C[n], INK if n == '+5 V' else 'none', 1.4, 13); s.t(x(i), 47.5, str(i + 1), 13, INK if n in ('+5 V', 'yellow') else '#fff', 600, 'middle', 0); s.t(x(i), 74, n + (', ' + h if h else ''), 12.5, INK, 600 if n == 'green' else 400, 'middle')
    G = [(0, 5, 'green shorted to +5 V: no current through the LED, dark. If switched on, 0.8 A flow through the', 'driver and the 0.25 A fuse opens at 0.5 A: all dark'), (5, 6, 'both yellows', 'light together'), (6, 8, 'dark, or fuse', 'opens'), (8, 9, 'both reds', 'light together')]
    for a1, b1, l1, l2 in G:
        s.p(f'M{x(a1) + (20 if a1 else 0)} 84V92H{x(b1) - (20 if b1 < 9 else 0)}V84', GR, 1.2); m = (x(a1) + x(b1))/2; s.t(m, 108, l1, 12.5, INK, 400, 'middle'); s.t(m, 123, l2, 12.5, INK, 400, 'middle')
    s.t(0, 150, '**Result of the nine neighbour pairs:** none can light a green. Main and siding signal: 5 conductors, +5 V, green, +5 V, yellow, red, with the same result.', 12.5)
    s.t(0, 166, '**Still possible:** a green conductor that touches a bare 0 V part, in the hut or at the foot. The order of the 20-pin plug in the hut is not fixed yet; there', 12.5); s.t(0, 182, 'too, each green belongs between two +5 V pins.', 12.5)
    L = table(['Light', 'LED', 'Least', 'Typical', 'Most'], [('red', '2.0 V', '5.6 mA', '6.3 mA', '7.1 mA'), ('yellow', '2.4 V', '4.8 mA', '5.5 mA', '6.2 mA'), ('green', '3.2 V', '3.2 mA', '3.8 mA', '4.5 mA')], (54, 48, 56, 56, None))
    F = table(['Load on the light fuse', 'Current'], [('all signals at Stop: 4 reds', '25 mA'), ('all 12 lights on, a fault', '62 mA'), ('the same, with the block lights of 2 blocks', '101 mA'), ('fuse 0.25 A at 40 °C (104 °F) holds', '200 mA')], (None, 66))
    P = table(['Light', 'Entry: main head', 'Entry: siding head', 'Main', 'Siding'], [('green', 'D37', 'D40', 'D43', 'D46'), ('yellow', 'D38', 'D41', 'D44', 'D47'), ('red', 'D39', 'D42', 'D45', 'D48'), ('conductors', '10 for both heads, 4 of them +5 V', '', '5', '5')], (72, 104, 112, 52, None)).replace('<td class="">10 for both heads, 4 of them +5 V</td><td class=""></td>', '<td colspan="2">10 for both heads, 4 of them +5 V</td>')
    U = table(['Fuse', 'Bridge +5 V to a driver that is on', 'Dead short at the mast foot', 'Conductor in the mast, 0.05 mm² (30 AWG), 0.86 A'], [('0.5 A, opens at 1.0 A', '1.1 A: opens late or not at all; driver rated 0.4 A', '3.6 A: opens', '<span class="rd">not protected between 0.86 and 1.0 A</span>'), ('0.25 A, opens at 0.5 A', '0.8 A: opens', '1.6 A: opens', '<span class="gn">protected: recommended</span>')], (136, 268, 160, None))
    Q = table(['Test before the first signal is fitted', 'Passed when'], [('Stop the pulse on D7, high and low, and pull the 5 V down slowly', 'dark within 0.12 s; K1 opens before 4.3 V'), ('Hold the controller in reset for 10 s', 'all lights dark, K1 stays open'), ('Crush the ribbon cable, then bridge every neighbour pair in turn', 'no green at any pair, no part hot'), ('Each LED at 4.8 and 5.2 V, seen from the floor', 'three colours equally bright; else one resistor value per colour')], (400, None))
    body = s.html() + '<div class="mt"></div>' + f'<div class="row" style="gap:26px"><div style="width:270px"><h2>LED currents <span>(4.8 to 5.2 V, resistor 5 %)</span></h2>{L}</div><div style="width:264px"><h2>Loads</h2>{F}</div><div style="flex:1"><h2>Controller pins, proposed</h2>{P}</div></div><div class="mt"></div><h2>Which fuse protects the thin conductors?</h2>{U}<div class="mt"></div>{Q}'
    body += '<div class="mt"></div>' + ul(['<b>Timer:</b> 0.45 x 220 kohm x 1 µF = 0.099 s (proposed values), plus 5 ms for the relay. <b>To be added:</b> a 10 kohm resistor from pin D7 to 0 V. Without it the pin floats during a restart, and noise could keep K1 closed.', '<b>Second light driver:</b> two chips carry 16 lights, 12 for signals and 4 for the block light. None is spare.'])
    return page('How Is a Light Switched, and Why Does a Fault Make It Dark? In Detail', 'Neighbouring conductors are the likely fault in a crushed cable. Their order is chosen so that no neighbour of a green can switch it on.', body,
        'Currents: (supply - LED voltage) / (470 ohm + 3.25 ohm of the driver). Fuse: Bourns MF-R data sheet, resistance after a trip 3.0 ohm (0.25 A) and 1.17 ohm (0.5 A). 0.86 A for 30 AWG: common handbook value. All calculated; not constructed or tested.')
