"""2D side-view simulation of a can rolling off the tilted cart floor, down a short ramp and onto the flat car.
x = 0 track centre, z = 0 top of rail, mm / kg / s. Elevator on the left. Estimates: car 0.13 kg, can 0.372 kg."""
import math, sys
import pymunk

R, M_CAN, M_CAR = 33.1, 0.372, 0.13
DECK, RAIL_H, RAIL_X = 13.0, 3.5, 14.5      # car deck above rail top, car side rail height and inner face
SEAT = DECK + 2.0                            # underside of the can when seated in the saddles
TIP = (-21.0, SEAT + 5.0)                    # end of the ramp
RAMP_DEG, EDGE_X, FLOOR_L = 8.0, -55.0, 94.0


def arc(x):
    return SEAT + R - math.sqrt(R * R - x * x)


def run(tilt, saddle=True, wall=True, guide=True, k=0.3, e=0.3, mu=0.35, wall_x=36.0, far=26.0, near=-17.0, T=3.0, trace=None, offset=0.0, inner=0.0):
    s = pymunk.Space(); s.gravity = (0, -9810); s.iterations = 60; s.collision_slop = 0.02
    st = s.static_body

    def seg(a, b, r=0.3, fr=mu, el=e):
        g = pymunk.Segment(st, a, b, r); g.friction = fr; g.elasticity = el; s.add(g); return g
    top = (EDGE_X, TIP[1] + (TIP[0] - EDGE_X) * math.tan(math.radians(RAMP_DEG)))
    back = (EDGE_X - FLOOR_L * math.cos(math.radians(tilt)), top[1] + FLOOR_L * math.sin(math.radians(tilt)))
    seg(TIP, top); seg(top, back); seg((TIP[0], TIP[1]), (TIP[0] - 4, TIP[1] - 12))
    seg((-100, -5), (100, -5))
    for sx in (-1, 1):
        seg((sx * 7.6, -.3), (sx * 9.6, -.3), .3, .3, .1)                  # rails
        seg((sx * 7.0, -.3), (sx * 7.0, -2.5), .1, .1, .1)                  # gauge face, flange stays inside
    if wall: seg((wall_x + .5, SEAT + 14), (wall_x + .5, SEAT + 55), .5, .4, e)
    if guide:
        seg((20.0, DECK - 5), (20.0, DECK - 1), .5, .2, .1); seg((-20.0, DECK - 5), (-20.0, DECK - 1), .5, .2, .1)
    ic = k * M_CAN * R * R
    can = pymunk.Body(M_CAN, ic)
    t = math.radians(tilt); d = FLOOR_L - R - 1
    can.position = (EDGE_X - d * math.cos(t) + (R + .3) * math.sin(t), top[1] + d * math.sin(t) + (R + .3) * math.cos(t))
    c = pymunk.Circle(can, R); c.friction = mu; c.elasticity = e; s.add(can, c)
    car = pymunk.Body(M_CAR, M_CAR * (36 ** 2 + 12 ** 2) / 12); car.position = (offset, 8.0)
    sh = []

    def poly(p, fr=mu):
        sh.append(pymunk.Poly(car, [(x, z - 8.0) for x, z in p])); sh[-1].friction = fr; sh[-1].elasticity = .2
    poly([(-18, DECK - 3), (18, DECK - 3), (18, DECK), (-18, DECK)])
    for sx in (-1, 1):
        poly([(sx * RAIL_X, DECK), (sx * (RAIL_X + 1), DECK), (sx * (RAIL_X + 1), DECK + RAIL_H), (sx * RAIL_X, DECK + RAIL_H)])
        poly([(sx * 7.4, 0), (sx * 9.4, 0), (sx * 9.4, DECK - 3), (sx * 7.4, DECK - 3)], .3)
        poly([(sx * 6.6, -.7), (sx * 6.2, -.7), (sx * 6.2, 3), (sx * 6.6, 3)], .1)
    if saddle:
        n = 24; xs = [near + (far - near) * i / n for i in range(n + 1)]
        for a, b in [q for q in zip(xs, xs[1:]) if abs(q[0] + q[1]) / 2 >= inner]:
            lo = DECK + (0 if abs((a + b) / 2) < 14 else 4.2)
            poly([(a, lo), (b, lo), (b, max(arc(b), lo + .3)), (a, max(arc(a), lo + .3))])
    s.add(car, *sh)
    dt, mx, mxv, tin = 1 / 24000, 0.0, 0.0, None
    for i in range(int(T / dt)):
        s.step(dt); mx = max(mx, abs(math.degrees(car.angle))); mxv = max(mxv, can.velocity.length)
        if trace is not None and i % 240 == 0: trace.append((i * dt, *can.position, can.angle, *car.position, car.angle))
        if tin is None and abs(can.position.x - car.position.x) < 2.5 and can.velocity.length < 15: tin = i * dt
    seated = abs(can.position.x - car.position.x) < 2.5 and abs(can.position.y - (SEAT + R)) < 2.5 and abs(math.degrees(car.angle)) < 3
    return dict(ok=seated, can=(round(can.position.x, 1), round(can.position.y - SEAT - R, 1)), car_now=round(math.degrees(car.angle), 1), car_max=round(mx, 1), vmax=round(mxv), t=None if tin is None else round(tin, 2))


if __name__ == "__main__":
    for name, kw in (("bare car", dict(saddle=False, wall=False, guide=False)), ("saddles only", dict(wall=False, guide=False)),
                     ("saddles + wall", dict(guide=False)), ("saddles + wall + guides", {}), ("bare car + wall + guides", dict(saddle=False))):
        for tilt in (4, 6, 9, 12):
            for k in (.15, .45):
                print("%-26s tilt %2d k %.2f" % (name, tilt, k), run(tilt, k=k, **kw))
