import io, json, math, os
from kit import *
from train import *
NUM = json.load(io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'numbers.json')))
def s1a():
    s = S(960, 352); k = .585; X = lambda m: 62 + (m + 1000)*k; y0 = 82
    rail(s, X(-1000), X(500), y0, GN)
    s.l(X(-1000), y0 - 14, X(-1000), y0 + 16, INK, 1.6); s.t(X(-1000), y0 - 20, 'rail cut', 12.5, INK, 400, 'middle')
    loco(s, X, k, y0, -450 - 120.5, ghost=1); car(s, X, k, y0, -803.5, ghost=1); s.t(X(-803.5), y0 - 24, 'train at the arm beam', 12.5, GR, 400, 'middle')
    for a in (-450, 450): arm_end(s, X, k, y0, a)
    s.t(X(-450) - 7, 12, 'barrier arm, up', 12.5, INK, 600, 'end'); s.t(X(450) - 7, 12, 'barrier arm, up', 12.5, INK, 600, 'end')
    car(s, X, k, y0, 0, load=1); loco(s, X, k, y0, 233)
    for b in (-120.5, -104.5, 104.5, 120.5): s.l(X(b), y0 - 30, X(b), y0 + 14, BL, 1.6)
    for a in (-450, 450): s.l(X(a) - 6, y0 + 14, X(a) - 6, y0 - 22, BL, 1.6)
    s.t(X(-112.5), y0 - 36, 'b1  b2', 12.5, BL, 600, 'middle'); s.t(X(112.5) - 2, y0 - 36, 'b3  b4', 12.5, BL, 600, 'middle')
    s.t(X(-450) - 8, y0 + 18, 'arm beam', 12.5, BL, 600, 'end'); s.t(X(450) - 12, y0 + 18, 'arm beam', 12.5, BL, 600, 'end')
    # speed chart: x = centre of the car
    yb, yt = 322, 128; V = lambda v: yb - (yb - yt)*v/110
    s.l(X(0), y0 - 60, X(0), yb, INK, 1.1, '7 3 2 3'); s.t(X(0), y0 - 66, 'mark', 13, INK, 600, 'middle')
    for v, t in ((0, '0'), (15, '15'), (50, '50'), (103, '103')): s.l(X(-1000), V(v), X(0) if v else X(20), V(v), LG if v else INK, 1); s.t(X(-1000) - 7, V(v) + 4, t, 12.5, INK, 400, 'end')
    s.t(X(-1000) - 40, yt - 8, 'speed, mm/s', 12.5, GR)
    for m in (-800, -600, -400, -200, 0): s.l(X(m), yb, X(m), yb + 4, INK, 1); s.t(X(m), yb + 17, str(-m), 12.5, INK, 400, 'middle')
    s.t(X(-1000) - 40, yb + 17, 'mm to go', 12.5, GR); s.t(X(-1000), yb + 30, 'centre of the car to the mark', 12, GR)
    pts = [(-1000, 103)] + [(-g, v) for t, g, v in NUM['trace']]; s.p('M' + 'L'.join(f'{X(a):.1f} {V(b):.1f}' for a, b in pts), GN, 2.6)
    for g in (803.5, 474, 249, 74, 8): s.l(X(-g), V(103 if g > 800 else 50 if g > 74 else 50 if g == 74 else 15), X(-g), yb, BL if g != 74 else GR, .9, '3 3')
    for n, g, v in ((1, 803.5, 103), (2, 474, 50), (3, 249, 50), (4, 74, 50), (5, 8, 15)): num(s, X(-g) - (6 if n == 5 else 0), V(v) - 14, n)
    s.t(X(-660), V(50) - 8, '50 mm/s (2 in/s)', 12.5, GN, 600); s.tt(X(-790) + 14, V(103) + 4, ['103 mm/s (4 in/s), 20 scale mph,', 'from the rail cut to the arm beam'], 12.5, GN, head=1)
    # zoom on the stop
    zx, zy, z = 662, 132, 7.0; Z = lambda m: zx + 84 + (m + 112.5)*z
    s.r(zx - 12, zy - 12, 308, 212, BG, LG, 1, 3); s.t(zx, zy + 5, 'The end of the car at rest, 12 times larger', 13, INK, 600)
    yy = zy + 92; rail(s, zx, zx + 284, yy + 22, GN); s.r(Z(-112.5 - 2.2), yy - 14, zx + 284 - Z(-114.7), 12, STEEL, INK, 1.1); s.r(Z(-114.7), yy - 4, zx + 284 - Z(-114.7), 9, DK)
    s.t(zx + 200, yy - 22, 'beer car', 12.5, INK, 400, 'middle')
    for b, n in ((-120.5, 'b1 clear'), (-104.5, 'b2 dark')): s.l(Z(b), yy - 34, Z(b), yy + 22, BL, 2); s.t(Z(b), yy - 40, n, 12.5, BL, 600, 'middle')
    s.r(Z(-112.5 - 6.4), yy + 34, 10.6*z, 9, GN); s.dim(Z(-120.5), yy + 60, Z(-104.5), yy + 60, '±8 mm (±0.3 in) allowed', zx + 84, yy + 74); s.l(Z(-112.5), yy - 18, Z(-112.5), yy + 64, INK, 1, '6 3 2 3')
    s.tt(zx + 158, yy + 39, ['99 % of simulated', 'stops: 6 mm short', 'to 4 mm past'], 12.5, GN, head=0)
    t = table(['', 'What the beam sees', 'To go', 'After', 'What the control does with it'], [
        ('1', 'Nose of the locomotive at the arm beam', '804 mm', '0 s', 'Orders 50 mm/s. The order needs 0.06 to 0.30 s through network, main computer, command station and decoder'),
        ('2', 'Nose passes b1', '474 mm', '6.0 s', 'Starts the clock: b1 to b3 is 225 mm, exactly one car length'),
        ('3', 'Nose passes b3', '249 mm', '10.5 s', 'True speed v = 225 mm / time. The set speed may be wrong by 30 % (allowance), the measured one by 1 to 2 %'),
        ('4', 'No beam: a timer runs out', '74 mm', '14.0 s', 'Orders 15 mm/s (0.6 in/s) when 16 mm + 0.33 s x v + v²/60 are left: 74 mm at 50 mm/s, 108 mm at 65 mm/s'),
        ('5', 'Tail of the car leaves b1', '8 mm', '17.5 s', 'Waits 0.1 s and orders speed 0. The car rolls 6 mm further, on average, and rests 2 mm before the mark'),
    ], (22, 236, 60, 50, None), num=(2, 3))
    b = f'''<div class="row" style="margin-top:7px;gap:26px"><div style="flex:1">{ul(['<b>Why the end of the car:</b> can and lift meet at the centre of the car. Lengths and coupler slack of the locomotive then do not count.', '<b>Why two beams 16 mm apart:</b> between them is right. If the next beam changes too, the car is 8 mm past and the track goes off.'])}</div>
<div style="flex:1">{ul(['<b>Why 15 mm/s:</b> at 20 mm/s 2 of 100 stops miss the ±8 mm, at 30 mm/s 36 of 100 (simulated).', '<b>From the other side:</b> mirrored, b4 stops the car. <b>Car in front:</b> one more step at 30 mm/s; the train stops when b2 (or b3) goes dark, then moves back and forth once to prove that beam.'])}</div></div>'''
    return page('How Does the Beer Car Stop at Its Mark?', 'Light beams see the ends of car and locomotive. The speed drops in two steps, 103 to 50 to 15 mm/s; the end of the car itself gives the stop order.', s.html() + '<div style="height:4px"></div>' + t + b,
        DET + 'Lengths to scale, car 225 mm (8.9 in) and locomotive 241 mm (9.5 in) long: estimates. Speed curve calculated for A, locomotive in front, braking at 80 mm/s². The control: zone controller beside the lift and main computer. Designed on paper, not tested. Four beams: recommended, see Decisions Required.')

def s1b():
    H = NUM; s = S(470, 262); e0, k = 118, 6.3; X = lambda e: e0 + (e + 12)*k
    s.t(0, 13, 'Where the car stops, 40,000 simulated arrivals for each creep speed', 13.5, INK, 600)
    s.r(X(-8), 34, 16*k, 200, '#e6f3ea'); s.t(X(0), 30, 'allowed ±8 mm', 12.5, GN, 600, 'middle')
    rows = ((10, '-8 to 0 mm', '99.8 %'), (15, '-6 to +4 mm', '100 %'), (20, '-5 to +10 mm', '97.8 %'), (30, '-3 to +26 mm', '64 %'))
    s.t(X(29) + 22, 30, 'in ±8', 12.5, GR, 600, 'middle')
    for i, (c, r, q) in enumerate(rows):
        yb = 82 + i*50; h = H[f'hist{c}']; bad = c != 15
        s.t(0, yb - 16, f'{c} mm/s', 13, INK if bad else GN, 600); s.t(0, yb - 1, '99 %: ' + r, 12, GR)
        for j, p in enumerate(h):
            m = j - 15
            if p > .0004 and m >= -12: s.r(X(m), yb - p*170, k - .7, p*170, GN if -8 <= m < 8 else RD)
        s.l(X(-12), yb, X(33), yb, GR, 1); s.t(X(29) + 22, yb - 6, q, 12.5, INK if bad else GN, 600, 'middle')
    s.l(X(0), 34, X(0), 234, INK, 1, '6 3 2 3')
    for m in (-8, 0, 8, 16, 24): s.t(X(m), 248, f'{m:+d}' if m else '0', 12.5, INK, 400, 'middle')
    s.t(X(28), 248, 'mm', 12.5, GR); s.t(X(-12) - 4, 261, 'short of the mark', 12, GR); s.t(X(8), 261, 'past the mark', 12, GR)
    bud = table(['From the end leaving b1 to rest, at 15 mm/s', 'Time', 'Distance, mm'], [
        ('Beam scan, two equal readings', '10 to 25 ms', '0.2 to 0.4'), ('Fixed wait: car nearer to the middle', '100 ms', '1.5'), ('Order: network, computer, station', '60 to 250 ms', '0.9 to 3.8'),
        ('Decoder in the locomotive reacts', '0 to 50 ms', '0 to 0.8'), ('Braking, v²/2a, a = 300 to 30 mm/s²', '', '0.4 to 3.8'), ('Sum, starting 8 mm before the mark', '', '<b>-5.0 to +2.3</b>'), ('Place of beam, edge of beam, tip of coupler', '', '±1 each'), ('Creep speed wrong by up to 30 %', '', 'to +7 in all, simulated')], (None, 84, 128), num=())
    ev = table(['Distance still to go, mm', 'near arm beam', 'b1', 'b2', 'near arm beam clear', 'b3', 'b4', 'stop event'], [
        ('Locomotive in front, car 225 mm: at A', '804', '474', '458', '338', '249', '233', 'b1 clears at 8'), ('&nbsp; the same at B', '834', '474', '458', '368', '249', '233', 'b1 clears at 8'),
        ('Car in front, car 225 mm: at A', '563', 'stays clear', 'goes dark at 8', '97', '217', '233', 'b2 goes dark at 8'), ('&nbsp; the same at B', '593', 'stays clear', 'goes dark at 8', '127', '217', '233', 'b2 goes dark at 8'),
        ('If a 200 mm car is used, locomotive in front: at A', '791', '449', '433', '350', '249', '233', 'b1 clears at 8')], (268, 88, 84, 92, 130, 60, 60, None))
    sp = table(['Speed order', 'Locomotive in front', 'Car in front'], [
        ('103 to 50 mm/s', 'near arm beam', 'near arm beam'), ('50 to 30 mm/s', 'not used', 'b3 dark, 217 mm to go'), ('to 15 mm/s', '16 + 0.33 v + v²/60 to go', 'near arm beam clear, or 4 s after b3'), ('to 0', 'b1 clears + 0.1 s', 'b2 dark + 0.1 s, then back and forth, 4 s'),
        ('Cut to beam to mark, A', '5.3 + 18 s', '5.3 + 20 s'), ('The same, 30 % slower', '7.6 + 25 s', '7.6 + 30 s')], (134, 156, None))
    b = f"""<div class="row" style="gap:24px">{s.html()}<div style="flex:1"><h2>How the ±8 mm are used up</h2>{bud}<div style="margin-top:7px">{ul(['<b>8 mm</b> comes from an older unloader. What cart and plates accept today is not known yet; to be named with the lift design.', '<b>If the lift pushes the car by 3 mm</b> while it works, 1.6 % of the visits lose their beam picture and stop; at 2 mm 0.1 %. Bench limit: 2 mm.'])}</div></div></div>
<div style="margin-top:7px"><h2>At which place each beam changes <span>(train from side 1; from side 2 mirrored: b4 for b1, b3 for b2)</span></h2>{ev}</div>
<div class="row" style="margin-top:9px;gap:24px"><div style="width:470px">{sp}</div><div style="flex:1"><h2>Where the creep formula comes from</h2>{ul(['<b>0.33 s x v:</b> distance during the slowest order, 25 + 250 + 50 ms.', '<b>v²/60:</b> braking distance at 30 mm/s². A locomotive that brakes more gently breaks the rule.', '<b>16 mm:</b> 8 mm to the stop beam and 8 mm of steady creep before it.'])}
<h2 style="margin-top:5px">What the bench has to prove</h2>{ul(['Creep steady at 10 to 20 mm/s, 20 runs without a stall; braking 30 mm/s² or more.', '50 whole arrivals for each of the four cases: all within ±8 mm.'])}</div></div>"""
    return page('How Does the Beer Car Stop at Its Mark? In Detail', 'The stop may miss by 8 mm. Creeping at 15 mm/s uses 6 mm of it; 20 mm/s uses more than all of it, and a slower creep costs time and may stall.', b,
        'Distance = speed x time, calculated. Simulation: 40,000 arrivals per line; set speed ±30 %, braking 30 to 300 mm/s², coupler slack 1 to 3 mm, all allowances of the design. Beams 104.5 and 120.5 mm from the mark for the 225 mm car, 92 and 108 mm for the 200 mm car. Nothing is measured.')
