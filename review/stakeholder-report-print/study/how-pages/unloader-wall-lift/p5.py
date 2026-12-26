from kit import *
def link(s, y, st):
    """one plate's drive from above: beam, rack bar, magnet, spring, pinion. st: 0 closing, 1 hand, 2 no power"""
    bx = {0: 150, 1: 118, 2: 96}[st]; rx = {0: 0, 1: 22, 2: -54}[st]; sh = 150+34+rx
    s.r(bx-14, y-26, 48, 22, ORA, INK, 1.2); s.r(bx-14, y+16, 48, 22, ORA, INK, 1.2); s.p(f'M{bx-14} {y-26}h-8v64h8', INK, 1.2, ORA)
    s.r(sh-70, y-2, 215, 16, '#dfe2e7', INK, 1.2); s.r(sh, y-24, 12, 60, '#dfe2e7', INK, 1.2)
    s.r(bx+26, y-22, 8, 14, RD, INK, 1); s.r(bx+22, y+19, 11, 11, DK); s.l(bx+33, y+20, bx+(34 if st != 1 else 42), y+(25 if st != 1 else 17), INK, 1.4)
    for i in range(7): s.p(f'M{sh+38+i*13} {y-2}l3 -6h4l3 6', INK, 1, '#dfe2e7')
    s.c(312, y-18, 13, DK, INK); s.c(312, y-18, 3.5, STEEL, INK)
    a, b = sh+145, 420; n = 8; d = 'M' + f'{a} {y+6}' + ''.join(f'L{a+(b-a)*(i+.5)/n:.1f} {y+6+(7 if i%2 else -7)}' for i in range(n)) + f'L{b} {y+6}'; s.p(d, GN, 1.8); s.r(420, y-10, 7, 32, 'url(#ha)', GR, 1)
    return bx, sh
def brake(s, x, y, on):
    """spring-applied brake, section; on = coil has current"""
    g = 5 if on else 0
    s.r(x, y, 34, 96, '#c9ccd2', INK, 1.2)
    for a in (14, 66): s.r(x+14, y+a, 20, 16, '#0000dd' if on else '#fff', BL, 1.2)
    s.r(x+34+5-g, y, 12, 96, '#9aa0aa', INK, 1.2)
    s.r(x+51+(1 if on else 0), y+8, 9, 80, '#6b5a4a', INK, 1); s.r(x+62, y, 12, 96, '#c9ccd2', INK, 1.2)
    for a in (4, 44, 86): s.p(f'M{x+18} {y+a}' + ''.join(f'l{(16+5-g)/6:.1f} {6 if i%2==0 else -6}' for i in range(6)), GN, 1.6)
    s.r(x-26, y+38, 128, 20, STEEL, INK, 1.2); s.r(x+48, y+34, 14, 28, STEEL, INK, 1)
def page5a():
    s = S(960, 362)
    s.t(0, 12, 'Unloader: a spring behind the motor, a magnet before the plate', 13.5, INK, 600)
    ys = (64, 176, 288)
    for i, (y, h, l) in enumerate(((ys[0], '1 Motor closes the plate', ['The pinion pulls the rack bar, the', 'magnet drags the plate along.', 'The spring is wound up by the', 'same movement.']), (ys[1], '2 A hand is in the way', ['At 12 N the magnet lets go. The bar', 'runs on alone, the plate stands', 'loose: 1 N moves it. The switch at', 'the magnet stops the motor.']), (ys[2], '3 No power', ['The motor turns freely. The spring', 'pushes the bar back; its shoulder', 'pushes the plate open. No magnet', 'and no program needed.']))):
        bx, sh = link(s, y, i); s.t(0, y-30, h, 13, INK, 600)
        if i == 0: s.ar(330, y-42, 380, y-42, BL, 2.2); s.ar(bx-60, y+6, bx-30, y+6, BL, 2.2)
        if i == 1: s.ar(330, y-42, 380, y-42, BL, 2.2); s.add(f'<circle cx="{bx-36}" cy="{y+6}" r="12" fill="#f0c9a8" stroke="{RD}" stroke-width="1.6"/>'); s.t(bx-36, y+38, 'hand', 12, RD, 600, 'middle')
        if i == 2: s.ar(330, y+30, 280, y+30, GN, 2.2); s.ar(bx-26, y+6, bx-60, y+6, GN, 2.2)
        s.tt(440, y-18, l, 12.5, head=0)
    y = ys[0]; s.t(118, y-31+0, '', 12); s.lead(232, 26, 180, 50, GR); s.t(236, 30, 'magnet, 12 N', 12.5, RD, 600); s.lead(112, 118, 178, 92); s.t(50, 122, 'switch', 12.5, INK, 600); s.t(352, y+38, 'spring, 8 N', 12.5, GN, 600); s.t(293, y-38, 'pinion', 12, GR); s.t(130, y+54, 'plate’s carriage', 12, '#a5671a')
    s.l(655, 0, 655, 356, LG, 1); R = 676
    s.t(R, 12, 'Wall lift: a brake that needs power to let go', 13.5, INK, 600)
    brake(s, R+36, 48, 1); brake(s, R+36, 212, 0)
    s.t(R, 34, 'Power on: free', 13, BL, 600); s.t(R, 198, 'No power: holds', 13, GN, 600)
    s.tt(R+146, 60, ['The coil pulls the steel', 'plate back against its', 'springs. The disc on the', 'screw turns freely.', '24 V, 0.5 A at most'], 12.5, head=0)
    s.tt(R+146, 222, ['The springs clamp the', 'disc. At least 0.5 Nm:', '55 times what can and', 'cart put on the screw.', 'A lever releases it by', 'hand.'], 12.5, head=0)
    s.lead(R+30, 170, R+40, 134, BL); s.t(R+4, 184, 'coil', 12.5, BL, 600); s.lead(R+92, 330, R+92, 296); s.t(R+92, 344, 'disc', 12.5, INK, 600, 'middle'); s.lead(R+16, 320, R+58, 303, GN); s.t(R-4, 334, 'springs', 12.5, GN, 600); s.t(R-6, 90, 'screw', 12, GR)
    t = table(['Power fails while', 'Can and plates', 'Wall lift', 'After that'], [
        ('Plates close', 'Open again, at once. A can already lifted sinks back between the edges onto the car: up to 27.2 mm its centre is between them', 'stands braked at the top', 'track at B stays off; an operator looks'),
        ('Can rolls', 'Gravity finishes the way in 1.1 s; the plates open behind it', 'stands braked: it has no motor power while the plates are closed', 'same'),
        ('Cart travels with a can', 'open since the train left', 'stops within 1 to 2 mm (brake delay of 40 ms assumed) and holds', 'position counts as lost: slow trip to the top switch after RESET'),
        ('A hand is caught', 'spring frees it', 'cart holds still; its body only rests on the hanger and lifts off by hand, 8 N (estimate)', 'nothing starts by itself when power returns')], (124, None, 262, 216))
    n = ul(['<b class="rd">Required, not in the 3D model yet:</b> spring, magnet links, brake. The cart body is locked to its hanger by a screw today: to lift off a trapped hand it must be loose.'])
    body = s.html() + sty(t, margin_top='4px') + sty(n, margin_top='6px')
    return pageA('What Happens Without Power?', 'Springs do the work: one pushes the plates open and clears the track, others clamp the screw so that the cart stays where it is.', body,
        'Schematic, not to scale. Decided: both machines must reach this state with the power removed. Forces are calculated or set as targets, not measured. Spring, magnets and brake not selected.')
def page5b():
    s = S(960, 226); K = N['spring']
    s.t(0, 12, 'Opening: is 8 N enough?', 13.5, INK, 600); X = lambda f: 120+f*26
    for f in (0, 5, 10): s.l(X(f), 26, X(f), 116, LG, 1); s.t(X(f), 130, f'{f} N', 12, GR, 400, 'middle')
    for y, l, w, c in ((34, 'spring', 8, GN), (58, 'friction, motor', -4.7, RD), (82, 'can', -1.02, RD), (106, 'left over', 2.28, BL)):
        s.t(114, y+4, l, 12.5, INK, 400, 'end'); a = {34: 0, 58: 3.3, 82: 2.28, 106: 0}[y]; s.r(X(a), y-8, abs(w)*26, 15, c); s.t(X(a+abs(w))+5, y+4, f'{abs(w):.1f}', 12.5, c, 600)
    s.tt(0, 150, ['Worst values: motor detent 2.4, bushing seals 2.0, plates and', 'gear 0.3 N; can at friction 0.5. Typical: 3.3 N to overcome,', '5.3 N left over. All are estimates until measured.'], 12.5, head=0)
    s.tt(0, 204, ['**Seen in every cycle:** the spring opens the plates after each can,', 'so a weak spring shows as “not open within 3 s”.'], 12.5, head=0)
    x = 420; s.t(x, 12, 'Closing: what the spring costs the motor', 13.5, INK, 600); X2 = lambda f: x+76+f*14
    for f in (0, 10, 20): s.l(X2(f), 26, X2(f), 116, LG, 1); s.t(X2(f), 130, f'{f} N', 12, GR, 400, 'middle')
    s.l(X2(24), 22, X2(24), 116, BL, 2); s.t(X2(24)+5, 34, '24 N usable', 12.5, BL, 600)
    for y, l, a, b, m_ in ((46, 'typical', 7.5, 8, K['margin_03']), (78, 'worst', 11.63, 8.2, K['margin_worst'])): s.t(x+70, y+5, l, 12.5, INK, 400, 'end'); s.r(X2(0), y-8, a*14, 17, AM, AMD, 1); s.r(X2(a), y-8, b*14, 17, '#bfe0c8', GN, 1); s.t(X2(a/2), y+5, f'can {a:.1f}', 12, INK, 400, 'middle', 0); s.t(X2(a+b/2), y+5, f'spring {b:.1f}', 12, INK, 400, 'middle', 0); s.t(X2(24)+5, y+(18 if y == 46 else 5), f'{m_:.2f} times', 12.5, RD, 600)
    s.tt(x, 150, ['The rule of the design asks for 2.0. Without the spring it is 2.1', 'at worst. **The spring breaks the rule.** Ways out, calculated here:', '10 teeth in place of 14 on the pinion: **1.70** (tooth stress rises);', 'bushings without seals and a spring of 5.7 N: **1.37**; both: **1.92.**', 'To be decided after the friction has been measured.'], 12.5, head=0)
    x = 800; s.t(x, 12, 'Where the spring acts', 13.5, INK, 600)
    s.tt(x, 32, ['**On the rack: right.**', 'The magnet link carries', 'only the can: 12 N against', '3.8 N, 6.0 at worst: 2.0.'], 12.5, head=0); s.tt(x, 100, ['**On the plate: wrong.**', 'The link would carry the', 'spring too: 10.0 of 12 N,', '1.2 times. It would let go', 'without a hand.'], 12.5, head=0)
    ha = table(['Force on a hand between plate and can', 'Without links', 'With links and spring'], [('Closing, first 8.5 mm', '12 N, 0.5 s', '12 N, then open'), ('Lifting', '48 N for 1.05 s, held 1.5 s more', '12 N for 0.07 s, then 1 N'), ('Pressure, 12 mm finger, edge radius 1.5', '160 N/cm²', '40 N/cm²'), ('Power cut', '3.3 N stay (2.0 to 4.7)', 'none: plates open'), ('Pulling free by hand', '3.7 N motor off; 48 N motor on', '12 N, then 1 N')], (222, None, 146))
    br = table(['Brake of the wall lift', 'Sum'], [('Pull of can and cart', '7.2 N x 8 mm / 2π = 9.1 mNm, without any friction'), ('Holding', '500 mNm: 55 times'), ('Against the motor', 'motor at 0.5 A: 148 mNm; it cannot push through the brake'), ('Place, recommended', 'on the screw, not on the motor: a slipping coupler then does no harm. Room for it is not drawn'), ('Without the brake', 'friction and motor detent hold 3.2 to 4.0 times (estimate); on friction alone 0.8: slides, at worst 0.58 m/s')], (118, None))
    ts = table(['Bench test', 'Pass'], [('Spring opens the plates, driver off, 1000 cycles with a can', 'open within 3 s every time; force on a scale recorded'), ('Link lets go', '10 to 15 N, 10 pulls each; plate then moves with 2 N or less; seats again by itself'), ('24 V removed at 12, 18, 24 and 27 mm, full can and wet can', 'can back on the car or in the cart, plates open'), ('24 V removed on the lift, full can, at the top and half way', '10 stops, 1 hour, no creep')], (330, None))
    li = ul(['<b class="rd">New finding, to be solved with the spring:</b> nothing slows the plates when the spring drives them. By the sum they reach 0.5 to 0.9 m/s and hit the end blocks with 0.07 to 0.25 J; the motor opens them at 0.04 m/s with 0.3 mJ. The braking by the idle motor is not known yet. A damper or soft stops are needed.'])
    body = s.html() + f'<div class="row" style="margin-top:6px;gap:22px"><div style="width:500px">{ha}</div><div style="flex:1">{br}</div></div>' + sty(ts, margin_top='8px') + sty(li, margin_top='6px')
    return pageB('What Happens Without Power?', 'The spring is safe but not free: it takes a third of the motor’s reserve. These sums decide its size and place.', body,
        'Forces at the pinion. Friction, motor and link values from the pinch study of December 21; spring and brake sums made for this page. Moving mass 0.64 kg with the rotor. Nothing measured.')
