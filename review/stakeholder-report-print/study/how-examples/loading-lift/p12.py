"""Pages 1 to 3: drive, brake, can."""
import math
from kit import *
def can(s, x, y, r, ghost=0): s.c(x, y, r, '#fff' if ghost else AM, AMD, 1.4, '5 4' if ghost else '')
LEG = '<b>Grey: reported constructed.</b> <b class="bl">Blue: designed on paper, not fitted or tested.</b> '

def page1():
    s = S(476, 566); k = .95; X = lambda m: 160 + k*(m - 248); U = lambda h: 10 + k*(128 - h); B = lambda f: 342 + k*(208 - f)
    a, b = X(248), X(358); y0, y1 = 316, 332; fl = B(0)
    s.r(a, 4, b - a, y0 - 4, BG); s.r(a, y1, b - a, fl - y1, BG)
    s.p(f'M{b:.1f} 4V{y0}M{b:.1f} {y1}V{fl:.1f}M{a:.1f} {U(6):.1f}V{y0}M{a:.1f} {y1}V{B(172):.1f}M{a:.1f} {B(78):.1f}V{fl:.1f}M{a:.1f} 4V{U(98):.1f}', INK, 2.6)
    for y in (y0, y1): s.p(f'M{a-12:.1f} {y}h26l9 -5l12 10l9 -5h18l9 -5l12 10l9 -5h26', GR, 1)
    s.l(40, fl + 1.5, b + 40, fl + 1.5, GR, 3); s.t(4, fl + 17, 'room floor', 12, GR)
    cx = X(303); r = 6.37*k
    for q in (-r, r): s.l(cx + q, U(112), cx + q, y0, INK, 1.6, '4 2'); s.l(cx + q, y1, cx + q, B(30), INK, 1.6, '4 2')
    s.c(cx, U(112), r, LG, INK, 1.6)
    s.r(X(253), B(60), k*100, k*60, '#fff', GR, 1.4); s.r(cx - 20, B(51), 40, 40, LG, INK, 1.2, 2, '4 3'); s.c(cx, B(30), r, '#fff', INK, 1.6)
    s.r(X(253), B(74), k*100, k*14, 'url(#ha)', GR, 1)
    def cart(y, ghost=0):
        c = GR if ghost else INK; s.r(X(256), y, 94*k, 4.5, '#fff' if ghost else INK, c, 1, 0, '4 3' if ghost else ''); s.r(X(256) + 94*k - 3, y - 9*k, 3, 9*k, '#fff' if ghost else INK, c, 1)
    cart(U(24), 1); can(s, cx, U(24 + 33), 33*k, 1); s.t(cx, U(57) + 4, 'hand-over', 12, GR, 400, 'middle')
    cart(U(-150)); can(s, cx, U(-150 + 33), 33*k); cart(B(92), 1); can(s, cx, B(92 + 33), 33*k, 1)
    t = X(193); s.r(X(160), U(-4), X(236) - X(160), 7, LG, GR, 1)
    for q in (-8.8, 8.8): s.r(t + q*k - 1.5, U(0), 3, 4, RD); s.c(t + q*k, U(5), 4.4, GR, GR)
    s.r(t - 18*k, U(13), 36*k, 5, GR); s.t(t, U(55), 'beer car', 12.5, GR, 600, 'middle'); s.t(t, U(55) + 14, '(end view)', 12, GR, 400, 'middle')
    xh = 78
    for y in (U(24), U(0), U(-150), B(92)): s.l(xh - 6, y, a - 4, y, GR, .8, '3 3')
    s.l(xh, U(0), xh, y0, INK, .9); s.l(xh, y1, xh, B(92), INK, .9)
    s.ar(xh, U(-60), xh, U(0) + .5, INK, .9); s.ar(xh, U(-100), xh, U(-150), INK, .9); s.ar(xh, B(150), xh, B(92), INK, .9)
    s.t(4, U(24) - 1, 'top, +24', 12.5, INK, 600); s.t(4, U(0) + 5, 'rail, 0', 12.5, RD, 600); s.t(4, U(0) + 20, '2300 above', 12, GR); s.t(4, U(0) + 34, 'room floor', 12, GR)
    s.t(4, U(-85), '150 mm', 12.5); s.t(4, U(-85) + 15, '(6 in)', 12.5); s.t(4, U(-150) + 4, 'waiting', 12.5, INK, 600); s.t(4, U(-150) + 19, 'floor at -150', 12, GR)
    s.t(4, y1 + 26, '2058 mm', 12.5); s.t(4, y1 + 41, '(6 ft 9 in)', 12.5); s.t(4, B(92) + 4, 'bottom', 12.5, INK, 600); s.t(4, B(92) + 19, 'floor at -2208', 12, GR)
    s.ar(X(205), B(146), a + 6, B(130), AMD, 1.6); s.t(X(205), B(163), 'can from', 12, AMD, 600, 'end'); s.t(X(205), B(163) + 14, 'the fridge', 12, AMD, 600, 'end')
    L = b + 14
    def lab(y, x2, y2, ls): s.lead(L - 3, y - 4, x2, y2); s.tt(L, y, ls, 12.5)
    lab(20, cx + r, U(112), ['Idler pulley', 'height and size not recorded'])
    lab(100, cx + r, U(8), ['GT2 toothed belt, 2 mm pitch', 'closed loop, one side joined', 'to the cart; width and fixing', 'not recorded'])
    lab(182, X(352), U(-60), ['Shaft 190 x 110 mm', 'closed on all sides below the rail;', 'type of cart guide not recorded'])
    lab(262, X(350), U(-150) + 2, ['Cart floor, 94 mm deep', 'lip of 9 mm at the back and the', 'shaft wall in front hold the can'])
    lab(424, cx + 33*k, B(125), ['Can, 355 mL, Ø 66 mm', '0.372 kg (estimate), lies across'])
    lab(464, X(342), B(67), ['Foam foot', '14 mm gap below the cart today'])
    lab(504, cx + r, B(30), ['Drive pulley, 20 teeth x 2 mm', '40 mm of belt per turn, radius 6.37'])
    lab(544, cx + 20, B(14), ['Stepper motor, 1:1 on the shaft', 'place in the bottom frame assumed'])
    # signal and force path
    q = S(470, 118); w = 82; xs = [0, 97, 194, 291, 388]
    for x, n, d in zip(xs, ('Control board', 'Stepper driver', 'Motor', 'Pulley', 'Cart and can'), (['ESP32-S3', 'step, direction', 'and enable'], ['TMC2209, 24 V', '16 microsteps', 'per full step'], ['two phases', '200 full steps', 'per turn'], ['20 teeth', 'radius', '6.37 mm'], ['0.772 kg', '(cart 0.4 kg is', 'an allowance)'])):
        q.r(x, 4, w, 68, BG, GR, 1.2, 3); q.t(x + w/2, 20, n, 12.5, INK, 600, 'middle', 0); q.tt(x + w/2, 36, d, 12, INK, 'middle', 13.5, 0)
    for x in xs[:4]: q.ar(x + w, 38, x + 97, 38, INK, 1.8)
    for x, d in zip((89.5, 186.5, 283.5, 380.5), (['12 000', 'pulses/s'], ['1.2 A or less', 'per phase'], ['225 rpm', '0.050 Nm'], ['150 mm/s', '7.8 N'])): q.l(x, 46, x, 84, GR, .8); q.tt(x, 97, d, 12.5, INK, 'middle', 14, 1)
    q.t(0, 97, 'at full', 12, GR); q.t(0, 111, 'speed:', 12, GR)
    # speed over time, bottom to waiting place
    v = S(470, 134); T = lambda t: 34 + 25.2*t; Y = lambda m: 98 - .5*m
    for m, l in ((0, '0'), (25, '25'), (150, '150')): v.l(34, Y(m), T(16.6), Y(m), LG, .8); v.t(29, Y(m) + 4, l, 12, GR, 400, 'end')
    v.t(0, 11, 'mm/s', 12, GR); v.p(f'M{T(0)} {Y(5)}L{T(.58):.1f} {Y(150)}H{T(13.33):.1f}L{T(13.83):.1f} {Y(25)}H{T(16.08):.1f}V{Y(0)}', INK, 2.4)
    for t0 in (.58, 13.33, 13.83, 16.08): v.l(T(t0), Y(0), T(t0), 105, GR, .9)
    for t0, l, an in ((0, '0', 'middle'), (.58, '0.6 s', 'start'), (13.33, '13.3', 'end'), (13.83, '13.8', 'start'), (16.08, '16.1 s', 'middle')): v.t(T(t0), 116, l, 12, GR, 400, an)
    v.t(T(1.0), 62, 'speeding up at 250 mm/s²:', 12.5); v.t(T(1.0), 77, '45 mm', 12.5, INK, 600); v.t(T(9.3), 62, 'steady:', 12.5, INK, 400, 'middle'); v.t(T(9.3), 77, '1913 mm', 12.5, INK, 600, 'middle')
    v.t(T(14.05), 36, 'slowing: 44 mm', 12); v.t(T(14.05), 51, 'then 56 mm', 12); v.t(T(14.05), 66, 'at 25 mm/s', 12); v.t(T(6.7), 130, 'time from the bottom to the waiting place', 12, GR, 400, 'middle')
    tq = table(['Torque on the shaft = force x 6.37 mm', '355 mL can,<br>cart 0.4 kg', '473 mL can,<br>cart 1.0 kg'], [
        ('Lifting the weight', '7.6 N: 0.048 Nm', '14.7 N: 0.094 Nm'), ('Speeding up at 250 mm/s²', '0.2 N: 0.001 Nm', '0.4 N: 0.002 Nm'),
        ('<b>Motor needs at 225 rpm, without friction</b>', '<b>0.050 Nm</b>', '<b>0.096 Nm</b>'), ('Friction of the guide, not measured', 'plus 0.0064 Nm per newton', ''), ('Motor gives at 225 rpm', 'not known: type not recorded', '')], (None, 116, 116))
    tq = tq.replace('<td class="">plus 0.0064 Nm per newton</td><td class=""></td>', '<td colspan="2">adds 0.0064 Nm for each newton</td>').replace('<td class="">not known: type not recorded</td><td class=""></td>', '<td colspan="2" class="rd">not known yet: motor type not recorded</td>')
    body = f'''<div class="row" style="gap:14px"><div>{s.html()}</div><div style="flex:1;min-width:0">
<h2>From the pulse to the belt <span>(present parts and program)</span></h2>{q.html()}
<h2 style="margin-top:7px">Speed on the way up</h2>{v.html()}
<div style="margin-top:4px">{tq}</div>
<div style="margin-top:7px">{ul(['<b>Height is calculated, not measured.</b> 80 pulses move the cart 1 mm. The present program multiplies pulse rate by time, from zero at the start of each trip. It changes the rate at most every 20 ms.',
 '<b>If the cart is blocked,</b> the motor slips by 4 full steps, 0.8 mm, at a time and the board does not feel it. The trip ends 50 mm past the expected height, or by a time limit of 22.5 s for the full trip.',
 '<b class="bl">As designed,</b> every switch on the way up is compared with the calculated height: 2 mm apart gives a notice, 4 mm stops the lift.',
 '<b>Why the slow end:</b> a switch noticed 20 ms late costs 0.5 mm at 25 mm/s, but 3 mm at 150 mm/s.'])}</div></div></div>'''
    return page('How Is the Cart Driven?', 'A stepper motor and a toothed belt lift the cart 40 mm per turn. The board calculates the height and checks it at the switches.', body,
        '<b>Heights in mm from the top of the rail.</b> Shaft to scale, middle left out. Speeds: lift program. Forces and times calculated, nothing measured. On the bench the motor has run at 20 mm/s only.')

def page2():
    # brake, both states
    q = S(560, 254); 
    def brake(x0, on):
        ax = 122; g = 7 if on else 0; col = GN if on else BL
        q.t(x0, 14, 'Current on: shaft free' if on else 'Current off: shaft held', 13.5, col, 600)
        q.r(x0, ax - 5, 232, 10, '#fff', INK, 1.3)
        q.r(x0 + 44, ax - 62, 12, 124, '#dfe2ff', BL, 1.3)                                         # fixed plate
        dx = x0 + 56 + (g/2); q.r(dx, ax - 52, 16, 104, '#fff', INK, 1.6); q.r(dx, ax - 52, 3, 36, 'url(#ha)', INK, .8); q.r(dx, ax + 16, 3, 36, 'url(#ha)', INK, .8); q.r(dx + 13, ax - 52, 3, 36, 'url(#ha)', INK, .8); q.r(dx + 13, ax + 16, 3, 36, 'url(#ha)', INK, .8); q.r(dx, ax - 12, 16, 24, INK)
        arm = x0 + 72 + g; q.r(arm, ax - 62, 12, 124, '#dfe2ff', BL, 1.3)
        mb = x0 + 98; q.p(f'M{mb} {ax-62}h84v124h-84zM{mb} {ax-5}h84M{mb} {ax+5}h84', BL, 1.3, '#fff')
        for y in (ax - 40, ax + 18): q.r(mb + 22, y, 44, 22, '#cfe9d6' if on else 'url(#ha)', GN if on else BL, 1.2)
        n = 7; x1 = arm + 12; x2 = mb + 12
        for y in (ax - 52, ax + 52): q.p('M%.1f %.1f' % (x1, y) + ''.join('L%.1f %.1f' % (x1 + (x2 - x1)*i/n, y + (0 if i in (n,) else (4 if i % 2 else -4))) for i in range(1, n + 1)), BL, 1.5)
        q.r(x0, ax - 5, 232, 10, '#fff', INK, 1.3)
        if on:
            for y in (ax - 29, ax + 29): q.ar(arm + 5, y, arm + 32, y, GN, 2)
        else:
            q.ar(mb + 26, ax - 74, arm - 2, ax - 74, BL, 2)
        return ax, dx, arm, mb
    ax, dx, arm, mb = brake(0, 0)
    q.t(0, ax - 78, 'plate, fixed', 12, INK); q.lead(34, ax - 74, 50, ax - 58, GR)
    q.t(0, ax + 82, 'disc, turns with', 12, INK); q.t(0, ax + 96, 'the shaft', 12, INK); q.lead(44, ax + 70, dx + 8, ax + 44, GR)
    q.t(mb + 32, ax - 70, 'springs push', 12.5, BL, 600); q.t(arm + 18, ax + 82, 'armature, slides along', 12, INK); q.t(arm + 18, ax + 96, 'the shaft, cannot turn', 12, INK); q.lead(arm + 16, ax + 77, arm + 6, ax + 56, GR)
    q.t(mb + 44, ax - 46, 'coil', 12, BL, 600, 'middle', 1); q.t(200, ax - 12, 'shaft', 12, INK)
    q.tt(0, ax + 118, ['The disc is squeezed between plate and armature:', ], 12.5, INK, head=0); q.t(272, ax + 118, '0.5 Nm or more on the shaft = 79 N at the belt.', 12.5, INK, 600)
    ax, dx, arm, mb = brake(306, 1)
    q.t(mb + 44, ax - 46, 'coil, 24 V', 12, GN, 600, 'middle', 1); q.t(306, ax - 78, 'gap on both sides of the disc', 12, INK); q.lead(360, ax - 74, dx - 1.5, ax - 56, GR); q.t(306, ax + 82, 'coil pulls the armature against', 12.5, GN); q.t(306, ax + 97, 'the springs: 0.5 A or less, 12 W', 12.5, GN)
    # stopping and starting order
    c = S(380, 268); T = lambda v: 100 + 92*v
    def chart(y0, title, ticks, rows, xm=2.96):
        c.t(0, y0, title, 13.5, INK, 600)
        n = len(rows)
        for v, l, an in ticks: c.l(T(v), y0 + 8, T(v), y0 + 14 + n*18, LG, 1); c.t(T(v), y0 + 27 + n*18, l, 12, GR, 400, an)
        for i, (nm, seg, col) in enumerate(rows):
            y = y0 + 12 + i*18; c.t(0, y + 10, nm, 12.5); c.l(T(-.12), y + 13, T(xm), y + 13, LG, .8)
            for v1, v2 in seg: c.r(T(v1), y + 1, T(v2) - T(v1), 12, col, 'none', 0, 1)
    chart(14, 'Order when it stops at the waiting place', ((0, '0', 'middle'), (.4, '0.4', 'end'), (.6, '0.6', 'start'), (2.6, '2.6 s', 'middle')), [
        ('cart moves', [(-.12, .4)], INK), ('waiting switch', [(0, 2.96)], BL), ('brake coil off', [(.4, 2.96)], BL), ('motor current', [(-.12, .6)], GR), ('“waiting” sent', [(2.6, 2.96)], GN)])
    c.t(T(.5), 36, '10 mm at 25 mm/s inside the switch window', 12, GR) ; c.ar(T(.66), 98, T(2.56), 98, INK, .9, 1); c.t(T(1.6), 94, '2 s proof on the brake alone', 12, INK, 400, 'middle')
    chart(158, 'Order when it starts again', ((0, '0', 'middle'), (.3, '0.3', 'middle'), (.5, '0.5 s', 'start')), [('24 V supply', [(0, 2.96)], GR), ('motor current', [(.3, 2.96)], GR), ('brake released', [(.4, 2.96)], GN), ('cart moves', [(.5, 2.96)], INK)])
    hold = table(['Holding', 'Belt pull', 'Torque', '0.5 Nm is'], [('355 mL can, cart 0.4 kg', '7.6 N', '0.048 Nm', '10 times'), ('473 mL can, cart 0.4 kg', '8.8 N', '0.056 Nm', '9 times'), ('473 mL can, cart 1.0 kg', '14.7 N', '0.094 Nm', '5 times'),
        ('Motor alone, no current', '1.6 to 3.1 N', '0.01 to 0.02 Nm*', 'does not hold')], (None, 78, 104, 80), (1, 2, 3))
    stop = table(['Motor and brake lose power together', 'Path until it stands', 'How it is calculated'], [
        ('Cart stands', '11 to 43 mm down', 'free fall for 0.05 to 0.1 s at 7.8 m/s², then the brake: 73 m/s²'),
        ('Cart rises at 150 mm/s', '15 mm up at most', '150 mm/s x 0.1 s; the weight alone stops it after 1.4 mm. Then it sinks 4 to 28 mm'),
        ('Cart sinks at 150 mm/s', '19 to 60 mm down', '7.5 to 15 mm of travel, 10 to 39 mm of fall, 1 to 6 mm of braking; heavy cart up to 72 mm'),
        ('Belt breaks, pulley slips', '2.06 m, onto the foot', '16 J, 6.4 m/s: the brake cannot help. 14 mm of foam: 150 times gravity; 50 mm: 40 times')], (150, 122, None))
    body = f'''<div class="row" style="gap:20px"><div>{q.html()}</div><div>{c.html()}</div></div>
<div class="row" style="margin-top:8px;gap:26px"><div style="width:430px"><h2>How much does the brake hold?</h2>{hold}<div style="margin-top:9px">{ul(['<b>How the reserve is proven:</b> the 2 s only show that the brake holds now. With a spring scale it must slip at 3 times the measured load or more, about 23 N for the light cart; after the first month, then twice a year.',
 '<b>Before every can,</b> at the bottom: the motor pushes up weakly against the closed brake. The bottom switch must stay pressed: movement below 1 mm.',
 '<b class="rd">Today no brake is fitted.</b> The present program holds the cart with motor current all the time, 3 to 8 W of heat*. A power failure drops the can. No can waits before the brake is fitted and tested.'])}</div></div>
<div style="flex:1"><h2>How far does the cart move after a power failure?</h2>{stop}<div style="margin-top:9px">{ul(['<b>Why brake first, motor 0.2 s later:</b> the magnet field needs 0.05 to 0.1 s* to fade before the springs win. In that time the motor still carries the cart.',
 '<b>Coil protection decides that delay.</b> A plain diode across the coil keeps the current flowing and can make it several times longer; a diode with a zener, as at the rail relays, ends it sooner.',
 '<b>What feeds the coil:</b> 24 V through contacts of the stop relay, K-P and K-RUN (page on the contacts), then a transistor to 0 V. During the wait both are open: a shorted transistor alone does not drop the can.'])}</div></div></div>'''
    return page('How Does the Brake Hold and Stop the Cart?', 'Springs press on a disc on the motor shaft. Only current in a coil can lift them off, so a power failure, a cut wire or an open contact always brakes.', body,
        '<b>Designed on paper; brake model not selected,</b> drawing shows the principle, gaps enlarged. 7.8 m/s²: gravity on 0.772 kg, slowed by the motor rotor, counted as 0.2 kg*. * Estimate. Nothing is measured.')

def page3():
    k = 2.86; W, H = 960, 372; s = S(W, H); X = lambda m: 488 + k*m; Z = lambda z: 334 - k*z; R = 33.1
    t = math.radians(8); sn, cs = math.sin(t), math.cos(t)
    s.r(X(-22.5), Z(80), 45*k, 80*k, '#fff', RD, 1, 0, '5 4'); s.t(X(24.5), Z(83.5), 'space kept free for trains, 45 x 80', 12, RD)
    s.r(X(-14.8), Z(-2.5), 29.6*k, 1.5*k, LG, GR, 1); s.l(X(-160), Z(-4), X(72), Z(-4), GR, 1.4)
    for q in (-1, 1):
        s.r(X(q*8.75) - 1.4*k/2, Z(0), 1.4*k, 2.5*k, INK); s.r(X(q*8.4) - 1.4*k, Z(10), 2.8*k, 10*k, '#b9bbc0', GR, 1); s.r(X(q*15.2) - .5*k, Z(16.5), k, 3.5*k, GR)
    s.r(X(-18), Z(13), 36*k, 3*k, LG, INK, 1.2); arc = lambda x: 14 + R + .2 - math.sqrt((R + .2)**2 - x*x)
    for q in (-1, 1): s.p('M' + 'L'.join(f'{X(q*x):.1f} {Z(z):.1f}' for x, z in [(7, 13), (14.3, 13)] + [(14.3 - i*.73, arc(14.3 - i*.73)) for i in range(11)]) + 'z', INK, 1, INK)
    tz, tr = 19.0, math.tan(t)
    s.p(f'M{X(-21.5):.1f} {Z(-4):.1f}V{Z(tz):.1f}L{X(-54.8):.1f} {Z(tz+33.3*tr):.1f}V{Z(-4):.1f}z', INK, 1.4, LG)
    s.r(X(-59), Z(8), 3.6*k, 12*k, INK); s.t(X(-61), Z(1), 'shaft wall ends', 12, INK, 400, 'end')
    hx, hz = -59.6, 20.31; F = lambda u, v: (X(hx - u*cs + v*sn), Z(hz + u*sn + v*cs)); P = lambda pts: 'M' + 'L'.join('%.1f %.1f' % F(*p) for p in pts) + 'z'
    s.p(f'M{X(-59.6):.1f} {Z(24.3):.1f}H{X(-156.6):.1f}M{X(-59.6):.1f} {Z(20.3):.1f}H{X(-156.6):.1f}V{Z(33.3):.1f}h{3*k:.1f}V{Z(24.3):.1f}', GR, 1, dash='4 3')
    s.p(P([(0, 0), (97, 0), (97, 13), (94, 13), (94, 4), (0, 4)]), INK, 1.4, '#c9cbd0'); s.c(X(hx), Z(hz), 4*k, '#c9cbd0', INK, 1.4); s.c(X(hx), Z(hz), 1.6, INK)
    s.ar(X(-150), Z(8), X(-150), Z(18.5), INK, 2.4); s.t(X(-147), Z(9), 'cart lifts the back', 12.5)
    c0 = F(59.9, 4 + R); s.c(*c0, R*k, AM, AMD, 1.6); s.c(*c0, 2, AMD)
    x1 = -38.0; zc = tz + (-21.5 - x1)*tr + R*cs; c1 = (X(x1 + R*sn), Z(zc)); s.c(*c1, R*k, 'none', AMD, 1.3, '6 5'); s.c(*c1, 2, AMD)
    c2 = (X(0), Z(47.1)); s.c(*c2, R*k, AM, AMD, 1.6); s.c(*c2, 2, AMD)
    s.p(f'M{c0[0]:.1f} {c0[1]:.1f}L{c1[0]:.1f} {c1[1]:.1f}Q{X(-12):.1f} {Z(53.5):.1f} {X(-1):.1f} {Z(48.2):.1f}', AMD, 1.5)
    s.t(c0[0], c0[1] + 18, 'can Ø 66.2, 3.65 N', 12.5, INK, 600, 'middle', 0); s.t(c2[0], c2[1] - 14, 'can seated', 12.5, INK, 600, 'middle', 0)
    s.ar(c0[0], c0[1] - 6, c0[0] + 42, c0[1] - 1, INK, 1.8); s.t(c0[0] + 2, c0[1] - 14, '0.51 N down the slope', 12.5, INK, 400, 'middle', 0)
    s.p(f'M{X(37.5):.1f} {Z(56):.1f}H{X(43.5):.1f}V{Z(-1):.1f}H{X(67):.1f}V{Z(-4):.1f}H{X(37.5):.1f}z', INK, 1.3, LG); s.r(X(36), Z(56), 1.5*k, 22*k, 'url(#ha)', INK, 1)
    s.c(X(-44), Z(50), 6.5, '#fff', RD, 2.2); s.c(X(-44), Z(50), 2, RD, RD)
    s.l(X(0), Z(44), X(0), Z(-11), GR, .8, '8 3 2 3'); s.l(X(-21.5), Z(-4), X(-21.5), Z(-11.6), GR, .8); s.dim(X(-21.5), Z(-10), X(0), Z(-10), '21.5', ty=Z(-10) - 3)
    s.l(X(-54.8), Z(-4), X(-54.8), Z(-11.6), GR, .8); s.dim(X(-54.8), Z(-10), X(-21.5), Z(-10), 'ramp 33.3, 8°', ty=Z(-10) - 3)
    s.l(X(36), Z(34), X(36), Z(-11.6), GR, .8); s.dim(X(0), Z(-10), X(36), Z(-10), '36', ty=Z(-10) - 3)
    s.dim(X(-98), Z(0), X(-98), Z(24.3), '24.3', tx=X(-99.5), ty=Z(4), a='end'); s.t(X(-160), Z(0) - 3, 'top of rail, 0', 12, GR); s.l(X(-160), Z(0), X(-96), Z(0), GR, .8, '3 3')
    a1 = F(97, 0); s.dim(X(-158.4), Z(20.3), X(-158.4), a1[1], '13', tx=X(-160.2), ty=Z(26), a='end')
    s.tt(0, 14, ['1  Floor tips by 8°', 'a stop holds the front edge,', 'the rising cart lifts the back'], 12.5); s.lead(30, 48, *F(95.5, 12))
    s.tt(X(-94), 14, ['2  Can rolls', '60 mm on the floor,', '33 mm on the ramp'], 12.5)
    def lab(y, x2, y2, ls, c=INK): s.tt(734, y, ls, 12.5, hc=c); s.lead(731, y - 4, x2, y2, RD if c == RD else GR)
    s.tt(734, 14, ['Beam “opening empty”, seen end on', '44 ±4 from the track centre, 50 ±10 high,', 'posts 70 to each side along the track'], 12.5, INK, hc=RD); s.p(f'M731 10H{X(-44):.1f}V{Z(50)-8:.1f}', RD, .9)
    lab(100, X(37), Z(52), ['4  Foam stop', '1.5 mm of foam, 2.9 mm from the seated', 'can; stands on the base, not on the car'])
    lab(162, X(12.5), Z(15.5), ['5  Two strips on the car', '100 mm long, hollow with radius 33.3:', 'the can centres itself, 1 mm above the deck'])
    lab(224, X(-14.3), Z(17.25), ['Edge of the strip, +17.25', 'highest edge of car and strips'])
    lab(272, X(-21.5), Z(19), ['3  Lip of the ramp, +19.0', 'only 1.75 mm above that edge; the rule asks', 'for 2 mm or more: the ramp must be raised'], INK)
    steps = table(['', 'What happens', 'How it works, with the sum', 'Ends after', 'Proof'], [
        ('1', 'Floor tips', 'The front edge meets a stop at the top, the cart rises on: 94 mm x sin 8° = 13 mm at 25 mm/s. Shape of the stop and way back to level: not recorded. The bench test is to choose 5, 8 or 12°', '0.52 s', 'top switch'),
        ('2', 'Can rolls to the lip', 'Speeds up at 9.81 x sin 8° / 1.3 = 1.05 m/s²; the 1.3 counts the turning of the can (1.15 to 1.45 changes the time by 0.03 s). It leaves the floor after 0.56 s, so 12° would gain nothing', '0.66 s, 0.42 m/s', 'opening beam dark from 0.49 to 0.68 s'),
        ('3', 'Can passes the lip', 'Falls 5 mm from lip to seat. If the car stands 1 mm too high, the can may come to rest between lip and strip, 14 mm from the track centre and in the train’s path', 'about 0.7 s', 'opening beam clear again'),
        ('4', 'Foam takes the push', '0.042 J over 1.5 mm of foam: 28 N on average. The car (0.13 kg, estimate) with the can tips over at 0.9 N sideways at that height, so the stop must not touch it', 'not known', 'none'),
        ('5', 'Can settles', 'The sloped strips push it back to the centre of the car. How long this takes is not known yet', '8 s allowed in all', 'beam “can on train” blocked for 0.3 s')], (20, 114, None, 104, 172))
    body = s.html() + f'<div style="margin-top:2px">{steps}</div><div class="row" style="margin-top:6px"><div style="flex:1">' + ul(['<b>Why two beams:</b> “can on train” crosses track and opening, so a can stuck half way blocks it too. Only with “opening clear” does it prove: can on the car.']) + '</div><div style="flex:1">' + ul(['<b class="rd">To be settled:</b> the lip stands 1 mm inside the space for trains (21.5 against 22.5). The foam stop may touch trains on a second track at 61 mm.']) + '</div></div>'
    return page('How Does the Can Get from the Cart onto the Car?', 'By gravity: the cart floor tips by 8°, the can rolls down a short ramp and drops into two strips on the car. A foam stop beside the track takes the push.', body,
        'Section across the track, to scale, mm. Sizes: bench test design, not printed or tested. Sums without rolling resistance. Tipping 0.9 N = 0.502 kg x 9.81 x 8.4 mm / 47.1 mm.')
