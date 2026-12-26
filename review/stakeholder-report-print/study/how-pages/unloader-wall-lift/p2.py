from kit import *
RP, RT, RR = N['roll_path'], N['roll_t'], N['roll']; XC = lambda x: x-193
def page2a():
    s = S(960, 350); m = M(s, 660, 272, 2.5); X, Z = m.X, m.Z
    m.shelf(-57.8, 44, 8); m.rail(-16, 73); m.bx(-193, -146.8, 73, 82, PLAS); m.bx(-175.5, -150.5, 84, 92, STEEL); m.bx(-172, -154, 82, 84, STEEL)
    m.cart(); m.bx(-57.6, -24.5, -4, 18, PLAS); m.car(); m.plates(29.5)
    for x, z in ((-1.65-3.75, 54.67), (-58, 51.08)): m.can(x, z, 'none', AMD, '7 5')
    s.add(f'<circle cx="{X(-97.8):.1f}" cy="{Z(44.34):.1f}" r="{33.1*2.5:.1f}" fill="{AM}" fill-opacity=".92" stroke="{AMD}" stroke-width="1.6"/>')
    s.p('M' + 'L'.join(f'{X(XC(x)):.1f} {Z(z):.1f}' for t, x, z in RP if t < .47), AMD, 2, ex=''); s.c(X(-97.8), Z(44.34), 3, GR, GR)
    for t, n in ((0, 1), (.27, 2), (RT['front edge of cart']+.02, 3), (RT['step'], 4), (RT['pad'], 5)):
        p = min(RP, key=lambda q: abs(q[0]-t)); yy = Z(p[2]) - (15 if n in (2, 4) else 0); s.c(X(XC(p[1])), yy, 9, BL, '#fff', 1.2); s.t(X(XC(p[1])), yy+4.5, str(n), 12.5, '#fff', 600, 'middle', 0)
    s.t(X(-113), Z(28), 'can at rest', 13, INK, 600, 'middle', 0); s.l(X(-60.9), Z(14), X(-60.9), 344, RD, .9); s.l(X(-57.6), Z(-5), X(-57.6), 344, RD, .9); s.t(X(-55), Z(-17), 'gap 3.3 as drawn, 5.3 to be set', 12.5, RD); s.lead(X(-56), Z(-15.6), X(-59.2), Z(-15.6), RD)
    # chain across
    y = 340
    for a, b, t in ((-193, -137.9, '55.1'), (-137.9, -60.9, 'cart 77'), (-57.6, 0, '57.6')): s.dim(X(a), y, X(b), y, t)
    s.dim(X(-193), y-17, X(-153), y-17, 'rail 40'); 
    for a in (-193, -137.9, 0): s.l(X(a), y-8, X(a), y+5, GR, .9)
    s.l(X(0), Z(-3), X(0), y, GR, .9, '6 3 1 3'); s.t(X(3), y+4, 'track centre, 193 from the wall', 12.5)
    L = 0
    s.tt(L, 12, ['Screw hangs here', 'from a collar on a', 'bearing (see the', 'wall lift pages)'], 12.5); s.lead(98, 9, X(-164), Z(90))
    s.tt(L, 84, ['Foam pad, 4 mm', 'on the back wall'], 12.5); s.lead(98, 80, X(-133), Z(42))
    s.tt(L, 130, ['Hanger', 'joins the cart to the', 'carriage plate; four', 'wheels in the rail'], 12.5); s.lead(98, 133, X(-142), Z(20))
    s.tt(L, 202, ['Floor falls 2°', 'toward the wall and', 'holds the can on', 'the pad'], 12.5); s.lead(98, 198, X(-117), Z(10.4))
    R = 790
    s.tt(R, 12, ['Path of the can’s centre', 'calculated: rolling, friction and', 'bounce, in steps of 0.02 ms'], 12.5, hc=AMD); s.lead(R-6, 9, X(-28), Z(52.6))
    s.tt(R, 76, ['Can seen here by', 'a light beam along its axis and', 'a lever in the cart floor: only', 'both together count as “in”'], 12.5, hc=BL)
    s.tt(R, 156, ['Landing, +18, level', 'the plate has slid away from it', 'by 29.5 mm; the can bridges', 'the edge of the plate'], 12.5); s.lead(R-6, 152, X(-45), Z(18))
    s.tt(R, 236, ['Front edge of the cart, +15', '3.0 mm lower than the landing:', 'the can always steps down'], 12.5); s.lead(R-6, 232, X(-62), Z(14.8))
    f = lambda k: f'{RT[k]:.2f} s'
    t = table(['', 'What happens', 'How it works, with the sum', 'After', 'Speed'], [
        ('1', 'Can tips over the wall edge', 'The plate falls 7.2° toward the wall; the can rolls 22 mm down it. The room edge stays 3 mm higher, so it cannot roll back', f('plate rear'), ''),
        ('2', 'Crosses the landing', 'Level, 30 mm long. Cheeks at both ends, 140 mm apart, guide the can of 123 mm', f('landing end'), '0.25 m/s'),
        ('3', 'Crosses the gap', 'The can is 66 mm across, the gap 3 to 10 mm: it cannot fall in. It must step down 1 to 5 mm; a step up of 3 mm would stop it', f('front edge of cart'), '0.25 m/s'),
        ('4', 'Drops into the cart', 'Ledge 21 mm long, then a step of 2.5 mm down to the floor. In all the centre sinks 10.3 mm: 3.83 N x 10.3 mm = 40 mJ', f('step'), ''),
        ('5', 'Stops on the pad', '27 N for a few ms. Rolls back 5 mm, then settles. To get out again it would have to roll 37 mm and climb 3 mm', f('pad') + ', at rest 1.07 s', '0.38 m/s')], (14, 154, None, 122, 62))
    n1 = ul(['<b>Why gravity:</b> no third drive and no moving part at the hand-over. The unloader needs only one motor for grip, lift and throw.', '<b>Why the cart must be there first:</b> it is the only floor behind the landing. The plates close only if two separate proofs say “cart at the top” and “cart empty”.'])
    n2 = ul(['<b class="rd">To be settled:</b> track 195 mm from the wall, not 193 as drawn: the gap may be larger without harm, but only 1 mm smaller.', '<b class="rd">To be settled:</b> the lever in the cart floor is required by the interlock, but not drawn in the cart yet.'])
    body = s.html() + sty(t, margin_top='6px') + f'<div class="row" style="margin-top:6px;gap:26px"><div style="flex:1">{n1}</div><div style="flex:1">{n2}</div></div>'
    return pageA('How Does the Can Get into the Cart?', 'By gravity: it rolls off the plate, over a fixed landing and into the waiting cart, 10 mm down in all. It is at rest after approximately one second.', body,
        'Section across the track, to scale, mm; heights above the top of rail. Times and speeds: roll model, run again for this page, not tested.')
def page2b():
    s = S(960, 262)
    s.t(0, 12, 'Seen from above: what if the car stops beside its mark?', 13.5, INK, 600)
    k = 1.42; cx, cy = 300, 142; P_ = lambda x, y: (cx + x*k, cy - y*k)
    def b(x0, x1, y0, y1, f, st=INK, sw=1.1, dash=''): a, c = P_(x0, y1); s.r(a, c, (x1-x0)*k, (y1-y0)*k, f, st, sw, 0, dash)
    b(-203, -193, -84, 84, '#e6e3da', 'none'); b(-193, -153, -40, 40, '#cfd2d7'); b(-152.6, -146.6, -38.6, 38.6, STEEL); b(-146.6, -137.9, -39, 39, '#c4c8d0')
    b(-137.9, -60.9, -74, 74, '#f4f5f7'); b(-134.9, -60.9, -71.5, 71.5, '#fff', GR, .9); b(-57.6, -24.5, -84, 84, PLAS); b(-18, 18, -84, 84, '#e6e7ea', GR, .9)
    b(-97.8-33.1, -97.8+33.1, -61.5, 61.5, AM, AMD, 1.4); b(-33.1, 33.1, -55.5, 67.5, 'none', RD, 1.5, '6 4')
    for a in (1, -1): b(-50, -20, a*72-2 if a > 0 else -74, 74 if a > 0 else -70, ORA)
    s.t(*P_(-97.8, 3), 'can', 13, INK, 600, 'middle', 0); s.t(*P_(-97.8, -9), '123 long', 12.5, INK, 400, 'middle', 0); s.t(*P_(0, -4), 'car 6 mm', 12.5, RD, 600, 'middle'); s.t(*P_(0, -15), 'off its mark', 12.5, RD, 400, 'middle')
    s.dim(*P_(-68, -71.5), *P_(-68, 71.5), ''); s.t(P_(-68, 0)[0]+5, P_(0, -44)[1], '143', 12.5, INK, 600)
    s.t(*P_(-173, 0), 'rail', 12.5, INK, 400, 'middle', 0)
    s.tt(356, 40, ['Cart: 143 mm inside', '10 mm free at each end of the', 'can; still 8.4 mm if the can is', 'turned by 3°. Needed: 7 mm'], 12.5); s.lead(352, 36, *P_(-75, 71.5))
    s.tt(356, 116, ['Cheeks on the wall plate', '140 mm apart: the can may lie', '8.5 mm off before they touch'], 12.5, hc='#a5671a'); s.lead(352, 112, *P_(-24, -72)) if 0 else s.lead(352, 112, *P_(-21, 72))
    s.tt(356, 178, ['Tighter cart, 133 mm, as first', 'drawn: 5.0 mm free, so a can', '6 mm off met its end wall. The', 'cart was made 10 mm longer;', 'the check is to be run again'], 12.5)
    # speed chart
    x0, y0 = 610, 214; XX = lambda x: x0 + (188-x)*3.5; YY = lambda v: y0 - v*420
    s.t(x0-30, 12, 'Speed of the can on its way', 13.5, INK, 600)
    for v in (0, .1, .2, .3, .4): s.l(x0, YY(v), x0+330, YY(v), LG, 1); s.t(x0-6, YY(v)+4, f'{v:.1f}', 12, GR, 400, 'end')
    s.t(x0-34, YY(.4)-10, 'm/s', 12, GR); q = [p for p in RP if p[0] < RT['pad']+.001]
    pts = [(q[i][1], math.hypot(q[i+1][1]-q[i-1][1], 0)/(q[i+1][0]-q[i-1][0])/1000) for i in range(1, len(q)-1)]; pts = [(x, sum(v for _, v in pts[max(0, i-4):i+5])/len(pts[max(0, i-4):i+5])) for i, (x, _) in enumerate(pts)]
    s.p('M' + 'L'.join(f'{XX(x):.1f} {YY(v):.1f}' for x, v in pts), AMD, 2.2)
    for x, l, a in ((165.6, 'plate ends', 1), (135.4, 'landing ends', 0), (111.1, 'step', 1), (95.2, 'pad', 0)): s.l(XX(x), YY(0), XX(x), YY(.42), GR, .9, '4 3'); s.t(XX(x)-4, YY(.42)-4, l, 12, GR, 400, 'middle')
    for x in (180, 160, 140, 120, 100): s.t(XX(x), y0+16, str(x), 12, GR, 400, 'middle')
    s.t(x0+165, y0+33, 'centre of the can, mm from the wall', 12, GR, 400, 'middle')
    so = table(['Set out on site', 'Set', 'Accept', 'If outside'], [('Gap, landing to cart', '5.3 mm', '2.3 to 10.3', 'under 2: cart rubs; to 23: rolls, but ends unguided'), ('Cart edge below landing', '3.0 mm', '1 to 5', '3 above: can stops. 8 below: cart is hit too hard'), ('Track centre to wall', '195 mm', '192 to 200', 'moves the gap by the same amount'), ('Rail end above shelf', '77 mm', '75 to 79', 'moves the cart edge by the same amount'), ('Rail to unloader, along', '0', '±1 mm', 'cart end wall in the can’s way'), ('Square to the wall', '0', '1 mm in 133', 'gap differs at the two ends'), ('Notch in the shelf', '156 x 135', 'as drawn', 'cart must pass with 4 mm at each end')], (132, 60, 72, None))
    ck = table(['Check that failed', 'Finding', 'Now'], [('Can 6 mm off', 'met the end wall of the cart', 'cart lengthened, not checked again'), ('Bump on the cart', '3.25 Nm at most; 4.54 Nm with the edge 5 mm low: 85 % of the seller’s 5.34 Nm', 'keep the edge near 3 mm; test'), ('Shelf notch', '170 x 138 cut away the wood under two screws', 'smaller notch'), ('Ceiling', 'arm on the cart roof 17 to 23 mm too high at 2.74 m, rail at 2.64 m; neither measured', 'arm removed'), ('Towers at the top', 'overlap the sensor brackets', 'towers dropped')], (98, None, 128))
    body = s.html() + f'<div class="row" style="margin-top:6px;gap:24px"><div style="flex:1"><h2>Tolerances for setting out</h2>{so}</div><div style="width:462px"><h2>Fit check: 10 of 15 points passed, 5 failed</h2>{ck}</div></div>' + sty(ul(['<b>Energy left to push a can straight:</b> 13 mJ at the landing. Two printed guide wings, 130 mm apart, would use 6 mJ of it to move a can 6 mm to the middle; with the longer cart they are a reserve only.', '<b>Bench test:</b> full, empty and dented cans; car 3 and 6 mm off its mark; can turned 3°; gap at 2.3 and 10.3 mm. Pass: at rest on the pad each time, seen by both sensors.', '<b>Not known yet:</b> stiffness and bounce of the pad and the cart. 20 to 200 N/mm was assumed; a pad twice as springy lets the can roll back 14 mm, still inside.']), margin_top='8px')
    return pageB('How Does the Can Get into the Cart?', 'The hand-over has room for errors across the track and in height. Along the track the cart had to grow.', body,
        'Plan to scale, mm. Speeds, forces and energy: roll model. Fit check of December 23 and 24, on the 3D model; nothing measured.')
