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
