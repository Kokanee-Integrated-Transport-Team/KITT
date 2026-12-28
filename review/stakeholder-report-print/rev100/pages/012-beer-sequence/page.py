import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

s = S(960, 132)
boxes = [(0, 138, ['Order station', 'steps 1, 2, 15'], INK),
         (172, 152, ['Main computer', 'steps 2 to 4, 6, 9, 15'], INK),
         (358, 160, ['Fridge, loading lift A', 'steps 5 to 9'], INK),
         (552, 160, ['Unloader, wall lift B', 'steps 10 to 14'], INK),
         (746, 120, ['Pick-up tray', 'steps 14, 15'], INK),
         (900, 60, ['Recipient', 'step 15'], INK)]
chain(s, 6, 50, boxes)
s.t(141, 76, 'serial 9600 baud', 12, BL, 400, 'start')
s.t(420, 76, 'USB to each machine board', 12, BL, 400, 'end')
d = 'M300 112L720 112'; s.p(d, GN, 5.2); s.p(d, '#fff', 2.2)
s.r(470, 96, 70, 12, '#fff', INK, 1.4); s.c(484, 110, 4, '#fff', INK, 1.4); s.c(526, 110, 4, '#fff', INK, 1.4)
s.r(494, 86, 22, 10, '#fff', BL, 1.6, 4)
s.t(300, 128, 'beer train: legs run by the command station; each leg starts only when the main computer allows it', 12, INK)
s.l(438, 56, 438, 104, GR, 1, '3 3'); s.l(632, 56, 632, 104, GR, 1, '3 3')
s.t(444, 100, 'A', 12.5, INK, 600); s.t(638, 100, 'B', 12.5, INK, 600)

B, O, D, P, X = st('built'), st('bought'), st('designed'), st('proposed'), st('unknown')
heads = ['', 'Step', 'Device', 'Check that proves it', 'Limit', 'Status']
rows = [
 ('1', 'Card tap', 'order station: tag reader', 'tag number read, TAP sent; no reply: ring shows REJECTED', '4 s', B),
 ('2', 'Order accepted', 'main computer, order queue', 'reply OK, QUEUED or NO; tap intake on the main computer not written', 'QUEUED 300 s', D),
 ('3', 'Ready check', 'main computer; lift board', 'lift reports STATE BOTTOM, heartbeat live; fridge not known empty', 'heartbeat 3 s', D),
 ('4', 'Train to A', 'command station; turnout huts', 'two end-of-travel contacts per turnout prove the route; blocks clear', 'not built', D),
 ('5', 'Train held at A', 'zone node A, beams, K-R1, K-R2', 'own tag read; inner beam blocked, outer clear 0.5 s; rails at A dead', '250 ms', P),
 ('6', 'Lift armed', 'main computer to lift board', 'GO sent; lift answers ACK GO and STATE ARMED', '2 s (est.)', D),
 ('7', 'Can on cart', 'fridge barrel; lift cart', 'beer-on-cart switch held 1 s, else NOBEER; then BEER 1, STATE UP', '30 s', D),
 ('8', 'Can on car', 'lift cart; loader at the top', 'top limit; beer-on-train sensor on 300 ms, else FAULT; then LOADED', '10 s', D),
 ('9', 'Train leaves A', 'lift board; main computer', 'DONE and STATE BOTTOM; never on LOADED alone', '15 s (est.)', D),
 ('10', 'Train held at B', 'main computer; sensor at B', 'block detection and the car-in-position sensor (not designed) both', '5 s', P),
 ('11', 'Can off car', 'unloader plates, board A', 'can-on-car sensor stable 0.5 s; plates close and lift; sensor clears', '1.5 s', P),
 ('12', 'Can in cart', 'wall lift cart, board B', 'top beam blocked 400 ms', '3 s', P),
 ('13', 'Train released', 'unloader board A', 'both plate HOME switches made, can-on-car clear; rails at B live again', '20 s', P),
 ('14', 'Can to the tray', 'wall lift, 1350 mm at 30 mm/s', 'cart-empty beam clear, tray beam blocked; no descent onto a full tray', '62 s', P),
 ('15', 'Can taken', 'recipient; tray beam; keyboard', 'tray clear 5 s; TAKEN at the keyboard closes the order, frees the lift', 'none', P),
]
L = [('TAP not answered in 4 s:', 'REJECTED; no order.'),
     ('Order station hears nothing for 3.5 s:', 'shows offline, ignores taps.'),
     ('Lift heartbeat lost for 3 s (est.):', 'run on HOLD; the run never sends RESET.'),
     ('Beer-on-cart not seen in 30 s:', 'NOBEER; lift back to waiting for GO.')]
R = [('Beer-on-train not seen in 10 s:', 'FAULT reported to the main computer.'),
     ('No can on the car at B:', 'train released, NO CAN reported.'),
     ('Any unloader or wall lift limit:', 'motor stops first, reports second; one retry at most.'),
     ('Alarm at B:', 'holds until reset.')]
ub = lambda q: ul([f'<b>{a}</b> {b}' for a, b in q])
fails = f'<h2 class="rd" style="margin:8px 0 3px">If a step fails</h2><div class="row" style="gap:28px"><div style="flex:1">{ub(L)}</div><div style="flex:1">{ub(R)}</div></div>'
body = s.html() + '<div style="margin-top:6px">' + table(heads, rows, (24, 108, 196, 442, 92, None)) + '</div>' + fails
foot = ('Limit: time after which the step fails and the run holds; est.: estimate in the source. Step 4: the lined report must expire by itself (required, not built). '
        'Step 5: full-size proposal (coordinator); the test oval stops at siding-end beams. Step 7: the fridge is parked. '
        'Step 9: the train may leave once the empty cart is below the track (host decision), after the second safety check; until then it waits for the bottom switch. '
        'Simulations use a 30 s loading stop (assumption until the lifts are timed). Sources: order station firmware and protocol; delivery-run design on main; loading lift program and unloader sequence (lift designer); lift and hatch design (proposed); host decisions of 25 December.')
finish(__file__, land('Beer Delivery Sequence', body, foot=foot))
