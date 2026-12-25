"""Stop position of the beer car at A and B, pulled and pushed. Second version. Paper model, about 15 s to run.

EVERY NUMBER HERE IS AN ESTIMATE; nothing has been measured. Units: mm, s, mm/s.

ASSUMPTIONS
 1 Locomotive 241. Car 225 (60 ft bulkhead flat car) or 200 (53 ft flat car). Both over couplers. Can at the centre of the car.
 2 Axis along the track, 0 = lift centre. Side 1 = where a clockwise train comes from, side 2 = the other.
   Normal facing: locomotive at the clockwise end, so it stands on side 2 of the car.
 3 Beams b1 to b4 at -(H+D), -(H-D), +(H-D), +(H+D). H = half the sensed car length, D = 8 (first version: 6).
   They see the train as one solid shape: only its two free ends give an edge.
 4 The stop event is the free end of the CAR at the first beam of its pair, D before the mark. The node then waits 0.1 s and orders speed 0.
 5 True speed = set speed x 0.7 to 1.3 (uniform), drawn once for the approach speeds and once more for creep.
 6 Beam scan and two equal readings 10 to 25 ms. Order path node, CAN, Pi, command station, rails 60 to 250 ms.
   Decoder reaction 0 to 50 ms. The node's own cut, in place of the order path: 20 to 40 ms.
 7 The locomotive slows at 30 to 300 mm/s2 (log-uniform), the same value for the whole arrival. No keep-alive.
   The creep rule below allows for 30 mm/s2: a locomotive that slows more gently breaks it (test T3).
 8 Coupler slack 1 to 3. Rolling drag of the car 0.01 to 0.04 of its weight. The car rolls on alone, at most by the slack.
 9 Position of a beam +-1, edge of a beam +-1, coupler tip of the car +-1 (uniform).
10 Accepted at the machine: car centre within 8 of the lift centre (old figure of the unloader's designer; A: assumed).

SPEED RULES
 pulled  50 from the near arm beam. The nose is timed from b1 to b3 (2H): this gives the true speed v.
         Creep is ordered when 16 + 0.33 v + v*v/60 is left to the mark, at the earliest at b3.
 pushed  50 from the near arm beam, 30 from b3, creep when the near arm beam clears (the tail of the locomotive), or 4 s after b3.
 old     first version: creep by a fixed time that assumes exactly 50.
"""
import math, random

LOCO, TOL, N, G = 241.0, 8.0, 40000, 9810.0
ARM = {'A': 450, 'B': 480}
U = random.uniform


def order(): return U(.060, .250) + U(0, .050)
def scan(): return U(.010, .025)


def slow(v, vt, a, s):
    """speed after s mm of slowing from v towards vt"""
    return math.sqrt(max(v*v - 2*a*s, vt*vt)) if v > vt else v


def to_rest(v, vc, a, lag):
    """car travel from the stop event to rest: for lag seconds the train still slows towards creep, then it brakes to 0"""
    if v > vc:
        tb = (v - vc)/a
        s = v*lag - a*lag*lag/2 if tb > lag else (v*v - vc*vc)/(2*a) + vc*(lag - tb)
        v = max(v - a*lag, vc)
    else:
        s = v*lag
    d = v*v/(2*a)
    return s + max(d, min(v*v/(2*U(.01, .04)*G), d + U(1, 3)))


def arrival(rule, H=112.5, D=8.0, wait=.1, creep=15.0, arm=450, posts=None, path='order'):
    """one arrival: true error of the car centre, place inside the window as the beams see it, too fast at the stop event?"""
    P = posts or H                                       # half car length for which the posts are set
    f, fc, a = U(.7, 1.3), U(.7, 1.3), math.exp(U(math.log(30), math.log(300)))
    v, vc = 50*f, creep*fc
    first = -D + (H - P if rule.endswith('pull') else P - H)      # car centre at the stop event
    if rule == 'old pull':
        go = H + LOCO - (P + D) - (H + LOCO - (P + D) - 60)*f
    elif rule == 'old push':
        go = H + P - D - (H + P - D - 60)*f
    elif rule == 'pull':
        vm = v*(1 + U(-2, 2)/(2*P))*(1 + U(-.012, .012)*v/(2*P))
        c, b3 = 16 + .33*vm + vm*vm/60, H + LOCO - (P - D)
        go = b3 - max(b3 - c, 0)*v/vm + U(-1, 1)
    else:                                                # push
        s0, v3 = H + P - D, 30*f
        sc = min(s0 - (arm - H - LOCO) + U(-2, 2), 4*v3)
        v = slow(v, v3, a, max(sc - v*order(), 0))
        go = s0 - sc
    S, s1 = go + first, v*(order() + scan())             # way left to the stop event; way until the creep order works
    vt = v if s1 >= S else slow(v, vc, a, S - s1)
    lag = scan() + (order() + wait if path == 'order' else U(.020, .040))
    e = first + to_rest(vt, vc, a, lag)
    return e + U(-1, 1) + U(-1, 1) + U(-1, 1), e - first - D + U(-1, 1), vt > 1.05*vc


def spread(label, D=8.0, **k):
    r = [arrival(D=D, **k) for _ in range(N)]
    e = sorted(x[0] for x in r); b = [x[1] for x in r]
    p = lambda m: sum((x + m > D) + (x - m < -D) for x in b)/N/2      # machine moves the car by m, either way: a beam of the free pair changes
    print(f'{label:<52}{e[N//2]:6.1f}{e[N//200]:7.1f}{e[-N//200]:7.1f}{e[-1]:6.0f}{sum(abs(x) <= TOL for x in e)/N:8.1%}'
          f'{sum(x[2] for x in r)/N:8.1%}{sum(x > D for x in b)/N:9.2%}{p(2):8.1%}{p(3):7.1%}')


def events():
    for H in (112.5, 100):
        D = 8
        print(f'\nCar {2*H:.0f}: beams at {H-D:g} and {H+D:g} from the lift centre. Distance still to go at each event')
        for place, arm in ARM.items():
            n = H + LOCO
            pull = [(arm+n, 'near arm beam'), (H+D+n, 'b1'), (H-D+n, 'b2'), (arm-H, 'near arm beam clear'), (n-H+D, 'b3'), (n-H-D, 'b4'),
                    (H+LOCO/2, 'locomotive tag'), (30, 'car tag, from about'), (D, 'b1 CLEARS: stop')]
            push = [(arm+H, 'near arm beam'), (2*H+D, 'b4'), (2*H-D, 'b3'), (arm-H-LOCO, 'near arm beam clear'), (30, 'car tag, from about'), (D, 'b2 BLOCKS: stop')]
            for t, l in (('pulled', pull), ('pushed', push)):
                print(f'  {place} {t}:', '; '.join(f'{d:g} {w}' for d, w in l))


def leg(parts, v, b=80.0, lag=.2):
    """time over (length, speed) parts, with reaction time and middling braking"""
    t = 0.0
    for d, w in parts:
        s = min(v*lag, d); t += s/v; d -= s
        if w < v:
            db = min((v*v - w*w)/(2*b), d); vt = math.sqrt(max(v*v - 2*b*db, 0))
            t += (v - vt)/b; d -= db; v = vt
        if d > 0:
            t += d/w; v = w
    return t


def times(rule, H, cut, arm, f, D=8.0, proof=4.0):
    """arm beam to mark; near rail cut to arm beam; the last includes the proving move of a pushed arrival"""
    if rule == 'pull':
        v, n = 50*f, H + LOCO; c = 16 + .33*v + v*v/60
        a = leg([(arm + n - c, v), (c, 15*f)], 103*f)
    else:
        s0 = 2*H - D; sc = min(s0 - (arm - H - LOCO), 120*f)
        a = leg([(arm + H - s0, 50*f), (sc, 30*f), (s0 - sc, 15*f)], 103*f) + proof
    return a, (cut - arm)/(103*f)


if __name__ == '__main__':
    random.seed(87)
    print('Error of the car centre, mm (minus = short, plus = past the mark). 99 % lie between from and to. "fast" = reaches the stop beam above creep.')
    print('"push 2", "push 3": share of visits in which the machine moves the car by 2 or 3 mm and the picture changes.')
    print(f'{"":<52}{"middle":>6}{"from":>7}{"to":>7}{"worst":>6}{"in +-8":>8}{"fast":>8}{"overrun":>9}{"push 2":>8}{"push 3":>7}')
    for r in ('old pull', 'old push'): spread(f'first version, car 200, pairs +-6, {r[4:]}', H=100, rule=r, D=6.0, wait=0)
    for D, w in ((6.0, 0), (6.0, .1), (8.0, 0), (8.0, .1)): spread(f'new creep rule, car 225, pairs +-{D:.0f}, wait {w} s, pull', D=D, wait=w, rule='pull')
    for H in (112.5, 100):
        for r in ('pull', 'push'): spread(f'PROPOSED: car {2*H:.0f}, pairs +-8, wait 0.1 s, {r}', H=H, rule=r)
    spread('the same at B, car 225, push', rule='push', arm=480)
    for c in (10, 20, 30): spread(f'proposed, creep {c}, car 225, pull', rule='pull', creep=c)
    spread('stopped by the node cut, creep 15, pull', rule='pull', path='cut')
    print('posts set for the wrong car:')
    for p, h in ((100, 112.5), (112.5, 100)):
        for r in ('pull', 'push'): spread(f'  posts for {2*p:.0f}, car {2*h:.0f}, {r}', H=h, posts=p, rule=r)
    events()

    print('\nTime, s (E). From the start of the raise at A (limit 38) to the car in place; pushed with 4 s for the proving move.')
    print('Raise started 1 m before the signal (arms design) or 8.5 s before it at the measured speed. In brackets: arm beam to mark.')
    for H in (112.5, 100):
        for r, cut in (('pull', 825), ('push', 1000)):
            g = lambda f, by_time: sum(times(r, H, cut, 450, f)) + (8.5 if by_time else 1000/(103*f))
            low = [next(f/100 for f in range(50, 131) if g(f/100, b) <= 38) for b in (False, True)]
            print(f'  car {2*H:.0f} {r}ed:', ', '.join(f'{f:.0%} speed {g(f, False):.0f} or {g(f, True):.0f} ({times(r, H, cut, 450, f)[0]:.0f})' for f in (1, .9, .8, .7)),
                  f'; slowest speed that meets 38 s: {low[0]:.0%} or {low[1]:.0%}')
    print('  B, arm beam to mark at 100 % and 70 %:', ', '.join(f'{r}ed {times(r, 112.5, 1100, 480, 1)[0]:.0f} and {times(r, 112.5, 1100, 480, .7)[0]:.0f}' for r in ('pull', 'push')))

    print('\nReturn from B to A (E, lengths from the map): the loop 11.3 m, backing 3.1 m')
    loop, a = 11300/97.5, times('push', 112.5, 1000, 450, 1)[0]     # 97.5 mm/s: average of a delivery in the map model
    for v in (103, 55): print(f'  forward round the loop {loop:.0f} s; backing at {v} mm/s {(3100 - 562.5)/v + a:.0f} s; saved {loop - (3100 - 562.5)/v - a:.0f} s')

    print('\nDead rails, pushed train at Slow. Run-on 50, or 310 with a 3 s keep-alive.')
    print('Uncoupled: the car leaves the locomotive when the rails die and rolls 54 alone (drag 0.01); bound: 50 coupled, then 54 more.')
    for place, half, arm, path in (('A 1.65', 825, 450, 95), ('A side of 1.00', 1000, 450, 95), ('A side of 1.06', 1060, 450, 95), ('B 1.97', 985, 480, 122), ('B 2.20', 1100, 480, 122)):
        for L in (441, 466):
            x = [half - L - r - arm for r in (50, 54, 104, 310)]
            print(f'  {place:<15} train {L}: car front before the arm: coupled {x[0]:.0f}, uncoupled {x[1]:.0f}, bound {x[2]:.0f}, keep-alive {x[3]:.0f};'
                  f' before the machine path: {x[0] + arm - path:.0f}, bound {x[2] + arm - path:.0f}, keep-alive {x[3] + arm - path:.0f}')
    print('  pulled: nose before the arm (last pickup 220 behind the nose, run-on 50): A side of 0.825', 825-220-50-450, '; B side of 1.10', 1100-220-50-480)
    print('  car alone from 103, 50, 30, 15 mm/s:', ', '.join(f'{v*v/(2*.01*G):.0f}' for v in (103, 50, 30, 15)))
