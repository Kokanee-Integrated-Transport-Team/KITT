import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

s = S(960, 452)
BF = '#e6e6fb'
s.t(0, 14, 'Lift program on the Rev G bench board, as coded', 13.5, INK, 600)
s.t(960, 14, 'Blue: a check that must pass', 12.5, BL, 600, 'end')
W, H, G = 222, 82, 24
steps = [('0', 'Power-up', ['top and bottom limit both on:', 'FAULT'], 1),
         ('1', 'Homing', ['not at bottom: down at 50 mm/s,', 'by itself, unless STOP is held'], 0),
         ('2', 'BOTTOM, green', ['waits for GO from the Pi;', 'GO refused in any other state'], 0),
         ('3', 'ARMED, blue', ['beer-on-cart held 1 s within 30 s;', 'else NOBEER, back to BOTTOM'], 1),
         ('4', 'UP', ['first trip 50 mm/s, measures shaft', '(500 to 3500 mm); then 150 mm/s,', '25 mm/s for the last 100 mm'], 1),
         ('5', 'TOP', ['beer on train held 300 ms', 'within 10 s, else FAULT;', 'then LOADED to the Pi'], 1),
         ('6', 'DOWN', ['to the bottom limit'], 0),
         ('7', 'DONE n', ['beer-on-cart off 0.5 s after', 'arrival, else FAULT;', 'n = total delivered'], 1)]
for i, (n, a, ls, chk) in enumerate(steps):
    x = (i % 4) * (W + G); y = 26 + (i // 4) * (H + 22)
    c = BL if chk else GR
    s.r(x, y, W, H, BF if chk else '#fff', c, 1.6, 5)
    s.t(x + 10, y + 19, n, 15, c, 600, 'start', 0); s.t(x + 30, y + 19, a, 13, INK, 600, 'start', 0)
    for j, l in enumerate(ls): s.t(x + 10, y + 38 + 14.5 * j, l, 12, GR, 400, 'start', 0)
    if i % 4: s.ar(x - G + 2, y + H / 2, x - 3, y + H / 2, GR, 1.4)
s.p(f'M{3 * (W + G) + W / 2} {26 + H}V{26 + H + 11}H{W / 2}V{26 + H + 20}', GR, 1.4, ex='marker-end="url(#m6c6d6f)"')
s.r(0, 222, 960, 40, '#fff', RD, 1.4, 5)
s.t(10, 238, '**Any state, STOP wire low or STOP message:** halt, STATE STOPPED, red flashing. Restart: RESET message (refused while the STOP wire is low)', 12, INK, 400, 'start', 0)
s.t(10, 254, 'or the reset button held 1 s. Every restart homes by itself. Start switch still on 1.5 s after leaving, or 50 mm past the measured shaft: FAULT.', 12, INK, 400, 'start', 0)

# proposed timeline
y0 = 300
s.t(0, y0 - 14, 'Coordinator&rsquo;s loading sequence at A, PROPOSED. T = car proven at its mark; times estimated', 13.5, INK, 600)
X = lambda t: 40 + (t + 80) * 4 if t <= 0 else 360 + t * 28
ya = y0 + 62
s.l(X(-80), ya, X(20), ya, INK, 1.6)
for t in range(-80, 1, 10): s.l(X(t), ya - 4, X(t), ya + 4, GR, 1)
for t in range(2, 21, 2): s.l(X(t), ya - 4, X(t), ya + 4, GR, 1)
s.t(X(-80), ya + 18, 'T &minus; 80 s', 12, GR, 400, 'middle')
s.t(X(10), ya + 18, 'T + 10 s', 12, GR, 400, 'middle'); s.t(X(5), ya + 18, 'after T: scale x7', 12, GR, 400, 'middle')
EV = [(-80, ['CAN to fridge', 'cart at bottom'], 1, GR),
      (-70, ['CAN ON CART', '1 s steady'], -1, GR),
      (-49, ['AT WAIT', 'brake proof, asleep'], 1, GR),
      (-36, ['RELEASE: rails live', 'S1, S2 closed; 13 s reserve'], -1, GN),
      (0, ['T: train stands', 'HOLD, rails dead'], 1, RD),
      (2, ['GO', 'CS on; lift wakes'], -1, BL),
      (14, ['LOADED', 'can seen on the car'], 1, BL),
      (19, ['AT WAIT, DONE', 'S1, S2 closed'], -1, GR),
      (20, ['rails live,', 'train leaves'], 1, GN)]
for t, ls, up, c in EV:
    x = X(t); s.c(x, ya, 4, c, c, 0)
    ty = ya - 44 if up > 0 else ya + 40
    s.l(x, ya, x, ty + (14 if up > 0 else -12), c, 1)
    a = 'end' if t >= 19 else ('start' if t <= -80 else 'middle')
    if t == 20: a = 'end'
    if t == 19: a = 'end'
    if t in (-80, -49): a = 'start'
    s.t(x, ty, ls[0], 12.5, INK, 600, a); s.t(x, ty + 14, ls[1], 12, GR, 400, a)
s.t(0, 448, 'Time at A: 20 s, plan 23 s; 34 s if the cart goes back to the bottom; 47 s without the waiting place, also for an order later than 67 s before T.', 12, INK)

left = [('Builder&rsquo;s protocol text:', 'on LOADED &ldquo;Restart the train&rdquo;.'),
        ('Host decision:', 'the train is held until the lift reports BOTTOM.'),
        ('Later host decision:', 'the train may leave once the empty cart is back at S-WAIT and a light beam proves the opening empty, subject to a second safety check. Until then the train waits for the bottom switch.')]
right = [('Pi side, on the main branch:', 'ARMED within 2 s (est.); LOADED within 10 s, else FAULT; DONE and BOTTOM 15 s after LOADED (est.); the train is never started on LOADED alone.'),
         ('Heartbeat:', 'the board sends HB once a second but checks none from the Pi; the Pi holds the train after 3 s without HB (est.). Final firmware not started.'),
         ('Order of GO and fridge:', 'the protocol example sends GO and starts the fridge in the same step, before ARMED is reported.')]
ub = lambda q: ul([f'<b>{a}</b> {b}' for a, b in q])
body = s.html() + f'<div class="row" style="margin-top:6px;gap:26px"><div style="flex:1"><h2 class="rd">Train release: sources disagree</h2>{ub(left)}</div><div style="flex:1"><h2>Messages and time limits</h2>{ub(right)}</div></div>'
foot = (st('designed') + ' Lift program: as coded, not merged; the motor has run on the bench at 20 mm/s; full sequence not confirmed. '
        + st('proposed') + ' Sequence at A: coordinator&rsquo;s paper design. Simulations use a 30 s loading stop until the lifts are built and timed. '
        'Sources: order station branch firmware and protocol; delivery run document on main; waiting-with-can design (proposed); lift and hatch design (proposed); host decisions of 20 to 25 December.')
finish(__file__, land('Loading Lift: Sequence', body, foot=foot))
