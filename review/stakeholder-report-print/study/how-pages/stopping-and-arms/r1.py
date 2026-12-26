import math
from kit import *
from train import DET, STEEL, DK, num
def blade(s, X, Y, k, w, solid=1, PX=88, PZ=16):
    """blade seen across the track, pivot at the right; w = angle above horizontal"""
    a = math.radians(w); P = lambda r, t: (X(PX - r*math.cos(a) + t*math.sin(a)), Y(PZ + r*math.sin(a) + t*math.cos(a)))
    def quad(r0, r1, h, f, st=INK, sw=.8, dash=''): s.p('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in (P(r0, -h), P(r1, -h), P(r1, h), P(r0, h))) + 'Z', st, sw, f, dash)
    if not solid: quad(6, 113, 1.5, 'none', RD, 1, '5 4'); return P
    r, i = 113., 0
    while r > 61.01: q = max(61, r - 4.7); quad(q, r, 1.5, RD if i % 2 == 0 else '#fff'); r, i = q, i + 1
    quad(46, 61, 3, '#4c5058'); r = 46.
    while r > 7: q = max(6, r - 4.7); quad(q, r, 1.5, '#fff' if i % 2 else RD); r, i = q, i + 1
    return P
def r1a():
    s = S(960, 376); k = 2.42; X = lambda m: 176 + m*k; Y = lambda h: 338 - h*k
    s.l(X(-72), Y(-6), X(126), Y(-6), GR, 2); s.t(X(-72), Y(-6) + 16, 'shelf', 12.5, GR)
    for c in (0, -61): s.r(max(0, X(c - 16)), Y(-3), X(c + 16) - max(0, X(c - 16)), 3*k, STEEL, GR, .8); [s.r(X(c + q*8.25) - 2, Y(0), 4, 3*k, DK) for q in (-1, 1)]
    s.r(X(-22.5), Y(80), 45*k, 80*k, 'none', RD, 1.2, 0, '6 4'); s.tt(X(-19), Y(73), ['space for trains,', '45 x 80 mm', '(1.8 x 3.1 in)'], 12.5, RD, head=0)
    s.t(X(0), Y(-6) + 16, 'track at the lift', 12.5, INK, 400, 'middle'); s.t(X(-61) + 4, Y(4), 'next track', 12.5, GR, 400, 'middle')
    for x in (-31, 30): s.r(X(x) - 1, Y(8), 2.4, 14*k, INK)
    # hut and mast behind, shield
    s.r(X(73), Y(33), 30*k, 39*k, '#eceef3', GR, 1); s.r(X(71.5), Y(36), 33*k, 3*k, '#dcdfe6', GR, 1); s.r(X(82) - 2, Y(56), 5, 62*k, '#dcdfe6', GR, .8); s.c(X(82) + .5, Y(58.5), 5, '#2f7dff', INK, .8)
    R = 45*k; a0, a1 = math.radians(-5), math.radians(95); px, py = X(88), Y(16)
    s.p(f'M{px:.1f} {py:.1f}L{px - R*math.cos(a0):.1f} {py - R*math.sin(a0):.1f}A{R:.1f} {R:.1f} 0 0 1 {px - R*math.cos(a1):.1f} {py - R*math.sin(a1):.1f}Z', BL, 1.2, 'rgba(120,150,240,.13)')
    blade(s, X, Y, k, 75, 0); P85 = blade(s, X, Y, k, 85); P0 = blade(s, X, Y, k, 0)
    A = lambda r, w: (px - r*k*math.cos(math.radians(w)), py - r*k*math.sin(math.radians(w)))
    x1, y1 = A(84, 8); x2, y2 = A(84, 66); s.p(f'M{x1:.1f} {y1:.1f}A{84*k:.1f} {84*k:.1f} 0 0 1 {x2:.1f} {y2:.1f}', INK, 1.4, ex='marker-end="url(#m2f3034)" marker-start="url(#m2f3034)"')
    s.c(px, py, 10*k, '#c3c8cf', INK, 1.2); s.c(px, py, 3, INK)
    # beam at 10 mm
    s.l(X(-40), Y(10), X(62), Y(10), BL, 1.4, '7 3'); s.r(X(-43), Y(12.5), 7, 14, BL); s.r(X(62), Y(12.5), 7, 14, '#dfe1fb', BL, 1.2); s.r(X(-13), Y(14.5), 6, 6.5*k, RD)
    s.dim(X(22.5), Y(113), X(78.2) - 2, Y(113), '56', X(49), Y(113) - 5); s.l(X(22.5), Y(118), X(22.5), Y(80), GR, .8)
    s.dim(X(22.5), Y(62), X(43), Y(62), '20', X(32.7), Y(62) - 5)
    s.ar(X(112), Y(0), X(112), Y(128.6), INK, .9, 1); s.l(X(80), Y(128.6), X(115), Y(128.6), GR, .8); s.l(X(96), Y(0), X(115), Y(0), GR, .8); s.tt(X(112) + 6, 47, ['129', 'above rail'], 12.5, head=0)
    # labels
    s.tt(X(-72), 14, ['Down: 0°, tip 25 mm past the track centre'], 13); 
    L = 520
    for y, tx, ty, ls, c in ((14, X(79), Y(116), ['Blade, 113 x 3 x 1.2 mm (4.4 in)', 'red and white printed plastic, 0.5 g; up at 85°,', '“up” is lost at 75° (dashed)'], INK), (68, X(61), Y(48), ['Clear shield, radius 45 mm (1.8 in)', 'two fixed discs, 4 mm apart; the blade swings between', 'them: no finger comes nearer to the pivot'], BL), (122, X(84), Y(68), ['Bending neck, 15 x 6 x 0.5 mm', 'bends along the track when a train hits the blade'], INK), (162, px + 4, py - 3, ['Hub on the servo shaft, 88 mm (3.5 in) from the', 'track centre, 16 mm (0.6 in) above the rail'], INK), (202, X(66), Y(10), ['Arm beam, 10 mm above the rail', 'a tab on the lowered blade covers it: blade is there'], BL)):
        s.lead(L - 6, y - 4, tx, ty, c if c == BL else GR); s.tt(L, y, ls, 12.5, hc=c)
    # hub detail
    hx, hy = 520, 236; s.r(hx - 10, hy - 6, 450, 144, BG, LG, 1, 3); s.t(hx, hy + 12, 'Inside the hut: the servo pushes the arm up, but only a spring pulls it down', 13, INK, 600, halo=0)
    for i, (t1, t2, wh, wb) in enumerate((('Up: horn pushes the pin', '204 mNm at 5 V (calculated)', 42, 42), ('Down: horn goes ahead,', 'spring follows, 6 to 17 mNm', 4, 34))):
        cx, cy = hx + 98 + i*222, hy + 70
        b = math.radians(wb); h = math.radians(wh); s.c(cx, cy, 32, '#dfe2e8', INK, 1.2)
        s.l(cx - 32*math.cos(b), cy - 32*math.sin(b), cx - 72*math.cos(b), cy - 72*math.sin(b), RD, 6)
        pb = b - math.radians(28); s.c(cx - 23*math.cos(pb), cy - 23*math.sin(pb), 4.5, INK, INK)
        q = h - math.radians(50); s.l(cx, cy, cx - 27*math.cos(q), cy - 27*math.sin(q), BL, 6, ex='stroke-linecap="round"'); s.c(cx, cy, 3, '#fff', INK)
        if i: s.p(''.join(f'{"M" if j == 0 else "L"}{cx - (20 + (5 if j % 2 else -5))*math.cos(q + (pb - q)*(j + 1)/11):.1f} {cy - (20 + (5 if j % 2 else -5))*math.sin(q + (pb - q)*(j + 1)/11):.1f}' for j in range(10)), GN, 1.8)
        s.t(cx - 98, cy + 45, t1, 12.5, INK, 600, halo=0); s.t(cx - 98, cy + 59, t2, 12.5, INK, halo=0)
    s.t(hx + 138, hy + 66, 'blue: horn', 12.5, BL, halo=0); s.t(hx + 138, hy + 81, 'black: pin', 12.5, halo=0); s.t(hx + 360, hy + 66, 'green: spring', 12.5, GN, halo=0)
    t = table(['Movement', 'What acts on what', 'Time, force', 'Limit'], [
        ('Rise', 'The zone controller moves the set angle of the servo in small steps, 14° per second. The horn pushes the pin of the hub: a stiff drive', '6 to 7 s; 1.8 N at the tip, 4.5 N at the shield', '5 N (1.1 lbf)'),
        ('Lower', 'The horn runs ahead at 8.5° per second; hub and blade follow only by the pull of the spring. If the blade meets a hand, the horn goes on and the spring winds up', '10 to 11 s; 0.16 N at the tip, 0.39 N at the shield', '0.5 N (0.11 lbf)'),
        ('Stay', 'The servo has no power between two movements. The friction of its gears holds the arm, also in a power cut; the blade pulls with less than 1 mNm', 'must hold 10 mNm; to be tested', '1° of movement'),
        ('A train hits the blade', 'The neck bends by 90° along the track and springs back. The bent blade lies 32 mm from the track centre, outside the space for trains', '0.3 to 0.4 N on the train', '0.5 N')], (120, None, 224, 100))
    b = f'<div style="margin-top:6px">{ul(["<b>The arm does not stop a train.</b> The track without power does (see the page on the six stops). The arm shows that the section is closed, like a gate at a level crossing. <b>One arm stands at each end of the switched track,</b> 450 mm (18 in) from the mark at A, 480 mm (19 in) at B."])}</div>'
    return page('How Does a Barrier Arm Move Without Hurting Anyone?', 'A small servo lifts the blade directly, but lowers it only through a soft spring. A clear shield keeps fingers away from the pivot, where the force is highest.', s.html() + '<div style="height:3px"></div>' + t + b,
        DET + 'Section across the track, to scale, mm. Forces calculated from a seller’s servo figure (196 mNm at 4.8 V); no data sheet found, to be measured. Decided: four arms in Phase 1. Designed on paper.')
def r1b():
    s = S(452, 236); X = lambda r: 44 + r*3.2; Y = lambda f: 196 - f*17
    s.t(0, 13, 'Force of the blade at a distance r from the pivot', 13.5, INK, 600)
    s.r(X(0), Y(9.4), 45*3.2, 9.4*17, '#e4e8fb'); s.tt(X(3), Y(8.7), ['behind the', 'shield'], 12.5, BL, head=0)
    for f in (0, 2, 4, 6, 8): s.l(X(0), Y(f), X(122), Y(f), INK if f == 0 else LG, 1); s.t(X(0) - 6, Y(f) + 4, str(f), 12.5, INK, 400, 'end')
    for r in (0, 20, 45, 61, 88, 113): s.t(X(r), 211, str(r), 12.5, INK, 400, 'middle'); s.l(X(r), 196, X(r), 200, INK, 1)
    s.t(0, 30, 'N', 12.5, GR); s.t(X(122), 226, 'r, mm', 12.5, GR, 400, 'end')
    pt = lambda m, a: 'M' + 'L'.join(f'{X(r):.1f} {Y(m/r):.1f}' for r in range(a, 114)); s.p(pt(204, 22), RD, 2.4); s.p(pt(17.6, 6), GN, 2.4)
    s.l(X(45), Y(5), X(122), Y(5), RD, 1.4, '5 4'); s.t(X(122), Y(5) - 6, 'limit up, 5 N', 12.5, RD, 600, 'end'); s.l(X(45), Y(.5), X(122), Y(.5), GN, 1.4, '5 4')
    s.c(X(45), Y(4.53), 4, RD, '#fff'); s.t(X(43), Y(4.53) + 14, '4.5', 13, RD, 600, 'end'); s.c(X(113), Y(1.8), 4, RD, '#fff'); s.t(X(113), Y(1.8) - 9, '1.8', 13, RD, 600, 'middle')
    s.t(X(66), Y(3.1) - 12, 'up = 204 mNm / r', 12.5, RD, 600); s.t(X(60), Y(.5) - 9, 'down = 17.6 mNm / r, limit 0.5 N', 12.5, GN, 600)
    c = table(['Arm at', 'Tip from the track centre', 'Tip height', 'Free of the train space', 'Free of a can'], [
        ('0°, down', '25 mm past it', '16', 'closed; 13.5 to the next track', '3 to a can there'), ('75°, “up” lost', '59', '125', '36 (1.4 in)', '26'), ('85°, up', '78', '129', '56 (2.2 in)', '45'), ('Shield', '43', '61', '20 (0.8 in)', '10')], (80, 138, 66, 168, None))
    calc = ul(['<b>Up:</b> 2.0 kgf·cm = 196 mNm at 4.8 V (seller), raised to 5 V: 204 mNm. At the shield 204 / 45 = 4.5 N, 9 % below the limit. At 20 mm it would be 10 N: hence the shield. A stronger servo needs a larger one.',
        '<b>Down:</b> spring 6 mNm at rest, 17 mNm wound by 85°, blade 0.6 mNm (estimate): 17.6 / 45 = 0.39 N, the weight of 40 g.',
        '<b>Neck:</b> M = E·I·φ/L = 2,000 x 0.0625 x 1.571 / 15 = 13 N·mm (PETG, E assumed). On the train 34.5 mm out: 0.38 N. Strain 0.5 x 1.571 / 30 = 2.6 %. Bend radius 9.5 mm.',
        '<b>Switches on the hub:</b> “down” closes below 3°, “up” from 75°. Rising, “up” closes after 88 % of the way.'])
    pr = table(['Part of one arm', 'Size, mm'], [('Blade in two colours, stripes 4.7', '113 x 3 x 1.2'), ('Hub with cams, stops, pin hole', 'Ø 20 x 12'), ('Shield discs, clear, 2', 'radius 45 x 1'), ('Hut over servo and hub', '34 x 30 x 36'), ('Mast; dummy mechanism', 'Ø 3 x 60; 8 x 8 x 12'), ('Catch edges beside the track, 2', '150 x 2 x 12'), ('Red pin, holds a faulty arm up', 'Ø 3 x 25'), ('Servo, turnout type (Adeept AD002)', '8 in hand')], (270, None))
    fs = table(['Like a Canadian crossing gate', 'Full size', 'Here'], [('Mast to tip', '11.6 m at most', '113 mm = 9.8 m'), ('Height when down', '1.1 to 1.4 m', '16 mm = 1.4 m'), ('Stripes', '406 mm', '4.7 mm = 406 mm'), ('Lamps on the arm', '3 red; tip steady', 'same, 6, 22, 38 mm from the tip'), ('Flashes per minute', '45 to 65', '55'), ('Down; up', '10 to 15 s; 6 to 12 s', '10 s; 6 s'), ('Counterweight', 'balances the arm', 'dummy, under 0.1 g')], (190, 130, None))
    te = ul(['<b>Holding:</b> servo without power, three angles, 10 mNm and taps: less than 1°. If it fails, the servo is rejected.', '<b>Force:</b> up 5 N and down 0.5 N or less at tip and shield; a 12 mm test finger does not reach the blade inside 45 mm.', '<b>Time:</b> 200 strokes, cold and warm, supply 11.4 and 12.6 V: up in 6 to 7 s, down in 10 to 11 s.', '<b>Life:</b> 5,000 cycles, then holding and force again. <b>Power on and off</b> 20 times: less than 2°.', '<b>Catch edges:</b> a full can rolled off a car 10 times to each side is caught.'])
    b = f'''<div class="row" style="gap:24px"><div>{s.html()}</div><div style="flex:1"><h2>How the values arise</h2>{calc}</div></div>
<div class="row" style="gap:24px;margin-top:2px"><div style="width:570px"><h2>Clearances, mm</h2>{c}<div style="margin-top:4px;color:#6c6d6f">Tip = 88 - 113 cos φ from the track centre and 16 + 113 sin φ high; train space 22.5 to each side, can Ø 66.</div></div><div style="flex:1"><h2>What the bench has to prove</h2>{te}</div></div>
<div class="row" style="gap:24px;margin-top:10px"><div style="width:440px">{pr}</div><div style="flex:1">{fs}</div></div>'''
    return page('How Does a Barrier Arm Move Without Hurting Anyone? In Detail', 'Force = torque / distance. The shield begins where the rising blade stays under 5 N; the spring keeps the falling blade under 0.5 N everywhere outside it.', b,
        'Full size: Transport Canada, Grade Crossings Standards, 2014; counterweight: Siemens S-20 manual. Not known yet: holding torque, stall current and voltage range of the servo; true size of can and car. The limits 5 N and 0.5 N are set by the owners, not by a standard.')
