import math
from kit import *
def can(s, x, y, r, ghost=0): s.c(x, y, r, '#fff' if ghost else AM, AMD, 1.4, '5 4' if ghost else '')
def dot(s, x, y, c=BL): s.c(x, y, 3.4, c, '#fff', .8)
LEG = '<b>Grey: reported constructed.</b> <b class="bl">Blue: designed on paper, not fitted or tested.</b> '

def page1():
    s = S(476, 562); k = .95; X = lambda m: 190 + k*(m - 248); U = lambda h: 10 + k*(128 - h); B = lambda f: 338 + k*(208 - f)
    a, b = X(248), X(358); y0, y1 = 316, 332; fl = B(0)
    s.r(a, 4, b - a, y0 - 4, BG); s.r(a, y1, b - a, fl - y1, BG)
    s.p(f'M{b:.1f} 4V{y0}M{b:.1f} {y1}V{fl:.1f}M{a:.1f} {U(6):.1f}V{y0}M{a:.1f} {y1}V{B(172):.1f}M{a:.1f} {B(78):.1f}V{fl:.1f}M{a:.1f} 4V{U(98):.1f}', INK, 2.6)
    for y in (y0, y1): s.p(f'M{a-12:.1f} {y}h26l9 -5l12 10l9 -5h18l9 -5l12 10l9 -5h26', GR, 1)
    s.l(40, fl + 1.5, b + 60, fl + 1.5, GR, 3); s.t(40, fl + 16, 'room floor', 12, GR)
    # belt loop behind the cart, pulleys, motor
    cx = X(303); r = 6.37*k
    for q in (-r, r): s.l(cx + q, U(112), cx + q, y0, INK, 1.6, '4 2'); s.l(cx + q, y1, cx + q, B(30), INK, 1.6, '4 2')
    s.c(cx, U(112), r, LG, INK, 1.6)
    s.r(X(253), B(60), k*100, k*60, '#fff', GR, 1.4); s.r(cx - 20, B(51), 40, 40, LG, INK, 1.2, 2, '4 3'); s.c(cx, B(30), r, '#fff', INK, 1.6)
    s.r(X(253), B(74), k*100, k*14, 'url(#ha)', GR, 1)
    # cart: at the bottom, waiting, top
    def cart(y, ghost=0, up=0):
        c = GR if ghost else INK; s.r(X(256), y, 94*k, 4.5, '#fff' if ghost else INK, c, 1, 0, '4 3' if ghost else ''); s.r(X(256) + 94*k - 3, y - 9*k, 3, 9*k, '#fff' if ghost else INK, c, 1)
    cart(U(24), 1); can(s, cx, U(24 + 33), 33*k, 1)
    cart(U(-150)); can(s, cx, U(-150 + 33), 33*k)
    cart(B(92), 1); can(s, cx, B(92 + 33), 33*k, 1)
    # track and car
    t = X(193); s.r(X(150), U(-4), X(236) - X(150), 7, LG, GR, 1)
    for q in (-8.8, 8.8): s.r(t + q*k - 1.5, U(0), 3, 4, RD); s.c(t + q*k, U(5), 4.4, GR, GR)
    s.r(t - 18*k, U(13), 36*k, 5, GR); s.t(t, U(40), 'beer car', 12.5, GR, 600, 'middle'); s.t(t, U(40) + 14, '(end view)', 12, GR, 400, 'middle')
    # heights left
    xh = 98
    for y in (U(0), U(-150), B(92)): s.l(xh - 8, y, a - 4, y, GR, .8, '3 3')
    s.l(xh, U(0), xh, y0, INK, .9); s.l(xh, y1, xh, B(92), INK, .9)
    s.ar(xh, U(-60), xh, U(0) + .5, INK, .9); s.ar(xh, U(-100), xh, U(-150), INK, .9); s.ar(xh, B(150), xh, B(92), INK, .9)
    s.t(4, U(0) + 4, 'top of rail, 0', 12.5, INK, 600); s.t(4, U(0) + 19, '2300 above floor', 12, GR); s.t(4, U(-75) + 4, '150 mm (6 in)', 12.5); s.t(4, U(-150) + 4, 'waiting', 12.5, INK, 600); s.t(4, U(-150) + 19, 'floor at -150', 12, GR)
    s.t(4, y1 + 26, '2058 mm', 12.5); s.t(4, y1 + 41, '(6 ft 9 in)', 12.5); s.t(4, B(92) + 4, 'bottom', 12.5, INK, 600); s.t(4, B(92) + 19, 'floor at -2208', 12, GR)
    s.ar(X(205), B(142), a + 6, B(130), AMD, 1.6); s.t(X(203), B(157), 'can from', 12, AMD, 600, 'end'); s.t(X(203), B(157) + 14, 'the fridge', 12, AMD, 600, 'end')
    # labels right
    L = b + 14
    def lab(y, x2, y2, ls, c=INK): s.lead(L - 3, y - 4, x2, y2, c if c != INK else GR); s.tt(L, y, ls, 12.5, c)
    lab(20, cx + r, U(112), ['Idler pulley', 'height and size not recorded'])
    lab(92, cx + r, U(6), ['GT2 toothed belt, 2 mm pitch', 'loop, joined to the cart; drawn', 'behind the can'])
    lab(164, X(350), U(-70), ['Shaft 190 x 110 mm', 'closed on all sides below the', 'rail; type of cart guide', 'not recorded'])
    lab(254, X(350), U(-150) + 2, ['Cart floor, 94 mm deep', 'lip of 9 mm at the back, shaft', 'wall in front hold the can'])
    lab(372, X(342), B(68), ['Foam foot', '14 mm below the cart today;', '50 mm of travel needed'])
    lab(430, cx + r, B(30), ['Drive pulley, 20 teeth', '40 mm of belt per turn,', 'pitch radius 6.37 mm'])
    lab(488, cx + 20, B(18), ['Stepper motor, direct drive 1:1', 'drawn in the bottom frame,', '60 mm high; place not recorded'])
    s.o = [o for o in s.o]
    # brake detail
    q = S(446, 176); ax = 92; q.r(8, ax - 40, 74, 80, LG, INK, 1.3, 3); q.tt(45, ax - 3, ['motor'], 13, a='middle'); q.r(82, ax - 4, 322, 8, '#fff', INK, 1.3)
    q.r(128, ax - 13, 40, 26, '#fff', INK, 1.4); [q.l(128 + i*5, ax - 13, 128 + i*5, ax + 13, GR, .8) for i in range(1, 8)]
    q.r(124, ax - 19, 4, 38, INK); q.r(168, ax - 19, 4, 38, INK)
    q.ar(148, ax + 15, 148, ax + 44, INK, 2); q.t(155, ax + 32, 'belt pull 7.6 N', 12.5); q.t(140, ax + 58, '7.6 N x 6.37 mm = 0.048 Nm', 12.5, INK, 400, 'middle')
    q.t(148, ax - 26, 'drive pulley', 12.5, INK, 600, 'middle')
    # brake: end plate, disc on the shaft, armature, magnet body with coil and springs
    q.r(262, ax - 44, 9, 88, '#dfe2ff', BL, 1.3); q.r(271, ax - 36, 12, 72, '#fff', BL, 1.6); q.r(271, ax - 9, 12, 18, BL); q.r(283, ax - 44, 9, 88, '#dfe2ff', BL, 1.3)
    q.r(300, ax - 44, 62, 88, '#fff', BL, 1.3); q.r(312, ax - 24, 30, 15, 'url(#ha)', BL, 1); q.r(312, ax + 9, 30, 15, 'url(#ha)', BL, 1)
    for y in (ax - 35, ax + 35): q.p(f'M292 {y}l3 -4l5 8l5 -8l5 8l5 -8l5 8l5 -8l3 4', BL, 1.4)
    q.r(262, ax - 4, 142, 8, '#fff', INK, 1.3)
    q.t(266, 12, 'plate', 12, BL, 400, 'end'); q.lead(262, 14, 266, ax - 42, BL); q.t(274, 26, 'disc', 12, BL, 400, 'end'); q.lead(275, 28, 277, ax - 33, BL); q.t(286, 12, 'armature', 12, BL); q.lead(290, 15, 288, ax - 42, BL)
    q.tt(372, ax - 46, ['Springs', 'push the', 'armature:'], 12.5, BL, hc=BL); q.t(372, ax - 1 - 2, 'held', 12.5, BL, 600)
    q.tt(372, ax + 21, ['Coil, 24 V', 'pulls it back:', 'shaft free'], 12.5, BL, hc=BL)
    q.t(312, ax + 60, 'power-off brake', 12.5, BL, 600, 'middle'); q.t(312, ax + 75, 'principle; model not selected', 12, BL, 400, 'middle')
    drive = table(None, [
        ('Moving load', '355 mL can 0.372 kg + cart 0.4 kg (allowance, not weighed) = 7.6 N (1.7 lbf)'),
        ('Travel', '1 turn = 40 mm; 200 full steps x 16 per turn = 80 pulses per mm'),
        ('Fast', '150 mm/s (6 in/s) = 225 rpm = 12 000 pulses per second; lifting power 1.1 W'),
        ('Speeding up', '250 mm/s²: 0.6 s and 45 mm to full speed; adds only 0.2 N to the belt pull'),
        ('Slowing down', 'last 100 mm (4 in) at 25 mm/s: 20 ms of delay then cost 0.5 mm'),
        ('Driver', 'TMC2209, 24 V, 1.2 A or less per phase; setting still open'),
        ('Motor', 'two-phase stepper; its torque at 225 rpm is not known yet')], (84, None))
    hold = table(['Load on the brake', 'Belt pull', 'Torque', '0.5 Nm holds'], [
        ('355 mL can, cart 0.4 kg', '7.6 N', '0.048 Nm', '10 times'), ('473 mL can, cart 0.4 kg', '8.8 N', '0.056 Nm', '9 times'), ('473 mL can, cart 1.0 kg', '14.7 N', '0.094 Nm', '5 times'),
        ('Motor alone, no current', '', '0.01 to 0.02 Nm*', 'does not hold')], (170, None, None, None), (1, 2, 3))
    body = f'''<div class="row" style="gap:22px"><div>{s.html()}</div><div style="flex:1;min-width:0">
<h2>The drive shaft, seen from the side <span>(principle; order on the shaft proposed)</span></h2>{q.html()}{drive}
<h2 style="margin-top:9px" class="bl">Brake: at least 0.5 Nm on the shaft, 0.5 A or less to release</h2>{hold}
<div style="margin-top:7px">{ul(['<b>Stopping distance</b> = speed x delay of the brake: 150 mm/s x 0.1 s = 15 mm rising; going down 20 to 60 mm, because the cart falls until the disc grips. After that 79 N at the belt stop it.',
 '<b>Not held by the brake:</b> a broken belt or a loose pulley. The cart then falls 2.06 m: 16 J, 6.4 m/s. Stopping in 14 mm means 150 times gravity, in 50 mm 40 times.',
 '<b>Today no brake is fitted.</b> The present program holds the cart with motor current all the time, 3 to 8 W of heat*, and a power cut drops the can.'])}</div></div></div>'''
    return page('How Is the Cart Driven, Stopped and Held?', 'A stepper motor turns a toothed belt: 40 mm of lift per turn. As designed, springs clamp the same shaft whenever the current is off, so that no can hangs on the motor.', body,
        LEG + 'Heights and shaft to scale, middle left out; the rest schematic. Sizes from the lift program and the design files; forces and times calculated, none measured. * Estimate.')

def page2():
    k = 3.05; W, H = 960, 402; s = S(W, H); X = lambda m: 498 + k*m; Z = lambda z: 364 - k*z; R = 33.1
    t = math.radians(8); sn, cs = math.sin(t), math.cos(t)
    # outline of the train, car, track
    s.r(X(-22.5), Z(80), 45*k, 80*k, '#fff', RD, 1, 0, '5 4'); s.t(X(0), Z(83), 'space kept free for trains, 45 x 80 mm', 12, RD, 400, 'middle')
    s.r(X(-14.8), Z(-2.5), 29.6*k, 1.5*k, LG, GR, 1); s.l(X(-160), Z(-4), X(72), Z(-4), GR, 1.4)
    for q in (-1, 1):
        s.r(X(q*8.75) - 1.4*k/2, Z(0), 1.4*k, 2.5*k, INK); s.r(X(q*8.4) - 1.4*k, Z(10), 2.8*k, 10*k, '#b9bbc0', GR, 1)
        s.r(X(q*15.2) - .5*k, Z(16.5), k, 3.5*k, GR)
    s.r(X(-18), Z(13), 36*k, 3*k, LG, INK, 1.2); arc = lambda x: 14 + R + .2 - math.sqrt((R + .2)**2 - x*x)
    for q in (-1, 1): s.p('M' + 'L'.join(f'{X(q*x):.1f} {Z(z):.1f}' for x, z in [(7, 13), (14.3, 13)] + [(14.3 - i*.73, arc(14.3 - i*.73)) for i in range(11)]) + 'z', INK, 1, INK)
    # ramp, shaft wall, floor
    tz, tr = 19.0, math.tan(t)
    s.p(f'M{X(-21.5):.1f} {Z(-4):.1f}V{Z(tz):.1f}L{X(-54.8):.1f} {Z(tz+33.3*tr):.1f}V{Z(-4):.1f}z', INK, 1.4, LG)
    s.r(X(-59), Z(8), 3.6*k, 12*k, INK); s.t(X(-61), Z(1), 'shaft wall ends', 12, INK, 400, 'end')
    hx, hz = -59.6, 20.31; F = lambda u, v: (X(hx - u*cs - v*-sn*-1*-1) if 0 else X(hx - u*cs + v*sn), Z(hz + u*sn + v*cs))
    P = lambda pts: 'M' + 'L'.join('%.1f %.1f' % F(*p) for p in pts) + 'z'
    s.p(f'M{X(-59.6):.1f} {Z(24.3):.1f}H{X(-156.6):.1f}M{X(-59.6):.1f} {Z(20.3):.1f}H{X(-156.6):.1f}V{Z(33.3):.1f}h{3*k:.1f}V{Z(24.3):.1f}', GR, 1, dash='4 3')
    s.p(P([(0, 0), (97, 0), (97, 13), (94, 13), (94, 4), (0, 4)]), INK, 1.4, '#c9cbd0'); s.c(X(hx), Z(hz), 4*k, '#c9cbd0', INK, 1.4); s.c(X(hx), Z(hz), 1.6, INK)
    # can positions
    c0 = F(59.9, 4 + R); s.c(*c0, R*k, AM, AMD, 1.6); s.c(*c0, 2, AMD)
    x1 = -38.0; zc = tz + (-21.5 - x1)*tr + R*cs; c1 = (X(x1 + R*sn), Z(zc)); s.c(*c1, R*k, 'none', AMD, 1.3, '6 5'); s.c(*c1, 2, AMD)
    c2 = (X(0), Z(47.1)); s.c(*c2, R*k, AM, AMD, 1.6); s.c(*c2, 2, AMD)
    s.p(f'M{c0[0]:.1f} {c0[1]:.1f}L{c1[0]:.1f} {c1[1]:.1f}Q{X(-12):.1f} {Z(53.5):.1f} {X(-1):.1f} {Z(48.2):.1f}', AMD, 1.5, ex=''); s.t(c0[0], c0[1] + 17, 'can Ø 66.2 mm', 12.5, INK, 600, 'middle', 0); s.t(c2[0], c2[1] + 18, 'can seated', 12.5, INK, 600, 'middle', 0)
    s.ar(c0[0], c0[1] - 6, c0[0] + 42, c0[1] - 1, INK, 1.8); s.t(c0[0] + 2, c0[1] - 14, '0.51 N down the slope', 12.5, INK, 400, 'middle', 0)
    # foam stop
    s.p(f'M{X(37.5):.1f} {Z(56):.1f}H{X(43.5):.1f}V{Z(-1):.1f}H{X(67):.1f}V{Z(-4):.1f}H{X(37.5):.1f}z', INK, 1.3, LG); s.r(X(36), Z(56), 1.5*k, 22*k, 'url(#ha)', INK, 1)
    # beam
    s.c(X(-44), Z(50), 6.5, '#fff', RD, 2.2); s.c(X(-44), Z(50), 2, RD, RD)
    # dims
    s.l(X(0), Z(47.1), X(0), Z(-10), GR, .8, '8 3 2 3'); s.l(X(-21.5), Z(-4), X(-21.5), Z(-10.6), GR, .8); s.dim(X(-21.5), Z(-9), X(0), Z(-9), '21.5', ty=Z(-9) - 3)
    s.l(X(-54.8), Z(-4), X(-54.8), Z(-10.6), GR, .8); s.dim(X(-54.8), Z(-9), X(-21.5), Z(-9), 'ramp 33.3, fixed', ty=Z(-9) - 3)
    s.l(X(36), Z(34), X(36), Z(-10.6), GR, .8); s.dim(X(0), Z(-9), X(36), Z(-9), '36', ty=Z(-9) - 3)
    s.dim(X(-126), Z(0), X(-126), Z(24.3), '+24.3', tx=X(-127.5), ty=Z(7), a='end'); s.t(X(-160), Z(0) - 3, 'top of rail, 0', 12, GR)
    s.l(X(-160), Z(0), X(-104), Z(0), GR, .8, '3 3')
    a1 = F(97, 0); s.dim(X(-156.8), Z(20.3), X(-156.8), a1[1], '13', tx=X(-158.6), ty=Z(26), a='end')
    # labels
    s.tt(0, 14, ['1  Floor tips by 8°', 'Front edge level with the ramp,', 'back edge 13 mm higher', '(94 mm x sin 8°)'], 12.5)
    s.lead(22, 62, *F(95.5, 12)); s.tt(X(-94), 14, ['2  Can rolls', '60 mm on the floor,', '33 mm on the ramp,', '0.42 m/s at the lip'], 12.5)
    s.tt(X(-44) - 84, 78, ['Beam “opening empty”'], 12.5, RD, hc=RD) if 0 else None
    s.tt(726, 104, ['4  Foam stop', '1.5 mm foam, 2.9 mm from the', 'seated can; its own stand, so the', 'push does not reach the car'], 12.5); s.lead(723, 100, X(37), Z(54))
    s.tt(726, 192, ['3  Can drops 5 mm', 'from the lip into two printed', 'strips, 100 mm long, inside the', 'side rails of the car; it rests', '1 mm above the deck'], 12.5); s.lead(723, 188, X(12.5), Z(15.5))
    s.tt(726, 292, ['Lip of the ramp, +19.0', '2 mm or more above the highest', 'car edge, else a can can rest', 'between lip and car'], 12.5); s.lead(723, 288, X(-21.5), Z(19))
    s.tt(726, 24, ['Beam “opening empty”, seen end on', '44 mm ±4 from the track centre, 50 mm ±10', 'above the rail, posts 70 mm to each side'], 12.5, INK, hc=RD); s.p(f'M723 28H{X(-44):.1f}V{Z(50)-8:.1f}', RD, .9)
    steps = table(['', 'What happens', 'What makes it happen', 'Time', 'What proves it'], [
        ('1', 'Floor tips towards the track', 'A mechanical stop at the top (its shape is not recorded): the cart rises on, the front edge cannot. 13 mm at 25 mm/s. Angle to be chosen by test: 5, 8 or 12°', '0.5 s', 'top switch; motor stops'),
        ('2', 'Can rolls off the cart and down the ramp', 'Its own weight: 0.372 kg x 9.81 x sin 8° = 0.51 N. A steeper floor gains nothing: the can has left it after 0.56 s, before 12° is reached', '0.7 s from the start of the tip', 'beam “opening empty” dark, then clear again'),
        ('3, 4', 'Can lands between strips and foam', 'It arrives with 0.04 J, the 5 mm drop adds 0.02 J. The foam takes the push; the strips bring the can back to the centre. Without the foam the car tipped over in every simulated run', 'not known yet', 'beam “can on train” blocked without a break for 0.3 s')], (30, 172, None, 108, 176))
    body = s.html() + f'<div style="margin-top:4px">{steps}</div><div class="row" style="margin-top:7px"><div style="flex:1">' + ul([
        '<b>The plan allows 8 s for all of this;</b> the roll itself is calculated at 0.7 s without rolling resistance. The rest covers settling and the sensor, to be timed with full cans.',
        '<b>Two beams are needed.</b> “Can on train” crosses track and opening, so a can stuck half way also blocks it. Only “train beam blocked and opening clear” means: can on the car.']) + '</div><div style="flex:1">' + ul([
        '<b>Beam at 44 mm:</b> there it sees every can that could touch a train, 4 to 12 mm clear of a can on the car. A cut cable or dead lamp reads “blocked”: the train is held.',
        '<b>Still to be settled in the scale drawing:</b> the lip stands 1 mm inside the space for trains (21.5 against 22.5 mm); the foam stop may touch trains on a second track at 61 mm.']) + '</div></div>'
    return page('How Does the Can Get from the Cart onto the Car?', 'By gravity. The cart floor tips by 8°, the can rolls down a short ramp, and a foam stop and two strips on the car catch it. No motor touches the can.', body,
        'Section across the track, to scale, sizes in mm. Ramp, floor, strips and foam as in the bench test design (no test result recorded); times and speeds calculated from them.')
