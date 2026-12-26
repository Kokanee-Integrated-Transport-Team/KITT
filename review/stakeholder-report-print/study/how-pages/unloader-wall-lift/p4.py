from kit import *
H = -137.9; Z0 = 11.218
def scene(s, x0, z0, k, dz=0, full=0):
    """bottom end; local x from the hanger face, z above the seat"""
    m = M(s, x0 - H*k, z0 + Z0*k, k); q = lambda x, z: (H+x, Z0+z)
    return m, q
def bin_(m, q):
    m.pl([q(80, 2.29), q(112, 1.17), q(112, -.8), q(131.6, -.8), q(148, 15.6), q(156, 15.6), q(158, 13.6), q(158, -9), q(80, -9)], PLAS)
def page4a():
    s = S(960, 338); k = 2.22; m, q = scene(s, 330, 182, k); X = lambda x: m.X(H+x); Z = lambda z: m.Z(Z0+z)
    m.rail(Z0-86, Z0+80); m.cart(flat=1)
    # pegs, bar, arm
    m.bx(H-30, H+158, Z0-74, Z0-60, '#eceef1', '#9b9ca0', .9)
    m.bx(H+28, H+40, Z0-76, Z0-54, '#c9ccd2'); m.bx(H+31.6, H+36.6, Z0-84, Z0+9, STEEL)
    m.pl([q(27.1, -22), q(41.1, -22), q(41.1, 0), q(27.1, -.6)], '#fff', GR, .9, '3 2'); m.bx(H+31.6, H+36.6, Z0-54, Z0+9, STEEL)
    s.p(f'M{X(30.1):.1f} {Z(9):.1f}V{Z(11.2):.1f}A{4*k:.1f} {4*k:.1f} 0 0 1 {X(38.1):.1f} {Z(11.2):.1f}V{Z(9):.1f}Z', INK, 1.2, '#e0a030')
    bin_(m, q)
    m.can(H+40.1, Z0+33.1, 'none', AMD, '7 5'); m.can(H+56, Z0+36.16, 'none', AMD, '7 5'); m.can(H+118, Z0+32.3)
    p = [(40.1, 33.12)] + [(a, b) for _, a, b in N['pegs_open']['path']]; p = [z for i, z in enumerate(p) if i == 0 or z[0] < 55.95] + [(56, 36.16), (77, 35.4), (80, 34.9), (110, 33.4), (118, 32.3)]
    s.p('M' + 'L'.join(f'{X(a):.1f} {Z(b):.1f}' for a, b in p), AMD, 2)
    for n, a, b in ((1, 40.1, 33.1), (2, 56, 36.2), (3, 80, 34.9), (4, 118, 32.3)): s.c(X(a), Z(b), 9, BL, '#fff', 1.2); s.t(X(a), Z(b)+4.5, str(n), 12.5, '#fff', 600, 'middle', 0)
    s.ar(X(66), Z(-26), X(66), Z(-50), BL, 2.4); s.t(X(70), Z(-42), 'cart sinks its last 15 mm', 12.5, BL, 600)
    s.t(X(118), Z(12), 'can waiting', 13, INK, 600, 'middle', 0)
    s.dim(X(-55.1), 332, X(118), 332, '173 from the wall', X(84), 328); s.l(X(118), Z(-2), X(118), 336, GR, .9, '6 3 1 3'); s.l(X(-55.1), Z(-86), X(-55.1), 336, GR, .9)
    L = 0
    s.tt(L, 12, ['Cart at its lowest', 'floor 1.06 m above the', 'room floor in the model'], 12.5); s.lead(140, 9, X(2), Z(58))
    s.tt(L, 76, ['Step in the floor, 2.5 mm', 'holds the can on the way', 'down; it tips over here'], 12.5); s.lead(158, 73, X(56), Z(2.6))
    s.tt(L, 140, ['Two holes, 14 mm', '3 mm free all round the', 'pegs of 8 mm'], 12.5); s.lead(110, 137, X(28), Z(-10))
    s.tt(L, 204, ['Two pegs, fixed', 'M5 screws, 60 mm apart, 6 mm', 'on the wall side of the can’s', 'centre: this offset tips it'], 12.5); s.lead(178, 201, X(33), Z(-40))
    s.tt(L, 284, ['Bar and arms', 'clamped to the sides of the', 'rail; no holes in the wall'], 12.5); s.lead(158, 281, X(-20), Z(-67))
    R = 738
    s.tt(R, 12, ['Beam across the cart', 'dark: can still in the cart. Sees it', 'through a hole in each end wall'], 12.5, hc=BL); s.lead(R-6, 9, X(41), Z(43), BL)
    s.tt(R, 76, ['Beam across the tray', 'dark: can waiting. While it is dark', 'the next cart may not come down'], 12.5, hc=BL); s.lead(R-6, 73, X(119), Z(42), BL)
    s.tt(R, 140, ['Tray, fixed', 'falls 2° toward the room, then a', 'dip of 2 mm and a stop at 45°'], 12.5); s.lead(R-6, 137, X(140), Z(8))
    s.tt(R, 204, ['Light bar on the front', 'white: idle; red: cart moves, keep', 'clear; green: take the can;', 'flashing: fault'], 12.5); s.lead(R-6, 201, X(157), Z(2))
    t = table(['', 'What happens', 'How it works, with the sum', 'Proof'], [
        ('1', 'Cart sinks onto the pegs', 'The pegs do not move; the cart does. They meet the can 14.7 mm before the cart’s lowest position and hold it back', 'step count'),
        ('2', 'Can tips over the step', 'The can turns on the edge of the step: 16 mm out, 3 mm up. 2.6 N on both pegs. Done 5 mm before the lowest position', ''),
        ('3', 'Can rolls to the tray', 'The ledge falls 2° toward the room; gap 3 mm, step down 1.5 mm. 0.25 to 0.30 m/s at the stop', 'beam of the cart clear and beam of the tray dark, both'),
        ('4', 'Can waits, cart leaves', 'The cart goes up at once, 48 s, and is ready for the next can. The recipient takes the can from the front or above', 'tray beam clear for 5 s: taken; 120 s: reported')], (14, 146, None, 226))
    n1 = ul(['<b>Why a fixed tray:</b> no hand goes near a moving cart, a hand cannot load the cart (50 N on its front edge is 96 % of the wheels’ limit), and the cart need not wait for the recipient.'])
    n2 = ul(['<b class="rd">To be settled:</b> tray, pegs and light bar are a concept with sizes, no part is drawn for printing. The cart needs two holes, and its ledge must fall to the room: today it rises by 0.7 mm.'])
    body = s.html() + sty(t, margin_top='6px') + f'<div class="row" style="margin-top:6px;gap:26px"><div style="flex:1">{n1}</div><div style="flex:1">{n2}</div></div>'
    return pageA('How Does the Can Get from the Cart to the Hand?', 'Two fixed pegs push it out: the cart comes down over them, and the can rolls into a tray that never moves.', body,
        'Section through one peg, to scale, mm. Open cart, the present choice. Path and force recalculated for this page; speeds are estimates. Not constructed or tested.')
def page4b():
    s = S(960, 268); PO, PC = N['pegs_open'], N['pegs_closed']
    s.t(0, 12, 'Can’s centre while the cart sinks the last 15 mm', 13.5, INK, 600); x0, y0 = 40, 200; X = lambda r: x0+r*24; Y = lambda d: y0-d*8.4
    for d in (0, 5, 10, 15, 20): s.l(x0, Y(d), X(14.7), Y(d), LG, 1); s.t(x0-6, Y(d)+4, str(d), 12, GR, 400, 'end')
    s.t(0, Y(20)-8, 'mm', 12, GR)
    for P, c, l in ((PO, BL, 'open cart'), (PC, RD, 'closed cart')):
        s.p('M' + 'L'.join(f'{X(r):.1f} {Y(a-40.1):.1f}' for r, a, b in P['path'] if r <= P['tip']+.1), c, 2.2); s.p('M' + 'L'.join(f'{X(r):.1f} {Y(b-33.12):.1f}' for r, a, b in P['path'] if r <= P['tip']+.1), c, 1.6, dash='5 4')
        s.l(X(P['tip']), Y(0), X(P['tip']), Y(18.4), c, 1); s.t(X(P['tip'])-3, Y(18.9), f'tips at {P["tip"]:.1f}', 12, c, 600, 'end' if P is PO else 'middle')
    s.t(X(5.2), Y(11.5), 'outward', 12.5); s.t(X(4.6), Y(4.2), 'upward', 12.5)
    for r in (0, 5, 10, 14.7): s.t(X(r), y0+16, f'{r:g}', 12, GR, 400, 'middle')
    s.t(X(7.3), y0+31, 'mm since the pegs touched the can', 12, GR, 400, 'middle'); s.t(0, 254, '**Blue:** open cart. **Red:** closed cart, whose step is 3.8 mm high.', 12)
    # sprung peg + jam
    s.t(430, 12, 'Tray full, closed cart: can against the roof', 13.5, INK, 600); k = 1.42; m, q = scene(s, 486, 160, k)
    X2 = lambda x: m.X(H+x); Z2 = lambda z: m.Z(Z0+z)
    m.pl([q(0, 77.7), q(77, 77.7), q(77, 75.9), q(3, 75.9), q(3, -1.3), q(58, .6), q(58, 4.45), q(77, 3.79), q(77, 1.5), q(0, -3.4)], '#d9b1b1', INK, 1.1)
    bin_(m, q); m.can(H+118, Z0+32.3); m.can(H+52, Z0+42.8, '#fbdc9c', AMD)
    m.bx(H+31.6, H+36.6, Z0-60, Z0+9, STEEL); s.c(X2(34.1), Z2(11.2), 4*k, '#e0a030', INK, 1.1); m.bx(H+26, H+42, Z0-64, Z0-50, '#c9ccd2')
    z = -50
    while z < -8: s.l(X2(29.5), Z2(z), X2(38.7), Z2(z+3), GN, 1.6); s.l(X2(38.7), Z2(z+3), X2(29.5), Z2(z+6), GN, 1.6); z += 6
    s.t(X2(118), Z2(30), 'first can', 12.5, INK, 600, 'middle', 0); s.t(X2(52), Z2(44), 'second', 12.5, INK, 600, 'middle', 0)
    s.lead(700, 26, X2(60), Z2(76.6), RD); s.tt(706, 30, ['Second can meets the first', '0.6 mm before it would tip. It is', 'lifted to the roof 0.5 mm before', 'the lowest position.'], 12.5, hc=RD)
    s.tt(706, 104, ['Rigid pegs', '108 N of the motor act on the cart', 'as 6.4 Nm: 120 % of its limit.'], 12.5); s.tt(706, 162, ['Sprung pegs, recommended', '4 N preload, 0.25 N/mm: at most', '20 N, 1.2 Nm, 23 % of the limit,', 'at any motor current.'], 12.5, hc=GN); s.lead(700, 158, X2(39), Z2(-30), GN)
    s.tt(706, 238, ['The open cart has no roof here: the', 'second can leans on the first and', 'rolls out when that is taken.'], 12.5, head=0)
    lo = table(['Cart beam', 'Tray beam', 'Meaning after the push', 'What the lift does'], [('clear', 'dark', '<span class="gn">can is in the tray</span>', 'goes up, light bar green'), ('dark', 'clear', '<span class="rd">can is stuck in the cart</span>', 'stops, operator called: action still to be defined'), ('clear', 'clear', '<span class="rd">can is neither here nor there</span>', 'stops, operator looks on the floor: to be defined'), ('dark', 'dark', '<span class="rd">two cans</span>', 'must not happen: tray dark forbids the descent')], (62, 62, 186, None))
    ge = table(['Clearance, mm', 'Open cart', 'Closed cart'], [('Can tips after', '9.7 of 14.7', '12.7 of 14.7'), ('Can to roof, at its highest', 'open above; 13.2 to the roof edge', '5.2; 2.7 with a can 1 mm too big'), ('Force on both pegs', f'{PO["force"]:.1f} N', f'{PC["force"]:.1f} N; 3.2 N with friction 0.3'), ('Speed to jump the step', 'not known yet', '0.27 m/s; the lift runs at 0.03'), ('Cart to arms', '5 to 6 at each end', 'same')], (140, 134, None))
    li = ul(['<b>Who holds the next can:</b> the lift’s own board. While the tray beam is dark, or was not seen to change since the last can, the cart stays at the top with its can. The dispatcher is told “ready in ... s” and lets the next loaded train wait at A.', '<b>A cut wire reads “clear”</b> on this type of beam (Adafruit 2167, 3 mm). So “clear” counts only if the same beam was dark for the last can.', '<b>Load on the arms:</b> a can and a 20 N hand on the tray give 4.6 Nm at the clamps: 2 MPa in the arms, 1 to 2 mm of sag at the front (estimate). Four M5 screws in the slots of the rail.', '<b>To be measured before printing:</b> side play of the real cart, where the neck of the can begins (46 mm from the middle assumed; a peg stands at 30), and speed and current for the last 20 mm.'])
    body = s.html() + f'<div class="row" style="margin-top:8px;gap:22px"><div style="width:470px"><h2>What the two beams say together</h2>{lo}</div><div style="flex:1"><h2>The two carts compared</h2>{ge}</div></div>' + sty(li, margin_top='9px')
    return pageB('How Does the Can Get from the Cart to the Hand?', 'The pegs work with both designs of the cart. The case to design for is a tray that is still full.', body,
        'Drawing to scale. Curves calculated from the contact of peg, can and step, without friction. Closed cart (container): kept as an option for a second location.')
