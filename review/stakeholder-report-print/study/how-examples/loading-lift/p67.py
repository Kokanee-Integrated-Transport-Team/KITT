from kit import *
from numbers_ll import prof

def page8():
    s = S(960, 270); x0, sc = 132, 38.6; T = lambda t: x0 + sc*t; yt = 100; H = lambda h: yt - (h + 150)*.46
    for i in range(0, 21, 2): s.l(T(i), 14, T(i), 252, LG, .8); s.t(T(i), 266, f'{i}', 12, GR, 400, 'middle')
    s.t(T(20) + 14, 266, 's', 12, GR)
    s.t(0, 58, 'Cart floor, mm', 12.5, INK, 600)
    for h, l in ((24, '+24 hand-over'), (0, 'rail'), (-110, 'stop switch, -110'), (-150, 'waiting, -150')):
        y = H(h) + (4 if h not in (0, -110) else 6 if h == 0 else 1); s.l(x0, H(h), T(20.6), H(h), RD if h == 0 else BL if h == -110 else GR, .8, '4 4'); s.t(x0 - 6, y, l, 12, RD if h == 0 else INK, 400, 'end')
    up = [(2.5 + t, x - 150) for t, x, v in prof(174)[2]]; dn = [(14.9 + t, 24 - x) for t, x, v in prof(174)[2]]
    pts = [(0, -150)] + up + [(6.02, 24)] + dn + [(18.42, -150), (20.6, -150)]
    s.p('M' + 'L'.join(f'{T(t):.1f} {H(h):.1f}' for t, h in pts), INK, 2.4)
    for t, h, l, an, dx, dy in ((3.05, -110, '142 mm/s', 'start', 8, 14), (4.35, -40, '25 mm/s', 'start', 4, 10), (17.0, -110, '25 mm/s', 'start', 12, -5)): s.t(T(t) + dx, H(h) + dy, l, 12, GR, 400, an)
    s.t(T(10), H(0) + 17, 'cart stands at the top, 8 s allowed for the can', 12, GR, 400, 'middle')
    rows = [('Rails at A', [(-.0, .75, RD, 0)], 0), ('Car in place, CS', [(1.25, 14.2), (14.5, 19.3)], BL), ('Motor supply', [(2.3, 14.2), (14.5, 19.0)], BL), ('Brake released', [(2.5, 14.0), (14.9, 18.8)], BL), ('Waiting switch', [(0, 2.76), (18.02, 20.6)], BL), ('Beam “opening”', [(6.49, 6.68)], AM), ('Beam “on train”', [(6.7, 20.6)], AM), ('Barrier arms', [(11, 11.6)], GR)]
    y = 118
    for n, seg, c in rows:
        s.t(0, y + 9, n, 12.5); s.l(x0, y + 11, T(20.6), y + 11, LG, .8)
        if n == 'Rails at A': s.r(T(0), y - 1, T(.75) - T(0), 12, GN); s.r(T(20.1), y - 1, T(20.6) - T(20.1), 12, GN); s.t(T(10.4), y + 9, 'dead: both rail relays at rest', 12, RD, 400, 'middle')
        elif n.startswith('Barrier'):
            s.p(f'M{T(.5):.1f} {y-1}L{T(11):.1f} {y+18}L{T(18):.1f} {y-1}', GR, 1.6); s.t(T(.5) + 4, y + 16, 'going down', 12, GR); s.t(T(18) - 2, y + 16, 'up again', 12, GR, 400, 'end')
        else:
            for q in seg: s.r(T(q[0]), y - 1, T(q[1]) - T(q[0]), 12, c, 'none', 0, 1)
        if n == 'Beam “opening”': s.t(T(6.95), y + 9, 'blocked for 0.2 s, then clear', 12, AMD)
        if n == 'Car in place, CS': s.t(T(14.35), y + 9, '', 12)
        y += 16
    before = '<b>Before the clock starts</b> (T = car at its mark): T-80 s can ordered from the fridge, only with the rails off and the cart at the bottom. T-70 s can on the cart, steady for 1 s; the cart rises in 16 s. T-49 s brake proof passed: “waiting”. T-36 s RELEASE: rails on, the train may come in. The cart must be asleep by then.'
    rows = [
        ('1', 'Car proven, rails off', '0 to 2.0', 'Car tag read and place beams right for 0.5 s; HOLD opens K-H, rail relays at rest in 0.25 s; car still there 0.5 s later; messages 0.75 s', 'CS closes, order GO arrives', 'train held; relays not at rest: fault'),
        ('2', 'Lift wakes', '2.0 to 2.5', 'Pulses pull K-RUN and K-P in; motor takes the load, then the brake opens (0.3 + 0.1 + 0.1 s)', '“motor supply on” read', 'cart stays on its brake'),
        ('3', 'Cart rises 174 mm', '2.5 to 6.0', 'Lower stop switch passed after 0.55 s at 142 mm/s; from there only CS keeps the motor on. Peak 150 mm/s, slowing from -76 mm to 25 mm/s', 'top switch', 'time or 50 mm of overrun: motor off, fault'),
        ('4', 'Can rolls onto the car', '6.0 to 14.0', 'Floor tips, can crosses the opening beam and settles: 0.7 s calculated, 8 s allowed. Beam dark within 3 s after passing -110 mm: fault', 'beam “on train” blocked for 0.3 s', 'after 10 s fault: nothing moves, operator'),
        ('5', 'Test at the top', '14.0 to 14.9', 'Brake on, 0.2 s later CS off for 0.3 s: supply must drop (test C). CS returns only if the opening was blocked and is clear again', 'supply off, then on', 'can half way: motor stays off, train held'),
        ('6', 'Cart goes down', '14.9 to 18.8', 'Same speeds; both stop switches close again on the way; the window is entered at 25 mm/s', 'waiting switch, 10 mm further', 'rails stay dead'),
        ('7', 'Lift asleep', '18.8 to 19.6', 'Brake on, 0.2 s later motor off. 0.6 s to read: both clear lines closed, opening clear, can on the car, arms up, timer at zero, speed 0 of the train; CS off', 'DONE, then RELEASE', 'no RELEASE, operator'),
        ('8', 'Rails on', '19.6 to 20.1', 'Test A: rail relay 1 alone, none, 2 alone, none, 0.1 s each; then both stay in', 'voltage behind both relays', 'K-H opens within 20 ms, fault')]
    tb = table(['', 'Step', 'Seconds', 'How', 'Signal that ends it', 'If it does not come'], rows, (18, 126, 76, None, 160, 190))
    body = s.html() + f'<div style="margin-top:3px">{tb}</div><p style="margin:6px 0 0">{before}</p>'
    return page('How Does One Loading Run, Second by Second?', '20.1 s from the car at its mark to live rails, 8 s of them assumed for the can; 23 s are planned. Each step waits for the signal that ends the one before.', body,
        'Tests A and C: page on welded contacts. Speeds from the lift program; other times are allowances, none measured. The curve reaches the waiting place 0.4 s before the sum does: the sum counts the last 10 mm twice, on the safe side.')

def page9():
    G = lambda x: x
    rows = ['Contacts and relays',
        ('Waiting switch stuck closed', 'Clear line 1 no longer opens; line 2, by the lower stop switch, still cuts the rails above -110 mm', '20 ms', 'Line 1 stays lit while the cart travels: every can', 'no RELEASE, fault'),
        ('One stop switch stuck closed', 'The other one, 10 mm apart, takes the supply from motor and brake', '0.1 s, 15 mm', 'Its opto against the calculated height: every can', 'fault at 4 mm'),
        ('Rail relay welded', 'The other relay cuts both rails. The rest contact of the welded one stays open: lift without power, also downwards', '20 ms', 'At every HOLD; test A at every RELEASE', 'pin below the cart, can out from above'),
        ('K-P (permission) welded', 'K-RUN loses its feed as the permission ends: motor off, brake on, no restart', '50 ms', 'At once; test B before every order', 'lift stands'),
        ('K-RUN (alive) welded', 'A frozen program is no longer cut off; K-P and the stop button still work', 'none', 'Test B; a single contact at the next RESET', 'lift stands'),
        ('CS (car in place) shorted', 'With the rails dead, a wrong order could lift the cart with no car there', 'none', 'CS lit while it is ordered off: every visit', 'fault; rails stay dead'),
        ('Cable cut, anywhere', 'Its circuit opens: rails off, or lift without power. A cut input reads 3.3 V', '20 ms; 0.1 s', 'At once', 'fault'),
        'Drive, brake and power',
        ('Power failure, stop button', 'Springs close the brake. Rising cart: up to 15 mm further, sinking cart: 19 to 60 mm. Rails off and stay off', '0.1 s', 'At once', 'look, RESET, then only “down”'),
        ('Lift program frozen', 'Pulses stop, K-RUN drops: motor off, brake on. At worst the cart runs to the stop switches', '0.1 + 0.1 s', 'No sign of life on the serial link', 'operator'),
        ('Brake transistor shorted', 'Asleep: nothing, the relays have taken the supply away. On waking the brake opens 0.3 s before the motor has current: the can falls', 'none', 'Push against the brake at the bottom, before every can', 'lift stands'),
        ('Brake worn', 'Holds down to 0.05 to 0.09 Nm, then the cart sinks and the waiting switch cuts the rails', '20 ms', '2 s proof: holds now. Reserve: spring scale, twice a year', 'replace'),
        ('Belt broken, pulley loose', 'The brake cannot help: cart falls to the foam foot, up to 2.06 m, 16 J. Shaft closed, lower door latched', '0.65 s of fall', 'Waiting switch opens without an order: rails off', 'can lost'),
        'Can and hand',
        ('Can stuck half way', 'Beam “opening” stays blocked: CS does not return, motor off, brake on, rails dead', 'in test C', 'Same visit', 'operator'),
        ('Can falls beside the car', '<b class="rd">Not covered:</b> it can lie beside both beams; if “can on train” is lit falsely, the train leaves', 'none', 'Not certain', 'catch tray to be designed'),
        ('Hand in the upper opening', '<b class="rd">Not covered:</b> the cart arrives from below in under 4 s with 40 to 60 N (motor assumed: 0.30 to 0.45 Nm)', 'none', 'Not seen', 'fixed hood, before any unattended run')]
    tb = table(['What fails', 'What happens, and through which part', 'Cut after*', 'How and when it is found', 'Then'], rows, (156, None, 78, 218, 142))
    return page('What Happens When a Part Fails?', 'In the paper check no single failed contact lets the rails be on with the cart in the path. A hand in the opening and a can beside the car are not covered yet.', tb + '<p style="margin:7px 0 0"><b>Two at once:</b> of 253 pairs of electrical faults, 22 would let the rails be on with the cart in the path, for example both rail relays welded. Each of the 23 single faults shows a wrong reading within one loading, so both must happen in the same visit.</p>',
        '* Allowances, to be measured. Designed on paper and checked with a paper model, not tested. The model holds 23 electrical faults; faults inside the lift program are not in it. No motor runs before the emergency stop is constructed and tested, no can waits before the brake is.')
