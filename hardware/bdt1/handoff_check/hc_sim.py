"""2D roll of the can from the wall plate edge into the gondola (EST: simple contact model, not a test).
Axes: x from the wall face, z above the rail top, mm. Disc with spring contacts; the liquid does not turn with the shell.
Copied numbers: ../pusher_test_p3/lifter_model_p3.py (plate, land), ../basket_gondola_print/gondola_print.py (floor, step, pad, roof)."""
import math
R, M_CAN, G = 33.1, 0.39, 9.81
XT = 193.0                      # nominal track centre from the wall
# unloader, x from the track centre at the moment of roll-over (travel 27.20)
RE, BOT, LP, FEATHER, BETA = 1.5, 18.0, 23.5, 0.8, 7.2
XE, ZWC = -32.5962 + 27.1976, 20.0673
LAND_END = -57.6
START = (-5.3986, 54.6673)
# gondola, local axes; local 0 is 55.1 from the wall and 11.218 above the rail top when parked at the top
X0, Z0 = 55.1, 11.218
XC, T2 = 40.1, math.tan(math.radians(2.0))
fl = lambda x: (x - XC) * T2
SILL = fl(56) + 2.5 + 21 * T2                    # 3.789 platform front edge
def roof():
    cx, a, b, zs = 38.5, 36.5, 14.0, 62.0        # underside of the roof half shell, edge at x 36
    return [(cx - a * math.cos(t), zs + b * math.sin(t)) for t in [i * 0.08 for i in range(2, 19)] if cx - a * math.cos(t) < 36.0] + [(36.0, zs + b * math.sqrt(1 - ((36 - cx) / a) ** 2)), (36.0, 78.0)]
def features(dx, dz):
    """segments (ax, az, bx, bz, radius, body): body 0 unloader, 1 gondola floor, 2 pad, 3 roof. dx track further from the wall, dz station higher."""
    t = XT + dx; s = []
    sb, cb = math.sin(math.radians(BETA)), math.cos(math.radians(BETA)); top = lambda u: ZWC + RE / cb - u * sb / cb
    xr = XE + RE - LP
    U = [(XE - RE * sb, ZWC + RE * cb), (xr, top(XE - xr)), (xr, BOT), (LAND_END, BOT), (LAND_END, BOT - 20)]
    s.append((XE + t, ZWC + dz, XE + t, ZWC + dz, RE, 0))
    for a, b in zip(U[:-1], U[1:]): s.append((a[0] + t, a[1] + dz, b[0] + t, b[1] + dz, 0.0, 0))
    F = [(77, SILL - 20), (77, SILL), (56, fl(56) + 2.5), (56, fl(56)), (0, fl(0))]
    for a, b in zip(F[:-1], F[1:]): s.append((a[0] + X0, a[1] + Z0, b[0] + X0, b[1] + Z0, 0.0, 1))
    s.append((7 + X0, 16 + Z0, 7 + X0, 40 + Z0, 0.0, 2))
    r = roof()
    for a, b in zip(r[:-1], r[1:]): s.append((a[0] + X0, a[1] + Z0, b[0] + X0, b[1] + Z0, 0.0, 3))
    return s


def run(dx=0.0, dz=0.0, v0=0.04, kf=50.0, kp=20.0, e=0.3, ep=0.4, mu=0.3, m=M_CAN, ji=0.10, dt=2e-5, T=2.5, out=1e-3):
    """kf, kp N/mm (floor on the cart, foam pad). e, ep restitution. ji: turning inertia as a share of m R^2. Returns a dict and the path."""
    S = features(dx, dz); x, z = START[0] + XT + dx, START[1] + dz; vx, vz, w = -v0 * 1000, 0.0, 0.0      # mm/s
    zeta = lambda q: -math.log(q) / math.sqrt(math.pi ** 2 + math.log(q) ** 2)
    c = {b: 2 * zeta(q) * math.sqrt(k * 1000 * m) / 1000 for b, k, q in ((0, 200.0, e), (1, kf, e), (2, kp, ep), (3, kf, e))}; K = {0: 200.0, 1: kf, 2: kp, 3: kf}   # c N.s/mm
    J = ji * m * R * R                                                   # kg mm^2
    P = []; mx = dict(M=0.0, Mmin=0.0, Ffloor=0.0, Fpad=0.0, Froof=0.0); vland = vsill = vpad = None; roofgap = 99.0; t = 0.0; nout = 0.0; back = 0.0; still = 0; hit_pad = False; n = int(T / dt); fh = Fh = 0.0
    for i in range(n):
        fx, fz, tq = 0.0, -m * G, 0.0; Mg = 0.0; hits = []
        for ax, az, bx, bz, r, body in S:
            ux, uz = bx - ax, bz - az; L2 = ux * ux + uz * uz
            q = 0.0 if L2 == 0 else ((x - ax) * ux + (z - az) * uz) / L2; q = 0.0 if q < 0 else (1.0 if q > 1 else q)
            px, pz = ax + q * ux, az + q * uz; nx, nz = x - px, z - pz; d = math.sqrt(nx * nx + nz * nz)
            if body == 3 and d - R < roofgap: roofgap = d - R
            if d < R + r:
                nx /= d; nz /= d; pen = R + r - d
                for h in hits:
                    if h[0] * nx + h[1] * nz > 0.9995:                    # same contact seen from two touching segments
                        if pen > h[2]: h[:] = [nx, nz, pen, px, pz, body]
                        break
                else: hits.append([nx, nz, pen, px, pz, body])
        for nx, nz, pen, px, pz, body in hits:
            vn = vx * nx + vz * nz; Fn = K[body] * pen - c[body] * vn
            if Fn <= 0: continue
            tx, tz = nz, -nx; vt = vx * tx + vz * tz + w * R * 1.0        # surface speed at the contact, w turning so that rolling gives vt = 0
            Ft = -mu * Fn * max(-1.0, min(1.0, vt / 5.0))
            ffx, ffz = Fn * nx + Ft * tx, Fn * nz + Ft * tz; fx += ffx; fz += ffz; tq += Ft * R
            if body >= 1:
                gx, gz = -ffx, -ffz                                      # on the gondola; pitch about the cart centre, + = front down
                Mg += (-gz) * (px - 30.0) + gx * (pz - Z0 - 15.207)
                key = {1: "Ffloor", 2: "Fpad", 3: "Froof"}[body]; mx[key] = max(mx[key], Fn)
                if body == 2 and not hit_pad: hit_pad = True; vpad = -vx / 1000
        mx["M"] = max(mx["M"], Mg / 1000); mx["Mmin"] = min(mx["Mmin"], Mg / 1000)
        vx += fx / m * 1000 * dt; vz += fz / m * 1000 * dt; w += tq / J * 1000 * dt
        x += vx * dt; z += vz * dt; t += dt
        if vland is None and x <= LAND_END + XT + dx: vland = -vx / 1000
        if vsill is None and x <= X0 + 77: vsill = -vx / 1000
        if hit_pad: back = max(back, x - X0 - XC)
        if t >= nout: P.append((t, x, z)); nout += out
        still = still + 1 if abs(vx) + abs(vz) < 1.0 else 0
        if still * dt > 0.15 or z < -60 or x > XT + dx + 40: break
    xl, zl = x - X0, z - Z0
    where = "rest" if abs(xl - XC) < 0.6 else ("gap" if 77 < xl < 80.3 + dx + 5 else ("on the land or plate" if xl >= 80.3 + dx else "in gondola, not on the pad"))
    if z < -60: where = "lost"
    return dict(dx=dx, dz=dz, where=where, x_local=round(xl, 2), t=round(t, 3), v_land_end=vland, v_sill=vsill, v_pad=vpad, back_off_pad=round(back, 2), roof_gap=round(roofgap, 2), **{k: round(v, 3) for k, v in mx.items()}), P


if __name__ == "__main__":
    for kw in (dict(), dict(kf=200., kp=60.), dict(kf=20.), dict(ep=0.8, e=0.6), dict(dz=-3.5), dict(dz=8.), dict(dx=8.)): print(kw, run(**kw)[0])
