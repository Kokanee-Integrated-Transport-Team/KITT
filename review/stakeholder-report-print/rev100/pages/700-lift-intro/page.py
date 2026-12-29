import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

s = S(720, 306)
# fridge, schematic
s.r(0, 40, 150, 262, '#fff', GR, 1.5); s.t(8, 58, 'Fridge (parked)', 12.5, INK, 600, 'start', 0)
for i in range(5):
    y = 82 + 34 * i; a, b = (14, 136) if i % 2 == 0 else (136, 14)
    s.l(a, y, b, y + 9, GR, 1.4)
    for k in range(3): s.c(a + (b - a) * (0.25 + 0.25 * k), y + 4.5 * (0.25 + 0.25 * k) * 2 - 8, 6, '#fff', GR, 1)
s.c(104, 268, 16, '#fff', INK, 1.5); s.c(104, 268, 6, '#fff', INK, 1.2); s.t(76, 272, 'barrel', 12, INK, 600, 'end', 0)
s.l(150, 280, 216, 286, INK, 1.6)
s.t(154, 302, 'ramp 5&deg;', 12, GR)
# shaft
X0, X1 = 222, 290
s.r(204, 290, 104, 14, '#fff', INK, 1.5)
s.l(X0, 36, X0, 290, INK, 1.6); s.l(X1, 36, X1, 290, INK, 1.6)
s.r(204, 20, 104, 18, '#fff', INK, 1.5)
for y in range(52, 280, 10): s.c(X0 + 4, y, 1.6, AM, AM, 0); s.c(X1 - 4, y, 1.6, AM, AM, 0)
s.l(256, 52, 256, 272, GR, 1.2); s.l(264, 52, 264, 272, GR, 1.2); s.c(260, 52, 5, '#fff', GR, 1.2); s.c(260, 272, 5, '#fff', GR, 1.2)
s.r(232, 266, 48, 18, '#fff', BL, 1.6); s.c(256, 258, 8, '#fff', INK, 1.4)
s.r(226, 48, 10, 8, INK, INK, 0); s.r(226, 284, 10, 6, INK, INK, 0)
s.r(208, 292, 14, 10, '#fff', GR, 1, dash='2 2'); s.r(290, 292, 14, 10, '#fff', GR, 1, dash='2 2')
s.r(292, 130, 22, 54, '#fff', BL, 1.4)
# track and car
s.l(308, 30, 470, 30, INK, 2.2); s.l(308, 34, 470, 34, INK, 1.2)
s.r(380, 10, 70, 18, '#fff', INK, 1.4); s.c(398, 34, 4, '#fff', INK, 1); s.c(432, 34, 4, '#fff', INK, 1)
s.ar(300, 16, 372, 16, BL, 1.4); s.r(338, 38, 10, 8, INK, INK, 0)
# leaders and labels
L = [((300, 16), (480, 18), ['Loader at the top', 'existing loader, tested (lift designer)']),
     ((343, 42), (480, 52), ['Beer on train, sensor 4', 'NO, held 300 ms']),
     ((231, 52), (480, 86), ['Top limit switch', 'NC in the code']),
     ((286, 100), (480, 120), ['LED strips, 2 x 90 WS2812']),
     ((314, 157), (480, 150), ['FLOW panel 182 x 212 mm', '18 LEDs, 25 mm proud']),
     ((264, 200), (480, 184), ['GT2 belt, 20-tooth pulley, 1:1', 'stepper on a TMC2209 driver;', 'type not confirmed, position not stated']),
     ((280, 270), (480, 234), ['Cart, beer-on-cart switch', 'NO, held 1 s']),
     ((236, 287), (480, 268), ['Bottom limit switch, NC']),
     ((304, 297), (480, 290), ['Bottom frame 190 x 110 mm, 60 mm high,', 'foam pads; no brake fitted'])]
for q, to, ls in L:
    s.lead(to[0] - 4, to[1] - 4, q[0], q[1]); s.tt(to[0], to[1], ls, 12, INK, dy=14)
s.t(0, 14, 'Can path, schematic, not to scale', 12.5, GR, 600)

rows = [('Machine, foam pads', '&ldquo;built and it works&rdquo;; no test record', 'the foam is the only drop protection today', st('built')),
        ('Rev G bench board', 'motor 20 mm/s up and down on the breadboard; current not set; full sequence not confirmed', 'runs the program below (status of 4 December); Rev H replaces it', '<span class="st b">BUILT, TESTED in part</span>'),
        ('Stepper motor', 'stated: NEMA 17, 17HS19-2004S1, 2.0 A, 0.59 N.m (listing, label not read); for this lift: not known', 'no rear shaft for a brake (not confirmed)', st('unknown')),
        ('Drive', 'GT2 belt, 20-tooth pulley, 1:1; 80 steps/mm', 'position by step count between the limits', st('designed')),
        ('Switches (5)', 'limits NC; can on cart, on train, reset NO', 'each one proves a step; types not known', st('unknown')),
        ('Lamps', '202 WS2812; FLOW panel 1.1 A (est.)', 'the panel needs its own 5 V converter', st('designed')),
        ('Loader at the top', 'existing loader, tested (lift designer)', 'moves the can onto the car', st('built')),
        ('Power-off brake', 'none fitted; part not chosen', 'required; without it the cart drops on reset', st('unknown')),
        ('Control board', 'Rev H, ten ordered, not received', 'proposed: one per machine, ten boards', st('bought')),
        ('Card, stop, rail relays', 'coordinator&rsquo;s paper design', 'the wired proofs; see Rails at A', st('proposed'))]
tab = table(['Part', 'Data', 'Why it matters', 'Status'], rows, (118, 262, 238, None))
how = ul(['<b>Power-up:</b> both limits on: FAULT; else homes down, 50 mm/s.',
          '<b>Fill:</b> one can from the fridge barrel; beer-on-cart held 1 s within 30 s of GO.',
          '<b>Lift:</b> first trip 50 mm/s measures the shaft (500 to 3500 mm); then 150 mm/s, 25 mm/s for the last 100 mm.',
          '<b>Load, return:</b> sensor 4 sees the can on the car 300 ms within 10 s; down to the bottom; can-on-cart off 0.5 s after arrival.',
          '<b>Stop:</b> STOP wire low or message: halt; RESET or button 1 s restarts and homes.',
          '<b>Hold:</b> driver enabled at all times, also in FAULT and STOPPED: full current holds the cart; on supply loss or reset it drops to the foam.'])
dec = ul(['<b>Brake:</b> holds a full can without power; required before the link and live tests; waiver asked, not granted.',
          '<b>Stop:</b> station e-stop removes motor power directly; master e-stop; none through the main computer.',
          '<b>Main computer link:</b> USB through J5 and an isolated adapter; no wireless; stop on a lost heartbeat.',
          '<b>Train:</b> held until BOTTOM; can waiting below the track and early departure allowed, each subject to a safety check.',
          '<b>Track:</b> a fail-safe relay in the section feed, driven by the cart-at-bottom switch.',
          '<b>Supply:</b> one 24 V main, bucks; model, rating not known. Lift on it: intended, being explored (coordinator).'])
body = (s.html() + f'<div style="margin-top:10px">{tab}</div>'
        + f'<div class="row" style="gap:20px"><div style="flex:1"><h2>Lift program, as coded</h2>{how}</div><div style="flex:1"><h2>Decided by the host</h2>{dec}</div></div>')
foot = ('ELEV-LOAD-01 at A, on the bypass track beside the fridge (Phase 1). Track 193 mm from the wall in the model (host figure about 183 mm, open); rail height about 2.30 m (host), 2.40 m in the models: not measured. '
        'Sources: lift designer&rsquo;s comments of 22 to 27 December; order station branch firmware; host decisions of 20 to 27 December; host answer of 28 December.')
finish(__file__, port('Loading Lift at A', body, foot=foot))
