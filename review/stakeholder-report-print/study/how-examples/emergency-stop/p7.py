# page: stopping distances
from kit import *
C = 470e-6
def make():
    s = S(); t, l = s.t, s.l
    py, ph = 86, 150; base = py+ph
    def axes(x, w, head, xt, yt, xs, ys, un):
        t(x, py-24, head, 14, INK, 600); t(x, py-8, un, 12, GR); l(f'M{x+34} {py-2}V{base}H{x+34+w}', INK, 1.4)
        for v, tx in xt: l(f'M{x+34+v*xs:.1f} {base}v4', INK, 1.2); t(x+34+v*xs, base+16, tx, 12, GR, 400, 'middle')
        for v, tx in yt: l(f'M{x+34} {base-v*ys:.1f}h-4', INK, 1.2); t(x+27, base-v*ys+4, tx, 12, GR, 400, 'end')
    a = (0.5/0.0064 - 0.77*9.81)/0.77
    xs, ys = 2150, 140
    axes(0, 262, 'Loading lift going down', ((0, '0'), (.02, '20'), (.07, '70'), (.1, '100 ms')), ((0, '0'), (.15, '0.15'), (.5, '0.5'), (1, '1.0')), xs, ys, 'm/s')
    P = lambda tt, v: f'{34+tt*xs:.1f} {base-v*ys:.1f}'
    for tc, f in ((.1, LB), (.07, '#cfcff5')):
        v = .15+9.81*(tc-.02); l(f'M{P(0, 0)}L{P(0, .15)}L{P(.02, .15)}L{P(tc, v)}L{P(tc+v/a, 0)}z', BL, 2, f=f)
    t(34+.056*xs, base-22, '25 mm', 12.5, INK, 600, 'middle', 0); t(34+.1*xs+26, base-50, '51 mm', 12.5, INK, 600)
    t(34+.1*xs+12, base-.93*ys+2, '0.93 m/s', 12); t(34+.07*xs-6, base-.64*ys-6, '0.64 m/s', 12, INK, 400, 'end')
    t(34+.02*xs, base-32, '', 12) if 0 else None
    s.tt(46, py+12, ['20 ms: supply cut, cart falls', '70 ms: brake, as allowed', '100 ms: brake, at the limit'], 12, GR)
    x0 = 360; xs2, ys2 = 150, .86
    axes(x0, 266, 'Train after a master stop', ((0, '0'), (.25, '0.25'), (1, '1.0'), (1.6, '1.6 s')), ((0, '0'), (103, '103'), (154, '154')), xs2, ys2, 'mm/s')
    Q = lambda tt, v: f'{x0+34+tt*xs2:.1f} {base-v*ys2:.1f}'
    for v, f in ((154, '#e4efe7'), (103, '#c3dcca')): l(f'M{Q(0, 0)}L{Q(0, v)}L{Q(.25, v)}L{Q(.25+v/106, 0)}z', GN, 2, f=f)
    l(f'M{Q(.25, 0)}L{Q(.25, 154)}', GN, 1.2, '4 3'); t(x0+34+88, base-26, '75 mm', 12.5, INK, 600, 'middle', 0); t(x0+34+146, base-82, '150 mm', 12.5, INK, 600); t(x0+34+52, py+8, 'rails dead at 0.25 s at the latest', 12, GR)
    svg = s.svg(0, 46, 660, 216)
    calc = box(672, 50, 288, '<h2>Basis of the two curves</h2><ul><li><b>Lift:</b> for 20 ms the motor still drives at 0.15 m/s. Then motor and brake are taken as without force: v = 0.15 + 9.81 t. The brake, 0.5 Nm on a pulley of 6.4 mm radius, pulls 78 N against 7.6 N of weight and slows 0.77 kg at 92 m/s²: 2 to 5 mm.</li><li><b>Inputs:</b> can 0.37 kg; cart 0.4 kg, assumed, not weighed. Friction and motor inertia left out.</li><li><b>Train:</b> full speed until the rails are dead, then 106 mm/s², assumed. Slow and Normal: 20 and 30 scale mph.</li></ul>')
    T = table(['Moving part', 'Speed', 'Travel after the press', 'How it is found, and what limits it'], [
     ['Train, master stop: Slow; Normal', '103; 154 mm/s', '<b>75 mm (3 in); 150 mm (6 in)</b>', 'v x 0.25 s + v²/(2 x 106): 25.7 + 49.7; 38.5 + 111.9. At 30 mm/s², the gentlest assumed, the run-on alone is 176; 395 mm. Not known yet: run-on of each locomotive'],
     ['Train at A, stop at A: Slow', '103 mm/s', '<b>53 to 57 mm (2 1/4 in)</b>', 'v x 0.03 to 0.07 s + 50. The dead track there is 1.13 m (44 in) long or more'],
     ['Locomotive with 3 s energy store', '103 mm/s', '<b>+ 0.26 m (10 in)</b>', 'Its store feeds the motor on dead rails. Barred from A and B until measured'],
     ['Loading lift, going up', '150 mm/s', '<b>15 mm (0.6 in) at most</b>', '0.1 s x 150 mm/s; weight and brake both slow it. 30 mm (1.2 in) are kept free below the train'],
     ['Loading lift, going down', '150 mm/s', '<b>25 to 51 mm (1 to 2 in)</b>', 'Curve above; the lift design allows 20 to 60 mm. Below the cart: closed shaft, foam foot'],
     ['Wall lift', '30 mm/s', '<b>3 mm (0.1 in)</b>', '1,350 mm in 45 s, x 0.1 s. True only if its screw, 8 mm per turn, does not run down before the brake closes. Not tested'],
     ['Unloader plates', '30 mm/s, not verified', '<b>3 mm (0.1 in)</b>, then open', 'No brake: a spring of at least 8 N (1.8 lbf) opens the plates, 3 s allowed'],
     ['Hatch panel', 'not known yet', 'opens', 'Magnet without current lets go below 20 N (4.5 lbf); a spring slides the panel open'],
     ['Turnouts; barrier arms', 'not known yet', 'not limited by a stop', 'Their 12 V stays on after every stop: only software keeps them still']], (196, 124, 186, 454))
    return page('How far does everything still move after a stop?', 'A train at Normal 150 mm (6 in), a falling lift cart up to 51 mm (2 in). Both figures rest on assumptions that must be measured.',
        svg + calc + box(0, 272, 960, T) +
        box(0, 536, 468, '<h2>Why no controlled ramp first (stop category 0)</h2>IEC 60204-1 calls it category 0 when power is removed at once, category 1 when the drive first brakes under power. A ramp needs a program and a live supply, the two things a stop must not depend on. Price: the lift cart falls until its brake grips.') +
        box(492, 536, 468, '<h2>Open: a falling cart makes voltage</h2>It turns the motor as a generator into the 470 µF. <i>These hold only 0.20 J at 29 V, the driver’s limit; 51 mm of fall release up to 0.39 J, of which the brake takes a part.</i> Planned test: drop with a dummy can, voltage at J2 under 29 V, else a clamp is added there. No can before that.'),
        'Shaded areas are distances. Brake torque is the holding value; while slipping it may be lower. In a master stop the relays K-S add 10 ms to the lift times. Trains: level track, no push from cars. Designed on paper, nothing measured.')
