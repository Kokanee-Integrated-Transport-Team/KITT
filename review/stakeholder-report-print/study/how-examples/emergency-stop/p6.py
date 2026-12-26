# page: where the stopping times come from
from kit import *
import math
C, V0, VM = 470e-6, 24, 4.75
def make():
    s = S(); t, l = s.t, s.l
    X0, K = 252, 2.36; X = lambda ms: X0 + ms*K
    t(0, 62, 'Time from the press until the power is gone', 14, INK, 600)
    # k: s safety relay, r relay, x extra time of a relay with coil protection, c capacitors, b brake; last item: limit of the design or None
    G = [('Stop at A', [('track at A dead', [('s', 20), ('r', 10), ('x', 40)], None, '30 to 70 ms'), ('motor driver without supply', [('s', 20), ('c', 43)], 100, '63 of 100 ms'), ('brake closed', [('s', 20), ('b', 50)], 100, '70 of 100 ms')]),
         ('Hatch stop', [('hatch track dead', [('s', 20), ('r', 10)], None, '30 ms'), ('all track dead', [('s', 20), ('r', 10), ('s', 20), ('r', 10), ('c', 100)], 200, '160 of 200 ms')]),
         ('Master stop', [('brakes closed', [('s', 20), ('r', 10), ('b', 50)], 100, '80 of 100 ms'), ('hatch track dead, second path', [('s', 20), ('r', 10), ('r', 10)], 50, '40 of 50 ms'), ('all track dead', [('s', 20), ('s', 20), ('r', 10), ('c', 100)], 250, '150 of 250 ms')]),
         ('Track stop', [('all track dead', [('s', 20), ('r', 10), ('c', 100)], 200, '130 of 200 ms')])]
    y = 88; top = y-6
    n = sum(len(g[1]) for g in G); bot = top + n*18 + 3*4 + 2
    for ms in range(0, 251, 50): l(f'M{X(ms):.1f} {top}V{bot}', LG, 1); t(X(ms), top-4, f'{ms} ms' if ms else '0', 12, GR, 400, 'middle')
    for g, rows in G:
        t(0, y+9, g, 12.5, INK, 600)
        for nm, bars, lim, lab in rows:
            t(X0-8, y+9, nm, 12, INK, 400, 'end'); p = 0
            for k, d in bars:
                f, c, tc = {'s': (BL, BL, '#fff'), 'r': (INK, INK, '#fff'), 'x': ('#fff', INK, INK), 'c': (LG, GR, INK), 'b': ('#fff', INK, INK)}[k]
                s.r(X(p), y-3, d*K, 14, f, '#fff' if k in 'sr' else c, 1, dash='3 2' if k == 'x' else '')
                t(X(p+d/2), y+8.3, {'c': f'capacitors, up to {d}', 'b': 'brake springs, 50', 's': str(d), 'r': str(d), 'x': 'coil protection'}[k], 12, tc, 400, 'middle', 0); p += d
            if lim: l(f'M{X(lim):.1f} {y-5}V{y+13}', RD, 2.4)
            t(X(lim or p)+5, y+9, lab, 12, INK); y += 18
        y += 4
    lx = 868
    for i, (f, c, a) in enumerate(((BL, BL, 'safety relay'), (INK, INK, 'relay'), (LG, GR, 'capacitors'), ('#fff', INK, 'brake'))): s.r(lx, 84+i*18, 14, 11, f, c, 1); t(lx+20, 94+i*18, a, 12)
    l(f'M{lx+7} 156V168', RD, 2.4); t(lx+20, 166, 'allowed limit', 12)
    # ---- how a coil and a capacitor delay the stop
    py, ph = 306, 104; base = py+ph
    def axes(x, w, head, xt, yt, xs, ys, un):
        t(x, py-26, head, 14, INK, 600); t(x, py-10, un, 12, GR); l(f'M{x+34} {py-4}V{base}H{x+34+w}', INK, 1.4)
        for v, tx in xt: l(f'M{x+34+v*xs:.1f} {base}v4', INK, 1.2); t(x+34+v*xs, base+16, tx, 12, GR, 400, 'middle')
        for v, tx in yt: l(f'M{x+34} {base-v*ys:.1f}h-4', INK, 1.2); t(x+27, base-v*ys+4, tx, 12, GR, 400, 'end')
    xs, ys = 62, 96
    axes(0, 246, 'Coil current of the brake after the cut', ((0, '0'), (1, '1'), (2, '2'), (3, '3'), (3.56, '')), ((0, '0'), (.5, '0.25'), (1, '0.50')), xs, ys, 'A')
    for vd, c in ((.7, GR), (24.7, BL)):
        end = math.log(1+V0/vd); r = vd/V0; pts = [(end*i/40, max(0, (1+r)*math.exp(-end*i/40)-r)) for i in range(41)]
        l('M' + 'L'.join(f'{34+a*xs:.1f} {base-b*ys:.1f}' for a, b in pts), c, 2.2)
    t(34+1.0*xs, base-58, 'plain diode: zero after 3.6 L/R', 12, GR); t(34+.55*xs+2, base-80, 'diode and 24 V zener: 0.7 L/R', 12, BL); t(34+246, base+16, 'L/R', 12, GR, 400, 'end')
    x0 = 326; xs2, ys2 = 4.6, 4.1
    axes(x0, 230, 'Voltage at the motor driver after the cut', ((0, '0'), (20, '20'), (40, '40 ms')), ((0, '0'), (4.75, '4.75'), (24, '24')), xs2, ys2, 'V')
    l(f'M{x0+34} {base-VM*ys2:.1f}H{x0+34+226}', RD, 1.2, '4 3'); t(x0+34+226, base-VM*ys2+13, 'driver off below 4.75 V', 12, RD, 400, 'end')
    for P, c, lx2, ly2 in ((24, INK, 0, 0), (8, INK, 0, 0), (3, INK, 0, 0)):
        T = .5*C*(V0**2-VM**2)/P*1000; pts = [(T*i/40, math.sqrt(max(0, V0**2-2*P*T*i/40/1000/C))) for i in range(41)]
        l('M' + 'L'.join(f'{x0+34+a*xs2:.1f} {base-b*ys2:.1f}' for a, b in pts), c, 2.2)
    for tx, ax, ay in (('24 W: 5 ms', 7, base-84-14), ('8 W: 16 ms', 24, base-84+4), ('3 W: 43 ms', 37, base-84+30)): t(x0+34+ax*xs2, ay, tx, 12, INK)
    l(f'M{x0+34+6.4*xs2:.1f} {base-98-4}L{x0+34+1.9*xs2:.1f} {base-82}M{x0+34+23.4*xs2:.1f} {base-84}L{x0+34+9*xs2:.1f} {base-68}', GR, 1)
    svg = s.svg(0, 46, 960, 386)
    calc = box(640, 272, 320, '<h2>How to read the two curves</h2><ul><li><b>Coil:</b> an opened coil drives its current on through its protection. The higher the voltage against it, the sooner it ends: t = L/R x ln(1 + 24/U), U = 0.7 V for a diode, 24.7 V with the zener. The springs win once the current is below the holding value, not known yet.</li><li><b>Capacitor:</b> t = ½C(24² - 4.75²)/P, C = 470 µF, energy 0.13 J. 24 W is full load (24 V, 1.0 A), 3 to 8 W the estimated heat of a standing motor.</li></ul>')
    T = table(['Stage', 'Allowed', 'How the time arises', 'Basis', 'What could make it longer'], [
     ['Safety relay', '20 ms', 'An open channel takes the coil current of KA and KB; their springs open the outputs.', 'allowance; type not selected', '<i>A hatch stop cuts the module’s own supply, not its channels: it may hold on longer. Data sheet to be checked.</i>'],
     ['Relays K-S, K-T, K4', '10 ms', 'As above; the working contacts open first, the rest contacts close within 20 ms.', 'Omron G7SA data sheet; it gives the release without coil protection', 'A diode across the coil. Which protection these coils get is not in the design yet.'],
     ['Rail relays K-R', '10 to 50 ms', 'Coil 12 V, 30 mA, with a diode and a 15 V zener.', 'data sheet; 50 ms is the limit of the planned test', 'Zener missing: plain diode, five times the decay time'],
     ['Capacitors, track', '100 ms', 'Command station and booster feed the rails until their own capacitors are empty.', 'allowance; their capacitors are not known yet', '<i>No train on the track: little current, slower emptying. To be measured at all three outputs.</i>'],
     ['Brake', '50 ms', 'Current ends, then springs move the disc.', 'allowance; type not selected', 'Plain diode, worn disc']], (124, 72, 292, 206, 266))
    return page('What sets the time between the press and the power being gone?', 'Relays need 10 to 20 ms each; coils and capacitors then keep things alive a little longer. The limits are 0.05 to 0.25 s.',
        svg + calc + box(0, 436, 960, T), 'Times in ms, sums of the allowances, first figure, against the limit of the design, red. L/R: inductance over resistance of the brake coil, not known yet. Nothing is measured yet; planned: an oscilloscope at every button and every track output. Designed on paper.')
