"""Sums behind the loading lift pages, on top of lift-design/waiting_model.py. mm, s, kg, N, W.   python -I numbers_ll.py
Speeds: main.py of the lift program (PR 189). Ramp, floor, can: make_unloading_test.py and roll_simulation.py (feature/bos1-rfid-housing). Nothing is measured."""
import math
FAST, SLOW, ACC, G = 150.0, 25.0, 250.0, 9.81
def prof(d, slow=100.0, marks=()):
    x = t = 0.0; v = 5.0; dt = 1e-4; out = {}; pts = [(0, 0, 5)]
    while x < d:
        goal = SLOW if x >= d - slow else FAST
        v = min(goal, v + ACC*dt) if v < goal else max(goal, v - ACC*dt)
        x += v*dt; t += dt
        for m in marks:
            if m not in out and x >= m: out[m] = (round(t, 2), round(v))
        if len(pts) < t/0.05: pts.append((t, x, v))
    return t, out, pts
if __name__ == '__main__':
    print('up from -150 to +24:', prof(174, marks=(10, 40, 50, 124, 150, 174))[:2], ' marks = leaves S-WAIT -140, Z2 -110, Z1 -100, rail 0-26..')
    print('down from +24:', prof(174, marks=(24, 124, 134, 164, 174))[:2], ' marks = rail, Z1, Z2, S-WAIT closes')
    print('bottom -2208 to -140/-150:', prof(2058, marks=(45, 1958, 2048, 2058))[:2])
    print('accel distance', FAST**2/2/ACC, 'time', FAST/ACC)
    r = 40/2/math.pi/1000
    print('pulley', r*1000, 'rpm', FAST/40*60, 'step rate', FAST*80, 'full steps/s', FAST*5, 'mm per full step', 40/200)
    for m in (.772, .9, 1.5): print(f'  {m} kg: weight {m*G:.1f} N, torque {m*G*r:.3f}, accel adds {m*.25:.2f} N = {m*.25*r*1000:.1f} mNm; power {m*G*.15:.1f} W; brake force {.5/r:.0f} N, margin {.5/(m*G*r):.1f}')
    print('ROLL: floor hinged at its front edge, lifted at 25 mm/s; can starts 59.9 mm behind the edge; then 33.3 mm of ramp at 8 deg')
    for deg in (5, 8, 12):
        for k in (.15, .3, .45):
            s = v = t = 0.0; dt = 1e-4; te = None; L = 94; h = L*math.sin(math.radians(deg))
            while s < 59.9 + 34:
                a = math.asin(min(25*t, h)/L) if s < 59.9 else math.radians(8)
                v += G*1000*math.sin(a)/(1 + k)*dt; s += v*dt; t += dt
                if te is None and s >= 59.9: te = t, v
            print(f'  {deg} deg, inertia factor {k}: back edge lifted {h:.1f} mm in {h/25:.2f} s; at the edge {te[0]:.2f} s {te[1]:.0f} mm/s; at the ramp tip {t:.2f} s {v:.0f} mm/s; energy {.5*.372*(1+k)*(v/1000)**2*1000:.0f} mJ')
    e = .372*G*(59.9*math.sin(math.radians(8)) + 34*math.sin(math.radians(8)) + 5)/1000
    print(f'  total drop energy to the seat {e*1000:.0f} mJ')
    TR = math.tan(math.radians(8)); tz = 19.0; hz = tz + 37.5*TR - 4*math.cos(math.radians(8)); print('  floor top at the front edge', round(hz + 4, 2), ' ramp start z', round(tz + (54.8 - 21.5)*TR, 2))
    for i in ((3.3*x/(x + 10)) for x in (2.2, 6.9, 12.2, 16.9)): print('  ladder V', round(i, 2))
    print('--- added by the checker ---')
    J = 8e-6; mr = J/r**2; F = .5/r
    print(f'rotor {J} kg m2 (assumed in waiting_model.py) counts as {mr:.3f} kg at the belt')
    for m in (.772, 1.5):
        ge = G*m/(m + mr); ab = (F - m*G)/(m + mr)
        print(f' {m} kg: falls with {ge:.2f} m/s2 while motor and brake are off; brake slows it with {ab:.0f} m/s2')
        for d in (.05, .1):
            v = .15; ts = v/ge; up = v*v/2/ge; tf = d - ts; sink = ge*tf*tf/2; vf = ge*tf; sd = v*d + ge*d*d/2 + (v + ge*d)**2/2/ab
            print(f'  grips after {d*1000:.0f} ms: standing {ge*d*d/2*1000:.0f} + {(ge*d)**2/2/ab*1000:.1f} mm; rising: up {up*1000:.1f} mm in {ts*1000:.0f} ms, then down {(sink + vf*vf/2/ab)*1000:.0f} mm (bound without gravity {v*d*1000:.0f}); sinking {sd*1000:.0f} mm')
    print('motor torque at 225 rpm', [(m, round((m*G + m*.25)*r + J*.25/r, 4)) for m in (.772, 1.5)], ' per N of friction', round(r, 4))
    print('capacitor 470 uF at 24 V', .5*470e-6*24**2, 'J')
    print('fast time limit of main.py', 2232/150 + 150/250 + 100/25 + 3, 's; parts of the trip to the waiting place: 45 mm, ', 2058 - 45 - 100, 'mm in', (2058-145)/150, 's; 43.75 mm in 0.5 s; 56.25 mm in 2.25 s')
    print('car tips sideways at', (.372 + .13)*G*8.4/47.1, 'N at the height of the can; foam, 42 mJ over 1.5 mm:', .042/.0015, 'N mean')
    arc = 14 + 33.3 - math.sqrt(33.3**2 - 14.35**2); print('strip edge at', round(arc, 2), 'mm; lip 19.0 is', round(19 - arc, 2), 'above; car side rail edge 16.5')
    # when does the can cut the beam at x = -44, z = 50 : centre path from the floor, hinge front edge
    t8 = math.radians(8); s = v = t = 0.0; dt = 1e-4; b = [None, None]
    while s < 59.9 + 60:
        a = math.asin(min(25*t, 94*math.sin(t8))/94) if s < 59.9 else t8
        v += G*1000*math.sin(a)/1.3*dt; s += v*dt; t += dt
        if s < 59.9: u = 59.9 - s; cx = -59.6 - u*math.cos(a) + 37.1*math.sin(a); cz = 20.3 + u*math.sin(a) + 37.1*math.cos(a)
        else: q = (s - 59.9)*math.cos(t8); cx = -59.6 + 37.1*math.sin(t8) + q; cz = 19 + (-21.5 - (cx - 33.1*math.sin(t8)))*math.tan(t8) + 33.1*math.cos(t8)
        d = math.hypot(cx + 44, cz - 50)
        if b[0] is None and d < 33.1: b[0] = t
        if b[0] and b[1] is None and d > 33.1: b[1] = t
    print('opening beam blocked from', b, 's after the start of the tip (free roll, no foam)')
    for R1 in ((2.2, 'both closed'), (6.9, 'a open'), (12.2, 'b open'), (16.9, 'both open')):
        x = R1[0]; print('  ', R1[1], 'min', round(3.3*x*.99/(x*.99 + 10.1), 3), 'max', round(3.3*x*1.01/(x*1.01 + 9.9), 3), '(1 % resistors)')
