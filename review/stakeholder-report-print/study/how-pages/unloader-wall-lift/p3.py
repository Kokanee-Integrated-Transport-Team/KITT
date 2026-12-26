from kit import *
def rail_sec(m, s0, s1):  # section on the screw axis: x from the wall face, s along the rail
    m.bx(-10, 0, s0, s1, '#e6e3da', 'none'); m.bx(0, 20, max(0, s0), min(1500, s1), '#cfd2d7'); m.bx(20, 40, max(0, s0), min(1500, s1), '#e9ebee', 'none'); m.s.l(m.X(40), m.Z(max(0, s0)), m.X(40), m.Z(min(1500, s1)), GR, .9, '4 3')
def cartp(m, top):  # carriage with plate top edge at s = top
    c = top-38.6; m.bx(24, 36, c-20, c+13, GN, INK, 1.1); m.bx(40.4, 46.4, top-77.15, top, STEEL); m.bx(46.4, 55.1, top-77.15-20.6, top-2, '#c4c8d0')
    for a in (1, -1): m.s.c(m.X(30), m.Z(c+a*30), 7.6*m.k, 'none', DK, 1.6)
def screw(m, a, b):
    m.bx(26, 34, a, b, STEEL)
    z = a
    while z < b-2: m.s.l(m.X(26), m.Z(z), m.X(34), m.Z(z+2), GR, .7); z += 4
def num(s, x, y, n, c=BL): s.c(x, y, 9, c, '#fff', 1.2); s.t(x, y+4.5, str(n), 12.5, '#fff', 600, 'middle', 0)
def page3a():
    s = S(960, 352)
    # elevation, true scale .2
    k = .196; X = lambda x: 72+x*k; Z = lambda h: 338-(h-880)*k
    s.r(X(-60), Z(2560), 60*k, 1680*k, '#e6e3da'); s.r(X(0), Z(2473), 40*k, 1500*k, '#cfd2d7', INK, 1); s.r(X(9), Z(963), 42*k, 48*k, '#5c6068', INK, 1)
    def cart(h, on): s.r(X(40), Z(h+82), 15*k, 95*k, STEEL, GR, .8); s.r(X(55), Z(h+72), 77*k, 92*k, '#f4f5f7', INK if on else GR, 1, 0, '' if on else '3 2'); s.c(X(95), Z(h+33), 33*k, AM if on else 'none', AMD, 1.1, '' if on else '3 2')
    cart(2411, 0); cart(1061, 1); cart(1760, 0)
    s.r(X(135), Z(2396), 210*k, 8*k*4, '#efe4cc', '#a08a5b', .9); s.t(X(150), Z(2396)-5, 'track', 12, GR); s.ar(X(200), Z(2300), X(200), Z(1230), BL, 2); s.t(X(215), Z(1760), '1350', 13, BL, 600); s.t(X(215), Z(1690), '46 s', 12.5, BL)
    for h, l in ((2473, '2473'), (1061, '1061'), (973, '973')): s.l(28, Z(h), X(-60), Z(h), GR, .8); s.t(0, Z(h)+4, l, 12.5)
    s.t(0, 12, 'The lift, mm above the floor', 13.5, INK, 600)
    for a in (150, 550, 950, 1350): s.r(X(0), Z(973+a)-3, 10, 6, DK)
    num(s, X(-30), Z(973+550), 6)
    # top end
    s.t(196, 12, 'Top end, cart parked', 13.5, INK, 600); m = M(s, 262, 288+1412*2.35, 2.35); T0 = 1412
    rail_sec(m, T0, 1500); s.r(m.X(-10), m.Z(1525), 10*m.k, 25*m.k, '#e6e3da'); screw(m, T0, 1519.5); cartp(m, 1492)
    s.r(200, m.Z(T0), 230, 60, '#fff')
    m.bx(0, 46.2, 1500, 1509, PLAS); m.bx(22, 38, 1504, 1509, '#fff', INK, 1.1); m.bx(21, 39, 1509, 1510, STEEL); m.bx(24, 36, 1510, 1511, STEEL); m.bx(17.5, 42.5, 1511, 1519, DK); m.bx(26, 34, 1519, 1520, STEEL)
    m.bx(46.2, 54.2, 1500, 1509, PLAS); m.bx(48.5, 52.5, 1497, 1517, STEEL); m.bx(47, 54, 1493, 1497, STEEL); m.bx(46.5, 54.5, 1490, 1493, RD, INK, 1); m.bx(40.4, 46.2, 1498, 1500, INK, 'none')
    # bottom end
    s.t(586, 12, 'Bottom end, cart at the pick-up', 13.5, INK, 600); b = M(s, 612, 226, 1.62)
    rail_sec(b, 0, 128); s.r(b.X(-10), b.Z(0), 10*b.k, 66*b.k, '#e6e3da'); screw(b, 19.5, 128); 
    b.bx(24, 36, 83.5, 116.5, GN, INK, 1.1); b.bx(40.4, 46.4, 64.85, 128, STEEL); b.bx(46.4, 55.1, 44.2, 128, '#c4c8d0')
    for a in (-1,): b.s.c(b.X(30), b.Z(103.4-30), 7.6*b.k, 'none', DK, 1.6)
    b.bx(0, 52, -10, 0, PLAS); b.bx(21, 39.5, 31.75, 40, PLAS); b.bx(22, 38, 31, 36, STEEL); b.bx(20.5, 39.5, 4.25, 29.25, DK); b.bx(40.4, 45.5, 0, 56.85, PLAS); b.bx(40.4, 45.5, 56.85, 58.85, INK, 'none'); b.bx(26.5, 33.5, -10, 4.25, STEEL); b.bx(8.85, 51.15, -58, -10, '#5c6068')
    s.t(b.X(30), b.Z(-36), 'motor', 12.5, '#fff', 600, 'middle', 0)
    # notes, numbered as in the table
    x = 436
    for n, y, l, p in ((5, 34, ['Collar and bearing', 'the screw hangs here'], (m.X(41), m.Z(1515))), (8, 74, ['Magnet catch', '8 x 3 magnet under a loose', 'steel screw'], (m.X(53), m.Z(1491.5))), (1, 132, ['Cart and hanger'], (m.X(52), m.Z(1470))), (2, 164, ['Plate and four wheels', 'in the channel of the rail'], (m.X(43.4), m.Z(1462))), (3, 212, ['Nut', 'two halves, no play'], (m.X(33), m.Z(1448))), (4, 252, ['Screw', '8 mm thick, 8 mm per turn'], (m.X(32), m.Z(1420)))):
        num(s, x, y-4, n); s.tt(x+14, y, l, 12.5); s.lead(x-11, y-4, *p)
    x = 736
    for n, y, l, p in ((None, 40, ['Rubber pads, 2 mm', '6 mm past each end position,', 'one each side of the screw'], (b.X(43), b.Z(58))), (None, 100, ['Lower bearing', 'only guides: the screw can rise', '0.5 mm in it'], (b.X(37), b.Z(33))), (7, 160, ['Coupler 5 to 8 mm', 'turns the screw, carries', 'nothing; lifts against the', 'bearing if the cart is blocked', 'below: still a pull'], (b.X(38), b.Z(18))), (7, 250, ['Motor NEMA 17, 48 mm', '0.5 A of 2.0 A; shaft up,', 'in a printed cover'], (b.X(50), b.Z(-20)))):
        if n: num(s, x, y-4, n)
        s.tt(x+(14 if n else 0), y, l, 12.5); s.lead(x-(11 if n else 6), y-4, *p)
    t = table(['', 'Path of the weight', 'How it works, with the sum', 'Load'], [
        ('1', 'Can, cart, plate, nut', '0.39 + 0.34 kg = 0.73 kg (from the parts list, not weighed)', '7.2 N'),
        ('2', 'Wheels', 'The can hangs in front of the rail, so the cart wants to tip: four wheels in the channel take it', '0.35 of 5.34 Nm'),
        ('3, 4', 'Nut and screw', 'One turn of the screw moves the nut 8 mm: 225 rpm x 8 mm = 30 mm/s, 400 motor steps per mm. The wheels stop the nut from turning', '0.019 Nm; motor gives 0.104'),
        ('5', 'Collar, bearing, rail', 'The screw hangs from the top, so it is always pulled straight. Pushed, a screw this thin would buckle at 44 N', '108 N at stall'),
        ('6', 'Wall', 'Eight brackets at four heights, one toggle bolt or screw each; the lift weighs 5 kg (estimate)', '6 N each'),
        ('7', 'Motor', 'Only turns. Speed ramps 0.7 s up and down; whole trip 1350 mm in 45.7 s', '0.5 A'), ('8', 'Magnet catch', 'Holds the empty cart (3.3 N) at the top with the motor off; the motor pulls it free at the next descent', '6 to 9 N')], (28, 134, None, 178))
    n1 = ul(['<b>Why a screw here, a belt at the loading lift:</b> the train has left before this trip starts, so its 46 s do not count for the stop. Without power and brake the cart runs down a screw at 0.58 m/s at worst (calculated); off a belt it falls, 5 m/s over the same height.'])
    n2 = ul(['<b class="rd">To be added:</b> a brake on the screw. This screw does not hold by itself: see What Happens Without Power?', '<b class="rd">Heights:</b> model with the track at 2.40 m. At 2.30 m, as planned, the cart floor ends at 0.96&nbsp;m.'])
    body = s.html() + sty(t, margin_top='5px') + f'<div class="row" style="margin-top:5px;gap:26px"><div style="flex:1">{n1}</div><div style="flex:1">{n2}</div></div>'
    return pageA('How Does the Wall Lift Carry the Can Down?', 'A motor at the bottom turns a hanging screw; a nut on the cart climbs or descends it. The rail on the wall guides the cart.', body,
        'Sections on the axis of the screw, to scale, mm. 3D model, 19 of 19 checks passed; not constructed. Loads calculated with estimated friction.')
def page3b():
    s = S(960, 262)
    s.t(0, 12, 'One round trip: speed of the cart', 13.5, INK, 600); x0, y0 = 40, 132; X = lambda t: x0+t*4.05; Y = lambda v: y0-v*2.4
    for v in (0, 10, 20, 30, 40): s.l(x0, Y(v), X(105), Y(v), LG, 1); s.t(x0-6, Y(v)+4, str(v), 12, GR, 400, 'end')
    s.t(4, Y(40)-12, 'mm/s', 12, GR); s.l(x0, Y(34), X(105), Y(34), RD, 1.2, '6 4'); s.t(X(105)-2, Y(34)-5, '34: limit of the program, 78 % of the speed at which the screw starts to whip', 12, RD, 400, 'end')
    td, tu = N['t_down'], N['t_up']; p = [(0, 0), (.7, 30), (td-.7, 30), (td, 0)]; o = td+5; q = [(o, 0), (o+.7, 30), (o+tu-6.6, 30), (o+tu-6, 8), (o+tu-.4, 8), (o+tu, 0)]
    for v in (p, q): s.p('M' + 'L'.join(f'{X(a):.1f} {Y(b):.1f}' for a, b in v), BL, 2.2)
    s.t(X(23), Y(12), 'down, 1350 mm: 45.7 s', 12.5, BL, 600, 'middle'); s.t(X(o+21.5), Y(12), 'up: 48.1 s, end at 8 mm/s', 12.5, BL, 600, 'middle'); s.t(X(td+2.5), Y(0)+30, 'can out, 5 s allowed', 12, AMD, 600, 'middle')
    for t in (0, 20, 40, 60, 80, 100): s.t(X(t), y0+15, f'{t} s', 12, GR, 400, 'middle')
    # chain
    s.t(0, 196, 'Along the rail: 1500 mm', 13.5, INK, 600); xx = 0
    for w, l, n, f in ((74, '56.85', 'stop post', PLAS), (30, '2', 'pad', DK), (36, '3', '', '#fff'), (36, '3', '', '#fff'), (76, '77.15', 'plate', STEEL), (148, '1350', 'travel', '#dfe3ff'), (36, '3', '', '#fff'), (36, '3', '', '#fff'), (30, '2', 'pad', DK)):
        s.r(xx, 206, w, 22, f, INK, 1); s.t(xx+w/2, 221.5, l, 12.5, '#fff' if f == DK else INK, 600, 'middle', 0); s.t(xx+w/2, 243, n, 12, GR, 400, 'middle'); xx += w
    for a in (140, 436): s.t(a, 243, 'switch', 12, GR, 400, 'middle'); s.l(a, 202, a, 232, BL, 1.8)
    s.t(0, 259, 'Each limit switch acts 3 mm past the end position, 3 mm before the pad. Bars not to scale.', 12, GR)
    # screw geometry
    R = 520; s.t(R, 12, 'Why does this screw not hold by itself?', 13.5, INK, 600) if 0 else None
    s.t(550, 196, 'The thread unrolled: a slope of 20°', 13.5, INK, 600)
    a = math.radians(20); x1, y1, L = 560, 252, 130; s.p(f'M{x1} {y1}H{x1+L}V{y1-L*math.tan(a):.1f}Z', INK, 1.3, '#eeeff1'); s.t(x1+L/2, y1-5, '22 mm', 12.5, INK, 400, 'middle', 0); s.t(x1+L+5, y1-18, '8 mm', 12)
    s.tt(738, 212, ['Slope: atan(8 / (7.0 x π)) = **20.0°**', 'Friction 0.10 to 0.20: **5.9° to 11.7°**', 'The slope is steeper: the nut slides.', 'It would hold only from friction 0.35 up.'], 12.5, head=0)
    s.tt(500, 34, ['**Whip:** a long thin shaft bends out sideways when its speed', 'meets its own natural frequency.', 'n = (π / 2 L²) x √(E / ρ) x d / 4 x 60', 'L = 1.40 m free, d = 5.5 mm core, steel 193 GPa, 7900 kg/m³', '**n = 327 rpm;** run at 225 = 69 %. Limit chosen: 80 % = 261 rpm.', 'So speed is limited by the screw, not by the motor. A finer thread', 'would need 450 or 900 rpm for the same 45 s: not possible.'], 12.5, head=0)
    V = N['screw']; r = lambda l: V[f'{l}_0.1'], 
    def row(l, tm, hold): a, b_, c = (V[f'{l}_{m}'] for m in ('0.1', '0.15', '0.2')); return (f'{l} mm' + (' (chosen)' if l == 8 else ''), f'{a["lead_ang"]:.1f}°', tm, f'{b_["up"]+5:.0f} mNm', f'{104.3/(b_["up"]+5):.1f}', f'{a["back"]:.1f} / {b_["back"]:.1f}' if a['back'] else 'none', hold)
    ld = table(['Travel per turn', 'Slope', '1350 mm at 225 rpm', 'Torque to lift', 'Motor / need', 'Pushes back with, mNm*', 'Without power, full can'], [row(2, '180 s', 'holds'), row(4, '90 s', 'holds, margin 2.6 on friction alone'), row(8, '45 s', '<span class="rd">0.8 to 1.0 on friction alone: not proven</span>'), row(10, '36 s', '<span class="rd">0.6 to 0.7</span>')], (100, 48, 104, 78, 76, 128, None))
    cu = table(['Motor current', 'Used for', 'Effect'], [('0.50 A', 'travel', '104 mNm usable; pushes 108 N if blocked'), ('0.30 A', 'finding the top switch', '65 N on the pads'), ('0.15 A', 'standing with a can', 'holds 63 mNm, 10 times the push back'), ('off', 'parked empty at the top', 'magnet 6 to 9 N against 3.3 N')], (82, 140, None))
    ts = table(['Bench test', 'Pass'], [('Travel, tape measure', '1000 ±2 mm, 1350 ±2 mm'), ('Speed, full can', 'no lost step at 30 mm/s: top switch within 2 mm of the count'), ('Power off, full can, 60 s, taps', 'no movement: decides about screw and brake'), ('20 round trips', '20 clean, motor at most 60 °C')], (176, None))
    ch = ul(['<b>Lost steps are found once per trip:</b> on the way up the top switch must come within 2 mm of the count; 40 mm without it: fault. Time limits: 62 s down, 64 s up.', '<b>Room to go faster:</b> 34 mm/s gives 40 s with no new part, if the real screw runs without whip.', '<b class="rd">Conflict to settle:</b> the lift program parks 3 mm below the top switch; the interlock needs both top switches pressed while the can rolls in.'])
    body = s.html() + sty(ld, margin_top='8px') + f'<div class="row" style="margin-top:9px;gap:24px"><div style="flex:1">{cu}</div><div style="flex:1">{ts}</div></div>' + sty(ch, margin_top='9px')
    return pageB('How Does the Wall Lift Carry the Can Down?', 'The screw decides everything: how fast the cart may travel, how hard the motor pushes, and whether the cart stays up without power.', body,
        '* At friction 0.10 / 0.15; bearings and nut add 5 mNm of friction (estimate). Calculated for 0.73 kg, recalculated for this page. Motor: half of its holding torque counted as usable.')
