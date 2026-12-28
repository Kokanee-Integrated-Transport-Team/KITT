import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

# Proposed loading sequence at A with the proof for every step (host on sample page 83: "ELABORATE" on "Proven by" and "If not proven").
s = S(960, 162)
s.t(0, 13, 'Loading at A, T = beer car proven at its mark; times estimated', 13.5, INK, 600)
X = lambda t: 40 + (t + 80) * 4 if t <= 0 else 360 + t * 28
ya = 88
s.l(X(-80), ya, X(20), ya, INK, 1.6)
for t in range(-80, 1, 10): s.l(X(t), ya - 4, X(t), ya + 4, GR, 1)
for t in range(2, 21, 2): s.l(X(t), ya - 4, X(t), ya + 4, GR, 1)
s.t(X(-80), ya + 16, 'T &minus; 80 s', 12, GR, 400, 'end'); s.t(X(10), ya + 16, 'T + 10 s', 12, GR, 400, 'middle'); s.t(X(5), ya + 16, 'after T: scale x7', 12, GR, 400, 'middle')
EV = [(-80, ['CAN to fridge', 'cart at bottom'], 1, GR, 'start'), (-70, ['CAN ON CART', '1 s steady'], -1, GR, 'start'),
      (-49, ['AT WAIT', 'brake proof, asleep'], 1, GR, 'start'), (-36, ['RELEASE: rails live', 'S1, S2 closed'], -1, GN, 'middle'),
      (0, ['T: train stands', 'HOLD, rails dead'], 1, RD, 'middle'), (2, ['GO', 'CS on; lift wakes'], -1, BL, 'middle'),
      (14, ['LOADED', 'can seen on the car'], 1, BL, 'middle'), (19, ['AT WAIT, DONE', 'S1, S2 closed'], -1, GR, 'end'), (20, ['rails live,', 'train leaves'], 1, GN, 'end')]
for t, ls, up, c, a in EV:
    x = X(t); s.c(x, ya, 4, c, c, 0); ty = ya - 34 if up > 0 else ya + 36
    s.l(x, ya, x, ty + (6 if up > 0 else -12), c, 1)
    s.t(x, ty - 8 if up > 0 else ty, ls[0], 12.5, INK, 600, a); s.t(x, (ty - 8 if up > 0 else ty) + 14, ls[1], 12, GR, 400, a) if up < 0 else s.t(x, ty + 6, ls[1], 12, GR, 400, a)
s.t(960, 158, 'Time at A: 20 s, plan 23 s; 34 s if the cart returns to the bottom; 47 s without the waiting place', 12, INK, 400, 'end')

R = lambda t: f'<span class="rd">{t}</span>'
rows = [('1 Fridge gives a can', 'lift bottom contact 3 and guard contact 3 in the fridge chain; fridge door contact', 'W22, 0.20 mm2 (24 AWG), fridge 24 V, 34 mA', R('barrel cannot leave HOME;') + ' no can released'),
        ('2 Can on the cart', 'beer-on-cart switch closed 1 s; &ldquo;outlet jammed&rdquo; off', 'lift board IN2', 'cart stays at the bottom; as coded: NOBEER 30 s after GO; time limit in the proposed sequence not known: coordinator'),
        ('3 Cart to S-WAIT, A held', 'S-WAIT closed; brake holds 2 s with motor and brake off; feed read off', 'IN4 (S-WAIT); IN6 feed live (W57)', 'no AT WAIT sent; cart cannot pass Z2 without CS (wired)'),
        ('4 Rails at A live', 'clear lines lit (T1, SR-3, S-CLR1 or S-WAIT; T2, SR-4, S-CLR2); K-H closed; K-R1, K-R2 in; tap 2 live; RDS off', 'W10a, W10b, own 4-core 0.20 mm2 (24 AWG); tap 2 on W5 to node A12', R('section A stays dead:') + ' a train stops at the dead track'),
        ('5 Car at its mark', 'own tag read; inner beam blocked, outer clear 0.5 s', 'tag reader W12 to node D18, D19; beams W12 to D34, D35', 'CS stays off: the lift cannot rise past Z2 (wired)'),
        ('6 Rails dead (HOLD)', 'K-R1, K-R2 rest contacts closed (RD); tap 2 dark within 250 ms', 'rest contacts to node D31, D4; RD on W11 to the card', R('RD open: K-P has no supply;') + ' welded relay: lift locked, also downward'),
        ('7 Train still, CS on', 'RDS on, CSS off; train in place 0.5 s; then CS photorelay on, CSS on', 'CS from node D23 on W11, machine 24 V, 46 mA; optos to node A4, A5', 'RDS on while live, or CSS on while CS off: node FAULT'),
        ('8 GO', 'GO for this order, from R.O.N.A.L.D.', 'J5 text frame; station link not settled', 'no GO: lift stays at S-WAIT, train held'),
        ('9 Cart rises', 'K-P in: RD, CS above Z1 and Z2, guard shut, K-RUN alive', 'K-P chain W11, W40, W108; J7 alive pulses on W62', R('K-P or K-RUN out: motor feed open, brake applies;') + ' pulses lost 0.1 s: K-RUN drops'),
        ('10 Can on the car', 'beam &ldquo;can on train&rdquo; (proposed); as coded: sensor 4 held 300 ms', 'lift board IN4', 'FAULT after 10 s; lift waits for RESET; train held'),
        ('11 Cart below the track', 'Z2, S-WAIT, S1, S2 closed, each seen open after HOLD; opening beam clear', 'W10a, W10b; opening beam W109 to node A6', 'can stuck half way: beam blocked, CS not returned, no RELEASE, train held'),
        ('12 Train leaves', 'DONE; RELEASE as step 4; block and next route free', 'as step 4; route from R.O.N.A.L.D.', 'train held at A'),
        ('13 Dead again, cart down', 'detector and both beams clear 3 s; K-R1, K-R2 at rest; bottom switch; can-on-cart off', 'BD20 W13 to node D32; IN1, IN2', 'can still on the cart: FAULT')]
tab = table(['Step', 'Proven by (contact, relay or sensor)', 'Wire and input', 'If not proven: what stands'], rows, (150, 330, 236, None))
body = s.html() + f'<div style="margin-top:4px">{tab}</div>'
foot = (st('proposed') + ' Coordinator&rsquo;s paper design; the wait below the track and the earlier departure are decided by the host in principle, each subject to a safety check. Until those checks are met the train waits for the bottom switch. '
        'Red: held by wiring, without software. K-R1, K-R2 force-guided relays; K-H the node&rsquo;s hold relay; CS = car at its mark; RD = both rail relays at rest. Barrier arm contacts: see Barrier Arms at the Lifts. '
        'Sources: lift and hatch design (proposed); waiting-with-can design (proposed); order station branch lift program; host decisions of 20 to 25 December.')
finish(__file__, land('Loading Lift: Sequence and Proofs', body, foot=foot))
