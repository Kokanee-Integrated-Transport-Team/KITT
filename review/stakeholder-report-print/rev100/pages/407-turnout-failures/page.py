import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
# Failure cases stated by a source, grouped by controller, cable and supply. Facts: sources.md.
W = (176, None, 86)
H = ['Failure', 'Result', 'Basis']
ctl = table(H, [
    ('Mega hangs or resets', 'D7 pulses stop; K-KA opens after about 100 ms: servo, lamps, K-FE and K-RT lose power together. A dead frog stalls a loco. A live route ends in a full stop within about 0.45 s. Restart with the throw hold on.', 'draft'),
    ('Mega held in reset', 'D6 and D8 float; their 10 kohm pull-downs keep the servo off and the frog dead.', 'draft'),
    ('Logic rail low', 'TL7705A holds the timer reset below 4.46 to 4.64 V: K-KA opens at or before the 4.3 V brown-out.', 'draft'),
    ('K-KA contact welds', 'A hung node keeps lamps and frog feed as they were. Residual risk; D29 readback shows it at start-up.', 'draft'),
    ('Pins left floating in reset', 'D7 may float into the timer (10 kohm pull-down proposed); the K-SV check on D22 proves nothing.', 'check finding'),
    ('Pi lost', 'All locos e-stopped in about 1.1 s; every lined latch clears; no route can start.', 'open proposal')], W)
cab = table(H, [
    ('Contact wire open, switch stuck, link unhooked', 'X low: position UNKNOWN, frog dead in hardware, route refused; a moving train gets a full stop.', 'draft'),
    ('Contact wires A and B shorted', 'X high at both ends; K-RT may take the wrong rail; only the program protects. Bench test.', 'draft'),
    ('IR receiver wire broken', 'Draft: OUT, VS or GND broken reads FOULED through the 33 kohm pull-up in the TSSP4038; OUT shorted to 0 V caught by the emitter-off test. Check finding: no pull-up on D34 to D36, a cut wire may float low = clear. Not settled.', 'draft; check finding'),
    ('DCC tap A open', 'Node reports CS-MAIN dead; the Pi clears the track-output latch after 500 ms; all off, STOPPED.', 'draft'),
    ('DCC tap B open', 'The head facing the far track output stays at Stop.', 'draft'),
    ('Controller dead or cable cut', 'Turnout expires; the whole block counts occupied.', 'decision'),
    ('Wrong plug in a socket', 'Different plug families: cannot seat. Tried on the first finished hut.', 'draft')], W)
sup = table(H, [
    ('PSU-A or PSU-B fails; 12 V fault in a hut', 'Two huts dark: servos, lamps, frogs dead; blocks count occupied. One hut fault may drop both: its 2 A fuse is 1.75 to 2.5 times below the supply hiccup start.', 'draft'),
    ('Accessory rail lost', 'X low: position UNKNOWN, frog dead, lamps dark; the node still reports on CAN.', 'draft'),
    ('TRACK POWER STOP pressed', 'Points stay; frog relays keep their state; nodes stay powered and report the track dead.', 'draft'),
    ('Mains outage and return', 'Nodes restart: nothing moves; lamps dark, then Stop.', 'draft'),
    ('Servo stall above 1.00 A', 'Accessory regulator must become a 2 A part. AD002 stall current not known.', 'draft')], W)
s = S(720, 100)
s.t(0, 12, 'Keep-alive: what drops when the program stops', 12.5, INK, 600)
s.l(0, 46, 300, 46, GN, 2.2); s.t(0, 30, 'D7 pulses every loop pass', 12, GR)
for x in range(8, 300, 22): s.l(x, 46, x, 36, GN, 1.6)
s.l(300, 46, 700, 46, RD, 2.2, '5 4'); s.t(306, 30, 'pulses stop', 12, RD, 600)
s.l(300, 54, 300, 94, INK, 1); s.l(410, 54, 410, 94, INK, 1); s.ar(300, 76, 410, 76, INK, .9, 1); s.t(355, 70, 'about 100 ms', 12, INK, 400, 'middle')
s.tt(420, 72, ['K-KA opens: servo rail, contact feed, frog coils', 'and lamps dead; signals dark = Stop'], 12, INK, dy=14, head=0)
body = (f'{s.html()}<h2 class="rd">Controller Failures</h2>{ctl}<h2 class="rd">Cable Failures</h2>{cab}<h2 class="rd">Supply Failures</h2>{sup}')
finish(__file__, port('Turnout: Controller, Cable and Supply Failures', body,
    foot='Basis: draft = test-oval system draft, marked do not build; decision = host decision; check finding = hardware check of 25 December, not re-verified; open proposal = an open repository proposal. Nothing is built or tested.<br>Sources: test-oval system draft of 24 December (section 11); host decisions of 22 December; hardware check of 25 December; turnout confirmation proposal of 24 December.'))
