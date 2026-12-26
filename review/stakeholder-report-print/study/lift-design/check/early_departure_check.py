"""Second check of the loading lift: changed permission circuit and early departure.   Run: python -I early_departure_check.py
Paper model, nothing is measured. Written from the circuits (waiting-with-can.md section 3, lift design 4.1, arms design 5), not from the first check.
1 WIRES   every order a program can give, right or wrong, in every cart position, without a fault, with each fault, with each pair of faults.
2 FOUND   one normal visit step by step: at which step does a reading differ from a healthy visit? No difference = hidden fault.
3 CAN     what the two light beams say for a can that is not where it should be, with each beam fault. Old rule against new rule.
4 PLACE   where a can may come to rest between cart and car, and where the beam must be to see it (sizes: make_unloading_test.py, PR 189).
5 TIME    the stop at A, second by second, with the arms."""
import itertools, math, random
# ---------------------------------------------------------------- 1 the wires
Z = {'bottom': -2208, 'shaft': -1000, 'waiting': -150, 'just above': -125, 'between Z2 and Z1': -105, 'in the path': -60, 'top': 24}
F = ['S-CLR1 stuck closed', 'S-WAIT contact 1 stuck closed', 'S-CLR2 stuck closed', 'Z2 chain contact stuck closed', 'Z2 cam lost, both contacts', 'Z1 stuck closed',
     'S1 and S2 joined', 'S1 on 12 V', 'S2 on 12 V', 'T1 shorted', 'T2 shorted', 'K-H pole 1 welded', 'K-H pole 2 welded', 'K-R1 welded', 'K-R2 welded', 'RD wires shorted',
     'CS photorelay shorted', 'HOME A stuck closed', 'K-P welded', 'K-RUN welded', 'UP 1 stuck closed', 'UP 2 stuck closed', 'timer dead']
def wires(z, kh, t1, t2, cs, home, awake, up1, up2, timer, f=()):
    on = lambda n: n in f
    sclr1 = z <= -2200 or on('S-CLR1 stuck closed'); sw = -160 <= z <= -140; sw1 = sw or on('S-WAIT contact 1 stuck closed'); lost = on('Z2 cam lost, both contacts')
    s1 = ((t1 or on('T1 shorted')) and (sclr1 or sw1)) or on('S1 on 12 V'); s2 = ((t2 or on('T2 shorted')) and (z < -110 or on('S-CLR2 stuck closed') or lost)) or on('S2 on 12 V')
    if on('S1 and S2 joined'): s1 = s2 = s1 or s2
    u1, u2 = s1 and (up1 or on('UP 1 stuck closed')), s2 and (up2 or on('UP 2 stuck closed')); tm = timer or on('timer dead')
    r1 = (u1 and tm and (kh or on('K-H pole 1 welded'))) or on('K-R1 welded'); r2 = (u2 and tm and (kh or on('K-H pole 2 welded'))) or on('K-R2 welded')
    rest = not r1 and not r2; rd = rest or on('RD wires shorted'); css = rd and (cs or on('CS photorelay shorted'))
    z1 = z < -100 or on('Z1 stuck closed'); z2 = z < -110 or on('Z2 chain contact stuck closed') or lost
    chain = (rd and z1 and z2) or css or (rd and (home or on('HOME A stuck closed')))
    krun = (awake and (not on('K-P welded') or chain)) or on('K-RUN welded'); kp = (chain and krun) or on('K-P welded'); motor = kp and krun
    return dict(S1=s1, S2=s2, U1=u1, U2=u2, live=r1 and r2, rest1=not r1, rest2=not r2, RDS=rd, CSS=css, P4=rd and z1, P5=rd and z1 and z2, feed=motor, SWAIT=sw, KPrest=not kp, timer=(r1 or r2) and not on('timer dead'))
def bad(f):
    out = set()
    for n, z in Z.items():
        for kh, t1, t2, cs, home, awake, up1, up2, tm in itertools.product((0, 1), repeat=9):
            r = wires(z, kh, t1, t2, cs, home, awake, up1, up2, tm, f)
            if r['live'] and z > -100: out.add('A track live, cart in the path')
            if r['live'] and r['feed']: out.add('B track live, lift has motor power')
            if r['feed'] and z > -100 and not cs and not home: out.add('C cart in the path has power without "car in place"')
    return out
# ---------------------------------------------------------------- 2 one visit; step: z, kh, t1, t2, cs, awake, up1, up2
def test(n): return [(f'{n}: relay 1 alone', -150, 1, 1, 0, 0, 0, 1, 1), (f'{n}: both off', -150, 1, 0, 0, 0, 0, 1, 1), (f'{n}: relay 2 alone', -150, 1, 0, 1, 0, 0, 1, 1), (f'{n}: both off again', -150, 1, 0, 0, 0, 0, 1, 1), (f'{n}: track live', -150, 1, 1, 1, 0, 0, 1, 1)]
VISIT = ([('rest, cart at the bottom, arms down', -2208, 0, 1, 1, 0, 0, 0, 0), ('lift pause before the order', -2208, 0, 1, 1, 0, 0, 0, 0), ('cart rises in the shaft', -1000, 0, 1, 1, 0, 1, 0, 0), ('cart at the waiting place, awake', -150, 0, 1, 1, 0, 1, 0, 0),
          ('asleep, arms up', -150, 0, 1, 1, 0, 0, 1, 1)] + test('train comes') +
         [('HOLD', -150, 0, 1, 1, 0, 0, 1, 1), ('arms below 75 degrees', -150, 0, 1, 1, 0, 0, 0, 0), ('CS on', -150, 0, 1, 1, 1, 0, 0, 0), ('lift awake', -150, 0, 1, 1, 1, 1, 0, 0), ('just above the waiting place', -125, 0, 1, 1, 1, 1, 0, 0),
          ('above Z2', -105, 0, 1, 1, 1, 1, 0, 0), ('above Z1', -60, 0, 1, 1, 1, 1, 0, 0), ('top', 24, 0, 1, 1, 1, 1, 0, 0), ('top, CS pause', 24, 0, 1, 1, 0, 1, 0, 0), ('top, CS back, arms rise early', 24, 0, 1, 1, 1, 1, 1, 1),
          ('down, in the path', -60, 0, 1, 1, 1, 1, 1, 1), ('down, below Z1', -105, 0, 1, 1, 1, 1, 1, 1), ('down, below Z2', -125, 0, 1, 1, 1, 1, 1, 1), ('back at the waiting place', -150, 0, 1, 1, 1, 1, 1, 1), ('asleep, CS off', -150, 0, 1, 1, 0, 0, 1, 1)] + test('train leaves') +
         [('train gone, HOLD, arms down', -150, 0, 1, 1, 0, 0, 0, 0), ('cart goes down', -1000, 0, 1, 1, 0, 1, 0, 0), ('bottom', -2208, 0, 1, 1, 0, 0, 0, 0)])
def visit(f):
    for i, (n, z, kh, t1, t2, cs, awake, u1, u2) in enumerate(VISIT):
        a, b = (wires(z, kh, t1, t2, cs, 0, awake, u1, u2, 1, x) for x in ((), f))
        d = [k for k in a if bool(a[k]) != bool(b[k])]
        if d: return i, n, d
    return None
# ---------------------------------------------------------------- 3 the can. o = opening beam sees light, c = "can on train" (its line crosses the track AND the opening)
CANS = {'rolls onto the car': ('car', 1), 'stays on the cart': ('cart', 0), 'stuck half way': ('half', 1), 'rolls back half way as the cart leaves': ('half late', 1), 'falls beside the beams': ('lost', 1)}
FO = ['none', 'opening beam shows light all the time', 'the same, from the moment the can has passed', 'cut wire, sensor type of the first price ($7.95)', 'cut wire, hut type', 'dirt, dead lamp', 'bent into the shaft', 'bent upward, over the can']
FC = ['none', '"can on train" on all the time', '"can on train" never', '"can on train" comes on falsely after GO (fault, or a train on the second track)']
def leaves(can, fo, fc, rule):
    where, passes = CANS[can]
    if fc == FC[1]: return 'held'                                    # rule since the first design: "can on train" must be dark before GO
    def o(real, dark=0, late=0):                                    # real = opening really empty
        if fo in (FO[4], FO[5]): return 0
        if fo in (FO[1], FO[3]) or (fo == FO[2] and late): return 1  # says "light" also in the dark slot
        if dark: return 0
        return 1 if fo in (FO[6], FO[7]) else real                   # looks past a can in the opening
    c = 1 if fc == FC[3] else 0 if fc == FC[2] else int(where in ('car', 'half', 'half late'))
    if rule == 'new':
        if o(1) == 0: return 'held'                                  # must be clear before GO
        if o(1, dark=1): return 'held'                               # dark slot of every scan
        if fo == FO[6]: return 'held'                                # blocked while the cart still rises: wrong order
        if o(0) == 1 or not passes: return 'held'                    # must have been blocked after the cart reached the top
        if o(int(where not in ('half',)), late=1) == 0: return 'held'  # CS comes back only with the opening clear
        if o(1, dark=1, late=1): return 'held'
    if not c: return 'held'
    if o(int(where not in ('half', 'half late')), late=1) == 0: return 'held'
    return {'car': 'leaves, right', 'cart': 'LEAVES WITHOUT THE CAN', 'half': 'LEAVES, CAN IN ITS PATH', 'half late': 'LEAVES, CAN IN ITS PATH', 'lost': 'LEAVES, CAN IN ITS PATH'}[where]
# ---------------------------------------------------------------- 4 the place. x = 0 track centre, lift side negative; z = 0 top of the rail; mm
R, SEAT = 33.1, 14.0; TIP = (-21.5, 19.0); TR = math.tan(math.radians(8)); EDGE = (-14.35, SEAT + R + .2 - math.sqrt((R + .2)**2 - 14.35**2))
def rest(dx, dz):
    """car dx nearer to (+) or farther from the lift, dz higher than nominal: can the can rest between ramp tip and car edge? centre x, z or None"""
    (x1, z1), (x2, z2) = TIP, (EDGE[0] - dx, EDGE[1] + dz); a, b = x2 - x1, z2 - z1; L = math.hypot(a, b)
    if L > 2*R: return None
    h = math.sqrt(R*R - L*L/4); c = ((x1 + x2)/2 - b/L*h, (z1 + z2)/2 + a/L*h)
    if x1 <= c[0] <= x2: return c                                    # weight between the two supports
    if c[0] < x1:                                                    # it leans on the car edge and on the ramp, which falls towards the car at 8 degrees
        s = math.radians(8); f = lambda x: (x, TIP[1] + (TIP[0] - x)*TR + R/math.cos(s))
        lo, hi = -80.0, TIP[0]
        g = lambda x: math.hypot(f(x)[0] - x2, f(x)[1] - z2) - R
        if g(hi) > 0: return None
        for _ in range(60):
            m = (lo + hi)/2
            if g(m) > 0: lo = m
            else: hi = m
        return f(lo)
    return None                                                      # rolls on into its seat
def seen(c, xb, zb, need=3): return abs(c[1] - zb) < R and abs(c[0] - xb) < math.sqrt(R*R - (c[1] - zb)**2) - need
# ----------------------------------------------------------------
if __name__ == '__main__':
    print('1. WIRES. All 512 combinations of orders, 7 cart positions'); print('  no fault:', bad(()) or 'nothing bad possible')
    one = {f: bad((f,)) for f in F}
    for f, b in one.items(): print(f'  {f:<32}', '; '.join(sorted(b)) or '-')
    print('\n2. ONE VISIT WITH ONE FAULT: first step with a wrong reading'); hid = []
    for f in F:
        v = visit((f,)); print(f'  {f:<32}', f'step {v[0]+1} of {len(VISIT)}, {v[1]}: {", ".join(v[2])}' if v else 'NOT SEEN IN A NORMAL VISIT'); hid += [] if v else [f]
    print('\n1b. PAIRS that let the track live with the cart in the path (A), or give the lift power on live track (B)')
    pairs = {p: bad(p) - one[p[0]] - one[p[1]] for p in itertools.combinations(F, 2)}
    for k in 'AB':
        q = [p for p, b in pairs.items() if any(x[0] == k for x in b)]; print(f'  {k}: {len(q)} of {len(pairs)}')
        for p in q: print('     ' + ' + '.join(p) + ('   <- first one hidden' if set(p) & set(hid) else ''))
    print('\n3. THE CAN'); tot = {}
    for rule in ('as proposed', 'new'):
        n = 0
        print(f'  rule {rule}:')
        for can, fo, fc in itertools.product(CANS, FO, FC):
            if sum((can != 'rolls onto the car', fo != 'none', fc != 'none')) > 2: continue
            r = leaves(can, fo, fc, rule)
            if r.isupper() or 'LEAVES' in r: n += 1; print(f'     {can} | {fo} | {fc}: {r}')
        print(f'     {n} bad cases with at most two things wrong; normal visit: {leaves("rolls onto the car", "none", "none", rule)}')
    n3 = [x for x in itertools.product(CANS, FO, FC) if 'LEAVES' in leaves(*x, 'new')]; print('  new rule, any number of faults:', *(n3 or ['none']), sep='\n     ')
    print('\n4. PLACE OF THE BEAM. Rest positions between ramp and car, car up to 5 mm high or low, up to 3 mm nearer or farther')
    pos = [(dx, dz, rest(dx, dz)) for dx in range(-3, 4) for dz in range(-5, 6)]; st = [p for p in pos if p[2]]
    print(f'  {len(st)} of {len(pos)} positions hold the can; from {min(p[1] for p in st)} mm car too high; centre x {min(p[2][0] for p in st):.0f} to {max(p[2][0] for p in st):.0f}, z {min(p[2][1] for p in st):.0f} to {max(p[2][1] for p in st):.0f}')
    print('  a can stopped anywhere on the ramp or the lip reaches the train outline (22.5 + 2) if its centre is beyond x = %.0f' % (-24.5 - R))
    lip = [(0, 0, (x, TIP[1] + (TIP[0] - x)*TR + R/math.cos(math.radians(8)))) for x in range(-57, -21)]
    print('  car too high by, mm: centre x of the can at rest: ' + '; '.join(f'{dz}: {min(p[2][0] for p in st if p[1] == dz):.0f} to {max(p[2][0] for p in st if p[1] == dz):.0f}' for dz in sorted({p[1] for p in st})))
    for head, P in (('lip of the ramp 2 mm or more above the car edge: the can can stop only on the ramp', lip), ('car up to 5 mm too high as well', lip + st)):
        print('  ' + head)
        for xb in range(-54, -36, 2):
            good = [z for z in range(35, 71, 5) if all(seen(p[2], xb, z) for p in P)]; free = -R - 3 - xb
            print(f'    beam {-xb} mm from the track centre: sees every position at heights {good or "none"}; {free:.0f} mm free to a can on the car')
    random.seed(4); m = 0
    for _ in range(100000):
        psi, x = math.radians(random.uniform(0, 40)), random.uniform(-57, -21); z = TIP[1] + (TIP[0] - x)*TR + R/math.cos(math.radians(8)); hit = 0
        for y in range(-70, 71, 2):                                    # points along the beam at x = -44, z = 50; can turned by psi
            dx, dy, dz = -44 - x, y, 50 - z; al = dx*math.sin(psi) + dy*math.cos(psi)
            if abs(al) < 61.5 and dx*dx + dy*dy + dz*dz - al*al < (R - 3)**2: hit = 1; break
        m += not hit
    print(f'  can lying askew by up to 40 degrees, beam at 44 mm, 50 mm high: missed {m} of 100000')
    print('\n5. TIME AT A, s (speeds of the lift program; the rest are allowances of waiting-with-can.md section 10)')
    def trip(d, slow=100.0):
        x = t = 0.0; v = 5.0; dt = 1e-4
        while x < d: goal = 25.0 if x >= d - slow else 150.0; v = min(goal, v + 250*dt) if v < goal else max(goal, v - 250*dt); x += v*dt; t += dt
        return t
    t = 0; w = trip(174); clear = 0
    for n, d in (('picture, relays, still in place, messages', 2.0), ('wake the lift', .5), ('cart rises 174 mm', w), ('floor tips, can rolls, seen on the car (assumed)', 8.0), ('CS pause; opening seen blocked, then clear', .7), ('brake off', .2), ('cart goes down 174 mm', w), ('to the middle of the window', .4), ('brake on', .2), ('clear lines and beam read, CS off, RELEASE', .6), ('relay test', .5)):
        t += d; print(f'  {t:5.1f}  {n}'); clear = t if n == 'brake on' else clear
    print(f'  sum {t:.1f} s, with 3 s reserve {t+3:.0f} s; machine clear at {clear:.1f} s')
    for k, dn, up in (('fast', 10, 6), ('slow', 11, 7)): print(f'  arms, {k}: down at {.5+dn:.1f}, up at {.5+dn+up:.1f} s; machine clear {clear - (.5+dn+up):+.1f} s later')
    print(f'  shortest stop the arms allow: {.5+11+7+.6+.5:.1f} s, however fast the can rolls; an arm that needs its second try: {.5+11+8+7+.6+.5:.1f} s')
    print(f'  can roll takes 4 s: {max(t-4, 19.6):.1f} s; 12 s: {t+4:.1f} s; 30 s are reached at a roll of {8+30-t:.1f} s, or {8+27-t:.1f} s with the reserve')
