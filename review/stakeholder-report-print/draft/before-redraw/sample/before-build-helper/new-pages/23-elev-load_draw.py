"""Draws 23-elev-load.html, five pages on the loading lift.   Run: python -I 23-elev-load_draw.py
Sizes in mm: roll-off floor, ramp, can and car from make_unloading_test.py (PR 189); track 193 and lift face 248 from the wall from issue 173.
Waiting place, stop switches, seconds, limits, light beam: lift-design/waiting-with-can.md (sections 2, 3, 4.1, 7, 10, 10.1, 12.3, 19). Fridge, motor and switch sizes are schematic."""
import math, os, runpy
K = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'page_kit.py')); Page, write = K['Page'], K['write']
INK, GR, LG, BG, BL, RD, GN, BEER = (K[k] for k in ('INK', 'GR', 'LG', 'BG', 'BL', 'RD', 'GN', 'BEER')); LGN = '#e5f3e8'
def can(p, x, y, r, ghost=0, txt=''):
    p.c(x, y, r, '#fef4e2' if ghost else BEER, '#b9770a' if ghost else '#9a6206', 1.8, '6 5' if ghost else '')
    if txt: p.t(x, y + 6, txt, 17, INK, 600, 'middle')
def car(p, tx, U, k, red=1):
    c = RD if red else INK
    for s in (-1, 1): p.r(tx + s*8.8*k - 2, U(0), 4, 5, c); p.c(tx + s*8.8*k, U(5), 4.6*k, GR, GR, 0)
    p.r(tx - 18*k, U(14), 36*k, 6*k, GR)

# ---- page 1: what it is
p = Page('LOADING LIFT AT A (ELEV-LOAD-01)', ['Raises one can from the fridge to the beer train, approximately 2.2 m (7 ft 3 in).'],
         ['One cart, shown in its three positions. The lift is reported constructed by its designer.', 'The brake, the waiting place and the train interlock are on paper, not fitted or tested.'])
k = 1.1; X = lambda m: 30 + k*m; RL, FL = 210, 640; U = lambda m: RL - k*m; B = lambda m: FL - k*m; S0, S1 = X(248), X(358); cx = (S0 + S1)/2
b0, b1 = 408, 428
p.r(S0, 98, S1 - S0, b0 - 98, BG); p.r(S0, b1, S1 - S0, FL - b1, BG)
p.p(f'M{X(0):.1f} 98V{b0}M{X(0):.1f} {b1}V{FL}', GR, 5); p.p(f'M{X(0)-2.5:.1f} {FL+2}H{S1+2:.1f}', GR, 4)
p.p(f'M{S1:.1f} 98V{b0}M{S0:.1f} {U(6):.1f}V{b0}M{S1:.1f} {b1}V{FL}M{S0:.1f} {b1}V{B(172):.1f}M{S0:.1f} {B(78):.1f}V{FL}', GR, 3)
for y in (b0, b1): p.p(f'M{S0-16:.1f} {y}l24 -6l16 12l24 -12l16 12l24 -12l16 12l30 -6', GR, 1.3)
p.r(X(2), U(-5), X(236) - X(2), 10, LG, GR, 1.2); tx = X(193); car(p, tx, U, k); can(p, tx, U(47), 33*k, 0, 'can')
hx, hz, a, r = X(252.6), U(22.3), math.radians(8), 94*k
p.p(f'M{X(214.5):.1f} {U(19):.1f}L{S0:.1f} {U(23.7):.1f}V{U(8):.1f}z', GR, 1.2, LG); p.p(f'M{hx:.1f} {hz:.1f}L{hx+r*math.cos(a):.1f} {hz-r*math.sin(a):.1f}', INK, 5)
gx, gz = hx + r*.52*math.cos(a) - 35.5*k*math.sin(a), hz - r*.52*math.sin(a) - 35.5*k*math.cos(a); can(p, gx, gz, 33*k, 1)
p.arrow(f'M{gx-8:.1f} {gz-10:.1f}Q{(gx+tx)/2:.1f} {gz-26:.1f} {tx+24:.1f} {U(47)-14:.1f}')
def cart(z): p.r(S0 + 5, z, S1 - S0 - 10, 6, INK)
cart(U(-150)); can(p, cx, U(-117) - 1, 33*k, 0, 'can')
cart(B(92)); can(p, cx, B(125) - 1, 33*k, 0, 'can')
p.r(S0 + 12, B(58), 60, 46, LG, GR, 1.3, 3); p.t(S0 + 42, B(58) + 29, 'motor', 17, a='middle')
p.p(f'M{X(6):.1f} {b1}H{X(238):.1f}V{B(172):.1f}M{X(238):.1f} {B(100):.1f}V{FL}M{X(238):.1f} {B(100):.1f}L{S0+7:.1f} {B(95):.1f}', GR, 1.8)
p.t(X(118), B(45), 'fridge', 19, GR, 600, 'middle'); can(p, X(170), B(142), 33*k, 1); p.arrow(f'M{X(207):.1f} {B(137):.1f}L{S0+16:.1f} {B(131):.1f}')
p.t(X(12), U(20), 'beer car,', 19, GR, 600); p.t(X(12), U(20) + 21, 'end view', 17, GR)
p.arrow(f'M{cx:.1f} {U(-72):.1f}V{U(-5):.1f}', 5)
def step(y, n, h, sub, c=INK): p.num(500, y - 6, n, 17); p.lab(532, y, h, sub, c, z=20)
step(142, 3, 'Train in place: the can rolls onto the car', ['The track is switched off, the cart rises the last', '175 mm (7 in) and its floor tips.'])
step(338, 2, 'The can waits just below the track', ['Up to 10 min. A brake holds the cart', 'without power.'])
step(528, 1, 'The fridge rolls one can onto the cart', ['A sensor confirms the can, then the cart rises', 'in a closed shaft.'])
p.num(X(222), B(172), 1); p.num(S0 - 26, U(-117), 2); p.num(X(140), U(82), 3)
P1 = p

# ---- page 2: the waiting place
p = Page('WHERE DOES THE CAN WAIT FOR THE TRAIN?', ['Just below the track, so that the train does not have to wait for the lift.'],
         ['Decided: the can may wait here. The switches and the brake (green) are on paper, not fitted or tested. Heights are calculated.'])
k = 2.0; X = lambda m: 330 + k*(m - 248); RL = 300; U = lambda m: RL - k*m; S0, S1 = X(248), X(358); cx = (S0 + S1)/2
p.r(S0, 108, S1 - S0, 532, BG); p.p(f'M{S1} 108V640M{S0} {RL-10}V640', GR, 4)
p.r(X(100), U(-5), X(243) - X(100), 14, LG, GR, 1.3); tx = X(193); car(p, tx, U, k, 0); p.r(tx - 17*k, U(72), 34*k, 58*k, LG, GR, 2, 6); p.t(tx, U(43), 'train', 19, INK, 600, 'middle')
p.lab(X(100), U(-5) + 44, 'Trains can pass', ['at any time while', 'the can waits'])
p.r(S0 + 8, U(-150), S1 - S0 - 16, 11, INK); can(p, cx, U(-117), 33*k, 0); p.t(cx, U(-117) + 7, 'can waits', 20, INK, 600, 'middle')
p.p(f'M{S0} {RL}H{S1+24}', GR, 1.5, dash='7 5'); p.t(S1 + 32, RL + 6, 'top of the rail', 17, GR)
p.p(f'M{S0+36} {RL+7}V{U(-84)-7:.1f}', BL, 3, ex='marker-start="url(#ab)" marker-end="url(#ab)"'); p.t(S0 + 50, 380, '84 mm (3.3 in)', 20, BL, 600); p.t(S0 + 50, 403, 'free, worst case', 17, BL); p.t(S0 + 50, 424, '59 mm (2.3 in)', 17, BL)
for z in (-100, -150): p.r(S1 - 11, U(z) - 9, 22, 22, LGN, GN, 2.2, 3)
p.lab(S1 + 32, U(-100) - 14, 'Stop switches', ['Cut the motor here, unless the track is off', 'and the beer car is reported in place'], GN)
p.lab(S1 + 32, U(-150) + 16, 'Waiting switch', ['The track can be switched on only with the', 'cart here or at the bottom'], GN)
p.lab(X(100), U(-150) - 18, 'Brake', ['Holds the cart with the', 'motor off, without power'], GN)
P2 = p

# ---- page 3: one cycle with its seconds
p = Page('WHAT TAKES THE TIME AT A?', ['20 s: the train leaves as soon as the empty cart is back below the track.', 'For planning: 23 s, with 3 s of reserve. The simulations assume 30 s.'],
         ['Calculated from the speeds of the lift program and assumed allowances, not measured. The largest item, the can', 'rolling onto the car, is an assumption of 8 s. Before the can was allowed to wait: 47 s.'])
c1, c2 = 690, 900
p.t(c1, 150, 'Cart returns', 18, INK, 600, 'end'); p.t(c1, 172, 'to the bottom', 18, INK, 600, 'end'); p.t(c1, 195, 'without the new beam', 17, GR, 400, 'end')
p.r(c2 - 160, 124, 180, 388, '#eef0ff', rx=6); p.t(c2, 150, 'Cart returns to', 18, BL, 600, 'end'); p.t(c2, 172, 'waiting place', 18, BL, 600, 'end'); p.t(c2, 195, 'decided', 17, GN, 600, 'end')
y = 240
for i, (h, s1, s2) in enumerate((('Car in place, track switched off', 2, 2), ('Cart rises from the waiting place', 4, 4), ('Can rolls onto the car', 9, 9), ('Cart goes down, checks, track on again', 19, 5))):
    p.p(f'M0 {y-30}H920', LG, 1.3); p.num(15, y - 6, i + 1); p.t(44, y, h, 20); p.t(c1, y, f'{s1} s', 20, INK, 400, 'end'); p.t(c2, y, f'{s2} s', 20, INK, 400, 'end'); y += 58
p.p(f'M0 {y-30}H920', INK, 2); p.t(44, y + 12, 'Train leaves after', 22, INK, 600); p.t(c1, y + 14, '34 s', 30, INK, 600, 'end'); p.t(c2, y + 14, '20 s', 30, BL, 600, 'end')
for y, l in ((566, ('**The shorter way needs** one more light beam, which proves that no can is left in the opening of the', 'shaft (next page). Until it is fitted and tested, the train waits for the cart at the bottom.')), (620, ('**If the train already stands at A** when the beer is ordered, the fridge and the full lift travel add time:', 'approximately 44 s from the order.'))):
    p.c(5, y - 6, 4, BL, BL, 0)
    for i, u in enumerate(l): p.t(20, y + i*23, u, 18)
P3 = p

# ---- page 4: proofs before the departure
p = Page('WHAT PROVES THE TRACK CLEAR BEFORE THE TRAIN LEAVES?', ['Two switches prove that the cart is down. Two light beams prove that the can is on the car.'],
         ['Decided: the train may leave early. The second safety check passed on paper, with conditions. Not fitted or tested.', 'Beam position calculated from the ramp and can sizes of the unloading test.'])
k = 2.0; X = lambda m: 250 + k*(m - 193); RL = 312; U = lambda m: RL - k*m; S0, S1 = X(248), X(358); cx = (S0 + S1)/2; tx = X(193)
p.r(S0, 100, S1 - S0, 550, BG); p.p(f'M{S1} 100V650M{S0} {RL+2}V650', GR, 4)
p.r(X(120), U(-5), X(243) - X(120), 14, LG, GR, 1.3); car(p, tx, U, k); can(p, tx, U(47), 33*k, 0, 'can')
p.p(f'M{X(214.5):.1f} {U(19):.1f}L{S0:.1f} {U(23.7):.1f}V{U(8):.1f}L{X(214.5):.1f} {U(8):.1f}z', GR, 1.3, LG); p.t(X(222), U(-5) + 34, 'ramp', 17, GR, a='middle')
can(p, X(252), U(24 + 33), 33*k, 1); p.c(X(237), U(50), 7, RD, '#fff', 2)
p.r(S0 + 8, U(-150), S1 - S0 - 16, 11, INK); p.t(cx, U(-150) - 12, 'empty cart', 18, INK, 600, 'middle')
for z in (-110, -150): p.r(S1 - 11, U(z) - 9, 22, 22, LGN, GN, 2.2, 3)
p.t(40, 142, 'New light beam,', 18, RD, 600); p.t(40, 164, 'seen end on', 17); p.lead(170, 137, X(237) - 6, U(50) - 5, RD)
p.t(X(290), 190, 'can stuck', 17, '#9a6206', 600); p.t(X(290), 211, 'half way', 17, '#9a6206', 600); p.t(X(120), U(-110) + 6, 'Two switches', 18, GN, 600); p.t(X(120), U(-110) + 28, 'prove the cart is down', 17)
for i, (h, sub) in enumerate((('The cart is below the track', ['Two separate switches, two relays.', 'The track stays off if either is missing.']), ('The cart cannot rise again', ['While the track is on, the lift motor has', 'no power, by wiring.']),
        ('No can is left in the opening', ['The new beam must be blocked by the can', 'as it rolls past, and then be clear again.']), ('The can is on the car', ['A second beam across the track sees it.'])), 1):
    y = 128 + (i - 1)*104; p.num(640, y - 6, i); p.lab(666, y, h, sub, z=19)
p.p('M625 520H1000', LG, 1.5)
p.lab(666, 552, 'If one proof is missing', ['The train is held, an operator is called.', 'The same if the beam is dirty, bent or', 'its cable is cut.'], RD)
P4 = p

# ---- page 5: what stops it, what is open
p = Page('WHAT STOPS THE LIFT, AND WHAT IS STILL OPEN?', ['As designed, a brake holds the can without power. A hand in the upper opening is not protected yet.'],
         ['The protection is on paper. The motor stays off until the emergency stop is constructed and tested,', 'and no can waits before the brake is fitted and tested.'])
y = p.points(0, 118, 'Stopped by Switches and Wiring', [('Track switched on', 'motor has no power, the cart cannot rise'), ('Power failure or emergency stop', 'motor off, the brake holds the can'), ('Lower guard open', 'motor off')], dy=60)
p.points(0, y + 14, 'Stopped by a Program Only', [('Wrong car, or car not in place', 'the cart stays below the track'), ('Can not seen on the car', 'nothing moves, an operator is called'), ('Can has waited 10 min', 'the cart takes it down')], dy=60)
p.points(520, 118, 'Still Open', [('Hand in the upper opening: not solved', 'a fixed hood is recommended'), ('Brake: not selected, not fitted', 'today a power loss drops the can'), ('Second track beside the lift', 'may touch the foam stop of the can'), ('Can that falls between cart and car', 'catch not designed'), ('Ramp between cart and car', 'height to be set so that no can stops on it'), ('Real times and rail height', 'to be measured')], RD, dy=68)
write('23-elev-load.html', [P1, P2, P3, P4, p])
