import math
from kit import *
from p12 import can

def page3():
    k = 1.52; s = S(590, 480); X = lambda m: 78 + k*(m - 160); U = lambda h: 172 - k*h; a, b = X(248), X(358)
    bot = U(-187)
    s.r(a, 6, b - a, bot - 6, BG); s.p(f'M{b:.1f} 6V{bot:.1f}M{a:.1f} {U(6):.1f}V{bot:.1f}', INK, 2.8); s.p(f'M{a-10:.1f} {bot:.1f}h50l12 -6l16 12l12 -6h50l12 -6l16 12l12 -6h16', GR, 1)
    # heights across the whole drawing
    for h, st in ((24, GR), (0, RD), (-100, BL), (-110, BL), (-150, BL)): s.l(86 if h != -150 else 86, U(h), 588, U(h), st, .8, '4 4')
    t = X(193); s.r(X(163), U(-4), X(240) - X(163), 9, LG, GR, 1)
    for q in (-8.8, 8.8): s.r(t + q*k - 2, U(0), 4, 5, RD); s.c(t + q*k, U(5), 6.5, GR, GR)
    s.r(t - 18*k, U(66), 36*k, 54*k, LG, GR, 1.4, 5); s.t(t, U(34), 'train', 13, INK, 600, 'middle', 0)
    # cart waiting, ghost at top
    cx = X(303); s.r(X(256), U(24), 94*k, 6, '#fff', GR, 1, 0, '4 3'); can(s, cx, U(24 + 33), 33*k, 1)
    s.r(X(256), U(-150), 94*k, 6, INK); s.r(X(256) + 94*k - 3, U(-150) - 13, 3, 13, INK); can(s, cx, U(-150 + 33), 33*k)
    s.t(cx, U(-117) + 5, 'can waits', 13, INK, 600, 'middle', 0); s.t(cx, U(57) + 5, 'hand-over', 12.5, GR, 400, 'middle')
    x = X(262); s.dim(x, U(0), x, U(-84), '84 (3.3 in)', tx=x + 6, ty=U(-18), a='start', c=INK, z=13)
    # switches on the wall
    s.r(b - 11, U(-150) - 8, 22, 16, '#dfe2ff', BL, 1.4, 2); s.r(b - 11, U(-110) - 1, 22, 13, '#dfe2ff', BL, 1.4, 2); s.r(b - 11, U(-100) - 14, 22, 13, '#dfe2ff', BL, 1.4, 2)
    for h, l1, l2, c in ((24, '+24', '', INK), (0, '0', 'top of rail', RD), (-100, '-100', '', BL), (-110, '-110', '', BL), (-150, '-150', '', BL)): s.t(82, U(h) + (4 if h != -100 else -1) + (5 if h == -110 else 0), l1, 13, c, 600, 'end')
    s.t(0, U(0) + 19, 'top of the rail', 12, RD); s.t(0, U(24) - 12, 'cart floor, mm', 12, GR); s.t(0, U(-150) + 19, 'waiting place', 12, BL)
    s.t(0, bot + 17, 'bottom: -2208 mm', 12, GR)
    # bars: where each contact is closed
    x0 = b + 26; w = 19; dx = 28; top = U(100)
    cols = [('waiting switch', [(-140, -160)], BL), ('lower stop switch', [(-110, -187)], BL), ('upper stop switch', [(-100, -187)], BL), ('top switch', [(28, 20)], GR), ('rails may be on', [(-140, -160)], GN), ('no car needed', [(-110, -187)], AM)]
    for i, (n, rr, c) in enumerate(cols):
        xx = x0 + i*dx + (14 if i > 3 else 0); s.r(xx, U(40), w, bot - U(40), '#fff', LG, 1)
        for h1, h2 in rr: s.r(xx, U(h1), w, U(h2) - U(h1), c, c, .5)
        s.t(xx + 14, U(43), n, 12.5, c if c != AM else AMD, 600, rot=-90)
    s.t(x0, bot + 17, 'bar: contact closed', 12, GR); s.t(588, bot + 17, 'result', 12, GR, 400, 'end')
    # stopping order
    q = S(350, 172); T = lambda v: 106 + 71*v; y0 = 14
    for v in (0, .4, .6, 2.6): q.l(T(v), 8, T(v), 146, LG, 1)
    rows = ['cart speed', 'waiting switch', 'brake grips', 'motor current', 'program pulses', 'report “waiting”']
    for i, n in enumerate(rows):
        y = 22 + i*23; q.t(0, y + 8, n, 12.5); q.l(T(-.12), y + 11, T(3.35), y + 11, LG, .8)
        r = lambda v1, v2, c=BL: q.r(T(v1), y - 2, T(v2) - T(v1), 13, c, 'none', 0, 1)
        if i == 0: q.p(f'M{T(-.12):.1f} {y-1}H{T(.4):.1f}V{y+11}', INK, 2); q.t(T(.44), y + 7, '25 mm/s, stops after 10 mm', 12)
        if i == 1: r(0, 3.35)
        if i == 2: r(.4, 3.35)
        if i == 3: r(-.12, .6)
        if i == 4: r(-.12, .62)
        if i == 5: r(2.6, 3.35, GN)
    for v, l, an in ((0, '0', 'middle'), (.4, '0.4', 'end'), (.6, '0.6', 'start'), (2.6, '2.6 s', 'middle')): q.t(T(v), 164, l, 12, GR, 400, an)
    q.ar(T(.66), 122, T(2.56), 122, GR, .9, 1); q.t(T(1.6), 118, '2 s proof on the brake alone', 12, INK, 400, 'middle')
    tol = table(['Highest point of can and cart, mm', 'waiting', 'cut at -100'], [
        ('Top of the can, nominal', '-84', '-34'), ('Switch window; bracket; rail height', '10 + 4 + 5', '4 + 5'), ('Cart part above the can; can hops', '4 + 2', '4 + 2'), ('Run-on, 150 mm/s x 0.1 s', '', '15'), ('<b>Worst case, all added</b>', '<b>-59</b>', '<b>-4</b>')], (None, 68, 84), (1, 2))
    body = f'''<div class="row" style="gap:22px"><div>{s.html()}</div><div style="flex:1;min-width:0"><h2>Stopping order at the waiting place</h2>{q.html()}
<p style="margin:3px 0 8px">Brake first, motor 0.2 s later. Both at once, and the cart drops 10 to 40 mm before the disc grips; it would leave the window of the switch.</p>{tol}
<p style="margin:5px 0 0">Normally the lower switch cuts 10 mm earlier: -14. At 450 mm/s, three times the set speed, the can would end 26 mm above the rail, but still in the shaft: the floor tips only at +24.</p></div></div>
<div class="row" style="margin-top:8px;gap:26px"><div style="flex:1">{ul(['<b>Waiting switch:</b> one plunger, two contacts, pressed by a 20 mm cam: closed from -140 to -160. Contact 1 lets the rails be on, contact 2 informs the lift board. The cart leaves the window: rails off in about 20 ms.',
 '<b>Two stop switches</b> on separate brackets, 10 mm apart, each held by its own cam of 140 and 150 mm up to the hand-over. Above them the motor has power only with the rails off and the car reported in place.'])}</div>
<div style="flex:1">{ul(['<b>Asleep:</b> the board stops its pulses, a relay takes the supply from motor and brake. No heat, and one failed transistor cannot open the brake. The 2 s prove that the brake holds now, not its reserve; that is measured with a spring scale.',
 '<b>10 min at most.</b> Then rails off first, cart down. A can of 4 °C is then at 6 to 7 °C (calculated). It is served only within 30 min of leaving the fridge.'])}</div></div>'''
    return page('How Does the Cart Wait Below the Track?', 'It stands on its brake, 150 mm (6 in) below the rail, without power. One switch proves that it is there, two others stop it if it rises without permission.', body,
        '<b class="bl">Switches, cams and brake: designed on paper.</b> <span class="gn">Green: rails.</span> “No car needed”: height up to which the cart may move with no car in place. Heights are design values; allowances estimated, to be measured. Place of the cams to be confirmed in the lift drawing.')

def page4():
    s = S(960, 424); C, N = GN, '#9b9ca0'
    def wire(x1, y1, x2, y2, on): s.l(x1, y1, x2, y2, C if on else N, 2.6 if on else 1.3)
    def sw(x, y, closed, on, name, sub='', nm=INK):
        if closed: wire(x - 12, y, x + 12, y, on)
        else: s.l(x - 12, y, x + 9, y - 11, INK, 1.6)
        for q in (-12, 12): s.c(x + q, y, 2.6, '#fff', INK, 1.3)
        s.t(x, y - (9 if closed else 14), name, 12.5, nm, 600, 'middle')
        if sub: s.t(x, y + 15, sub, 12, GR, 400, 'middle')
    def coil(x, y, on, name, sub): s.r(x - 24, y - 10, 48, 20, '#e3f3e7' if on else '#fff', C if on else N, 1.6, 2); s.t(x, y + 4.5, name, 12.5, INK, 600, 'middle', 0); s.t(x, y + 23, sub, 12, GR, 400, 'middle')
    def run(y, x0, xs, x1, on, ends=1):
        p = x0
        for x in xs + [None]:
            e = x1 if x is None else x - 12; wire(p, y, e, y, on); p = None if x is None else x + 12
    def head(y, n, sub): s.t(0, y - 1, n, 13, INK, 600); s.t(0, y + 14, sub, 12, GR)
    # rails
    y = 28; head(y, 'Rails at A', '15 V, both rails'); run(y, 118, [360, 470], 850, 1); sw(360, y, 1, 1, 'K-R1 working', 'cuts both rails'); sw(470, y, 1, 1, 'K-R2 working', 'cuts both rails'); s.t(858, y + 4, '**track on**', 13, GN)
    # clear line 1
    y = 84; yb = 122; head(y, 'Clear line 1', '12 V, 42 mA'); run(y, 118, [160, 235], 285, 1); wire(285, y, 285, yb, 1); wire(285, y, 328, y, 0); wire(352, y, 400, y, 0); wire(285, yb, 328, yb, 1); wire(352, yb, 400, yb, 1); wire(400, y, 400, yb, 1)
    sw(160, y, 1, 1, 'T1', 'test'); sw(235, y, 1, 1, 'SR', 'stop'); sw(340, y, 0, 0, 'bottom switch'); sw(340, yb, 1, 1, 'waiting switch', '', BL)
    run(y, 400, [470, 580, 760], 866, 1); sw(470, y, 1, 1, 'arm 1 up', 'barrier arm'); sw(580, y, 1, 1, 'timer', 'opens after 47 s'); sw(760, y, 1, 1, 'K-H', 'hold relay'); coil(890, y, 1, 'K-R1', 'rail relay 1')
    # clear line 2
    y = 172; head(y, 'Clear line 2', '12 V, 42 mA'); run(y, 118, [160, 235, 340, 470, 580, 670, 760], 866, 1)
    sw(160, y, 1, 1, 'T2', 'test'); sw(235, y, 1, 1, 'SR', 'stop'); sw(340, y, 1, 1, 'lower stop switch', 'closed below -110 mm'); sw(470, y, 1, 1, 'arm 2 up', 'barrier arm'); sw(580, y, 1, 1, 'timer', 'opens after 47 s'); sw(670, y, 1, 1, 'route', 'points set'); sw(760, y, 1, 1, 'K-H', 'hold relay'); coil(890, y, 1, 'K-R2', 'rail relay 2')
    s.l(0, 206, 960, 206, LG, 1)
    # lift permission
    y = 236; y2, y3 = 270, 304; head(y, 'Lift permission', '24 V, 46 mA'); run(y, 118, [], 148, 1); wire(172, y, 223, y, 0); wire(247, y, 285, y, 0)
    sw(160, y, 0, 0, 'K-R1 at rest'); s.t(197, y + 30, 'both close only when both', 12, GR, 400, 'middle'); s.t(197, y + 44, 'rail relays have let go', 12, GR, 400, 'middle'); sw(235, y, 0, 0, 'K-R2 at rest')
    s.l(285, y, 285, y3, N, 1.3); s.l(620, y, 620, y3, N, 1.3); run(y, 285, [370, 500], 556, 0); run(y2, 285, [370], 556, 0); run(y3, 285, [370], 556, 0)
    s.r(359.5, y2 - 1, 21, 2, '#fff'); s.r(359.5, y3 - 1, 21, 2, '#fff')
    sw(370, y, 1, 0, 'upper stop switch', 'closed below -100 mm'); sw(500, y, 1, 0, 'lower stop switch, 2nd', 'below -110 mm')
    for yy in (y, y2, y3): s.p(f'M556 {yy-6}L570 {yy}L556 {yy+6}zM570 {yy-6}V{yy+6}', INK, 1.2, '#fff'); wire(570, yy, 620, yy, 0)
    s.t(563, y3 + 20, 'diodes: no path feeds another', 12, GR, 400, 'middle')
    sw(370, y2, 0, 0, ''); s.t(392, y2 - 5, '**CS**, car in place (program)', 12); sw(370, y3, 0, 0, ''); s.t(392, y3 - 5, '**HOME A**, button held down', 12)
    run(y, 620, [670, 760], 866, 0); sw(670, y, 1, 0, 'guard', 'lower door shut'); sw(760, y, 0, 0, 'K-RUN'); coil(890, y, 0, 'K-P', 'permission')
    # program alive
    y = 304; s.t(640, y - 12, 'Program alive, 24 V', 13, INK, 600); wire(640, y, 698, y, 1); sw(710, y, 1, 1, '', 'K-P at rest'); wire(722, y, 768, y, 1); coil(792, y, 0, 'K-RUN', 'program alive'); wire(816, y, 866, y, 0); sw(878, y, 0, 0, '', 'pulse timer, 0.1 s'); wire(890, y, 920, y, 0); s.t(924, y + 4, '0 V', 12, GR)
    s.l(0, 338, 960, 338, LG, 1)
    y = 366; head(y, 'Motor', '24 V, 1 A'); run(y, 118, [], 223, 1); sw(235, y, 1, 1, 'SR', 'stop'); wire(247, y, 328, y, 1); sw(340, y, 0, 0, 'K-P'); wire(352, y, 458, y, 0); sw(470, y, 0, 0, 'K-RUN'); wire(482, y, 556, y, 0); s.r(556, y - 10, 90, 20, '#fff', N, 1.4, 2); s.t(601, y + 4.5, 'stepper driver', 12.5, INK, 600, 'middle', 0); wire(646, y, 700, y, 0); s.t(706, y + 4, '**motor without power**', 12.5)
    y = 408; head(y, 'Brake', '24 V, 0.5 A'); run(y, 118, [], 223, 1); sw(235, y, 1, 1, 'SR', ''); wire(247, y, 328, y, 1); sw(340, y, 0, 0, 'K-P'); wire(352, y, 458, y, 0); sw(470, y, 0, 0, 'K-RUN'); wire(482, y, 556, y, 0); s.r(556, y - 10, 90, 20, '#fff', N, 1.4, 2); s.t(601, y + 4.5, 'brake coil', 12.5, INK, 600, 'middle', 0); wire(646, y, 658, y, 0); sw(670, y, 0, 0, '', ''); wire(682, y, 700, y, 0); s.t(690, y - 12, 'program', 12, GR, 400, 'middle'); s.t(706, y + 4, '**springs hold the cart**', 12.5)
    truth = table(['Cart floor stands', 'Line 1', 'Line 2', 'Rails at A', 'Lift may move'], [
        ('At the bottom', 'closed', 'closed', '<span class="gn">can be on</span>', 'when the rails are off'), ('On the way', 'open', 'closed', '<span class="rd">off</span>', 'when the rails are off'),
        ('Waiting, -140 to -160 mm', 'closed', 'closed', '<span class="gn">can be on</span>', 'when the rails are off'), ('From -140 to -110 mm', 'open', 'closed', '<span class="rd">off</span>', 'when the rails are off'), ('Above -110 mm', 'open', 'open', '<span class="rd">off</span>', 'rails off <b>and</b> CS or HOME A')], (142, 44, 44, 72, None))
    rel = table(['Contact of', 'Type and job'], [
        ('K-R1, K-R2', 'Omron G7SA-3A3B, 12 V, force-guided: while a working contact is welded, the rest contact cannot close'),
        ('K-P, K-RUN', 'G7SA-2A2B and -3A1B, 24 V, 15 mA each. K-RUN pulls in only with K-P at rest, then holds itself through the permission chain'),
        ('K-H', 'G2R-2, 5 V. Closes on RELEASE (order: rails on), opens on HOLD'), ('T1, T2', 'Photorelays TLP241A; at every RELEASE they try each rail relay alone for 0.1 s, so that a welded one shows'), ('CS', 'TLP241A: closes on tag read, beams steady, rails dead for 0.5 s'), ('SR', 'Safety relay of the stop button, two channels; type not selected')], (76, None))
    notes = ul(['<b>If the cart leaves the waiting place</b> with the rails on, the switch opens after 10 mm, K-R1 drops and the rails are dead in about 20 ms. No program takes part.', '<b>If the lift is ordered up</b> with the rails on, both rest contacts are open: no motor current, brake stays on.'])
    body = s.html() + f'<div class="row" style="margin-top:3px;gap:24px"><div style="width:476px">{truth}<div style="margin-top:7px">{notes}</div></div><div style="flex:1">{rel}</div></div>'
    return page('How Do the Contacts Keep Cart and Train Apart?', 'Each cart position opens or closes two circuits. They feed the relays that switch the rails, and the rest contacts of those relays feed the lift: never both at once.', body,
        '<b>Drawn with the can waiting and the rails on.</b> <span class="gn">Green: has voltage now.</span> Grey: dead. All designed on paper; in the paper check of 23 single faults none left the rails on with the cart in the path.')

def page5():
    s = S(960, 262)
    # one input, circuit
    s.t(0, 14, 'One input wire, two switches: the voltage says which one is open', 13.5, INK, 600)
    y = 74
    def res(x, y, v, w=44, up=1): s.r(x, y - 6, w, 12, '#fff', INK, 1.3); s.t(x + w/2, y - (11 if up else -20), v, 12.5, INK, 400, 'middle')
    s.t(0, 45, '3.3 V', 12.5, INK, 600); s.l(14, 50, 14, y, INK, 1.3); s.l(14, y, 30, y, INK, 1.3); res(30, y, '10 k'); s.l(74, y, 120, y, INK, 1.3); s.c(96, y, 2.6, INK, INK); s.l(96, y, 96, 112, INK, 1.3); s.ar(96, 104, 96, 132, INK, 1.3); s.t(104, 116, '4.7 k, 100 nF,', 12); s.t(104, 130, 'to the processor', 12)
    s.l(112, 34, 112, 92, GR, 1, '4 3'); s.t(116, 40, 'cable to the shaft', 12, GR)
    res(122, y, '2.2 k'); s.l(166, y, 196, y, INK, 1.3)
    for i, (n, v) in enumerate((('a', '4.7 k'), ('b', '10 k'))):
        x = 196 + i*92; s.l(x, y, x, y + 22, INK, 1.3); s.l(x + 66, y, x + 66, y + 22, INK, 1.3); s.l(x, y, x + 20, y, INK, 1.3); s.l(x + 20, y, x + 44, y - 11, BL, 1.8); s.l(x + 46, y, x + 66, y, INK, 1.3); s.c(x + 20, y, 2.5, '#fff', INK); s.c(x + 46, y, 2.5, '#fff', INK); s.t(x + 32, y - 16, 'switch ' + n, 12.5, BL, 600, 'middle')
        s.l(x, y + 22, x + 11, y + 22, INK, 1.3); s.r(x + 11, y + 16, 44, 12, '#fff', INK, 1.3); s.l(x + 55, y + 22, x + 66, y + 22, INK, 1.3); s.t(x + 33, y + 42, v, 12.5, INK, 400, 'middle')
        s.l(x + 66, y, x + 92 if i == 0 else x + 80, y, INK, 1.3)
    s.l(368, y, 368, y + 18, INK, 1.3); s.l(360, y + 18, 376, y + 18, INK, 2); s.t(368, y + 33, '0 V', 12.5, INK, 600, 'middle')
    # voltage scale
    V = lambda v: 14 + v*112; ys = 176; s.l(V(0), ys, V(3.3), ys, INK, 1.4)
    for v, l, n in ((0, '0', 'shorted'), (.6, '0.60', 'both closed'), (1.35, '1.35', 'a open'), (1.81, '1.81', 'b open'), (2.07, '2.07', 'both open'), (3.3, '3.3 V', 'cut wire')):
        bad = v in (0, 3.3); s.c(V(v), ys, 5, RD if bad else BL, '#fff', 1); an = 'start' if v == 0 else 'end' if v == 3.3 else 'middle'; dx = -9 if v == 1.81 else 9 if v == 2.07 else 0; xx = V(v) - (6 if v == 0 else 0) + (6 if v == 3.3 else 0) + dx + (6 if v == .6 else 0)
        s.t(xx, ys - 11, l, 12.5, RD if bad else INK, 600, an)
        dy = 34 if v in (1.81,) else 20; s.t(xx, ys + dy, n, 12.5, RD if bad else INK, 400, an)
    s.t(0, 232, 'Smallest step 0.26 V. A shorted or cut cable reads outside the range: fault.', 12.5); s.t(0, 248, 'A switch counts after three equal readings, 0.2 ms apart (present program).', 12.5)
    # board
    x0, w = 474, 200; s.r(x0, 6, w, 246, '#f3f4f7', INK, 1.6, 4); s.t(x0 + w/2, 26, 'Control board, 100 x 40 mm', 13.5, INK, 600, 'middle')
    def blk(y, h, l, c=INK): s.r(x0 + 14, y, w - 28, h, '#fff', GR, 1.1, 2); s.tt(x0 + w/2, y + 16, l, 12.5, c, 'middle')
    blk(36, 50, ['24 V in, 3 A slow fuse', 'reverse diode; LMR51430', '24 V to 5 V, 3 A']); blk(94, 50, ['ESP32-S3 processor', 'runs the lift program', '3.3 V inputs']); blk(152, 50, ['TMC2209 stepper driver', '24 V, 1/16 step', 'off while starting up']); blk(210, 34, ['ISO7742 isolator', 'serial link'])
    xo = x0 + w
    for y, l, d in ((52, ['Supply', '24 V, 4 A fuse ahead'], 0), (102, ['J7: pulse “program alive”', 'missing for 0.1 s: K-RUN drops'], 1), (138, ['J9: brake transistor', '5 V through 330 ohm; off at start'], 1), (174, ['J3: motor, two phases', '1.2 A or less, 22 AWG'], 1), (210, ['J2: motor supply', 'looped out through SR, K-P, K-RUN'], 1), (246, ['J5: orders and reports, isolated', ''], 2)):
        if d == 1: s.ar(xo, y - 4, xo + 38, y - 4, INK, 1.4)
        elif d == 0: s.ar(xo + 38, y - 4, xo, y - 4, INK, 1.4)
        else: s.ar(xo, y - 4, xo + 38, y - 4, INK, 1.4, 1)
        s.tt(xo + 46, y, [z for z in l if z], 12.5)
    s.ar(x0 - 42, 119, x0 + 13, 119, INK, 1.4); s.t(x0 - 48, 112, 'IN1 to IN6', 12.5, INK, 600, 'middle'); s.ar(x0 - 42, 138, x0 + 13, 138, INK, 1.4); s.tt(x0 - 48, 152, ['J6: stop', 'relay is on'], 12.5, INK, 'middle', head=0)
    inp = table(['Input, processor pin', 'Switch a', 'Switch b', 'Present program'], [
        ('IN1, GP13', 'bottom switch', 'upper stop switch, by opto', 'bottom switch'), ('IN2, GP12', 'can on cart', 'lower guard', 'can on cart, 1 s'), ('IN3, GP11', 'top switch', 'lower stop switch, by opto', 'top switch'),
        ('IN4, GP10', 'waiting switch', 'beam “can on train”', 'can on train, 0.3 s'), ('IN5, GP9', 'not connected, pin drives J7', '', 'spare'), ('IN6, GP8', 'motor supply on, by opto', 'K-P at rest', 'reset button')], (110, 158, 146, None))
    ser = table(['Serial link, 115 200 baud', 'Meaning'], [('GO, STOP, RESET', 'orders to the lift; GO is refused unless the cart is at the bottom'), ('STATE, LOADED, DONE n', 'where the lift is; can seen on the car; cart back, n cans so far'), ('POS mm mm/s', 'height and speed, every 0.25 s while moving'), ('HB', 'sign of life, every 1 s'), ('FAULT text', 'motor stopped, waits for RESET')], (150, None))
    body = s.html() + f'''<div class="row" style="margin-top:6px;gap:24px"><div style="width:540px"><h2>Inputs <span>(two switches each: designed; last column: today)</span></h2>{inp}</div><div style="flex:1"><h2>Messages of the present program</h2>{ser}</div></div>
<div class="row" style="margin-top:9px;gap:26px"><div style="flex:1">{ul(['<b>The board only asks; contacts decide.</b> Every switch that protects has a contact of its own in the relay circuits. A wrong reading here can stop a loading; it cannot close a relay circuit.',
 '<b>An opto</b> (a lamp and a light sensor in one part) shows the 3.3 V board what a 24 V circuit does, without a joined conductor.',
 '<b>Position between switches</b> is counted: 80 pulses per mm, set to zero at the bottom switch on every trip. A switch 2 mm off its place gives a notice, 4 mm a fault.'])}</div>
<div style="flex:1"><h2 class="rd">What must change in the present program</h2>{ul(['It drives to the bottom by itself after every start. Required: nothing moves until an operator has looked and pressed RESET.', 'It goes straight to the top and never takes the current off the motor. Required: waiting place, brake, sleep.', 'It knows one switch per input and no orders with numbers. Required: the table on the left, and GO only for the order the can belongs to.'])}</div></div>'''
    return page('What Does the Control Board Read and Switch?', 'Ten signals on five wires in; motor, brake and a sign of life out. The board drives the cart, but it cannot give itself permission.', body,
        'Board revision H: ordered, not tested. Relay card with SR, K-P, K-RUN, optos and brake transistor beside it: designed on paper. Voltages calculated from the resistors, to be tested with the motor running.')
