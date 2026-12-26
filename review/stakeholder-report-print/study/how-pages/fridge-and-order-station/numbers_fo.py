"""Every calculated number on the fridge and order station pages.   python -I numbers_fo.py
Inputs: designer's fridge figures (issue 172, saved text 2026-12-25), lift design, order station program and case files. Nothing is measured unless said."""
import math
G = 9.81; W = .39*G                                          # can: 0.39 kg, the designer's assumption
if __name__ == '__main__':
    print('weight of a can', round(W, 2), 'N; 24 cans', round(24*.39, 1), 'kg')
    print('--- barrel'); R, px, r = 38, 16, 34; x = (R*R - r*r + px*px)/(2*px); h = math.sqrt(R*R - x*x)
    print('pocket mouth', 2*h, 'mm, half angle', round(math.degrees(math.atan2(h, x)), 1), 'round back', round(360 - 2*math.degrees(math.atan2(h, x)), 1))
    for n, T in ((1, .34), (2, .70), (3, 1.06)): print(n, 'cans', T, 'Nm: lever', round(T/(n*W)*1000, 1), 'mm =', round(T/(n*W)*1000*math.pi/180, 2), 'mm per degree')
    print('full box 0.92 Nm = weight of', round(.92/(1.06/3), 2), 'cans')
    for nm, T in (('motor direct', .59), ('motor x3', 1.77), ('brake direct', .5), ('brake x3', 1.5)): print(nm, T, 'against .92:', round(T/.92, 2), ' against 1.06:', round(T/1.06, 2), ' against .4:', round(T/.4, 2))
    print('gear ratio needed for brake 0.5 to hold .92:', round(.92/.5, 2), ' 1.06:', round(1.06/.5, 2))
    print('95 deg at 1.8 deg/step', round(95/1.8, 1), 'full steps; x3', round(95*3/1.8, 1), '; both strokes x3', round(2*95*3/1.8), '; 1 deg barrel =', round(3/1.8, 2), 'steps')
    a = G*math.sin(math.radians(5))/1.3; d = (351 - 221.7)/1000; print('roll 5 deg', round(d*1000), 'mm', round(math.sqrt(2*d/a), 2), 's', round(math.sqrt(2*d*a), 2), 'm/s without losses; drop 17 mm', round(math.sqrt(2*.017/G)*1000), 'ms, energy', round(W*.017*1000), 'mJ')
    a4 = G*math.sin(math.radians(4))/1.3; print('4 deg ramp: pull', round(W*math.sin(math.radians(4)), 3), 'N; accel', round(a4, 2), '; 5 deg pull', round(W*math.sin(math.radians(5)), 3))
    print('--- flap: rests at 14.5 deg on its seat, 75 mm long, 11 g, hinge 247.6/878.8, can path 221.7/913.3 -> 275/919.4 -> 351/926')
    hx, hy, L, rc = 247.6, 878.8, 75., 32.3
    def path(x): return 913.3 + (x - 221.7)*(919.4 - 913.3)/(275 - 221.7) if x < 275 else 919.4 + (x - 275)*(926 - 919.4)/76
    def ang(x):
        y = path(x); dx, dy = x - hx, y - hy; D = math.hypot(dx, dy)
        if D <= rc: return None
        al = math.asin(rc/D); t = math.atan2(dx, dy) + al; c = math.sqrt(D*D - rc*rc)
        if c > L:                                                      # edge of the flap rides on the can
            k = (D*D + L*L - rc*rc)/(2*D*L)
            if abs(k) > 1: return None
            t = math.atan2(dx, dy) + math.acos(k)
        return math.degrees(t)
    prev = None; best = 0
    for i in range(2217, 3510, 5):
        x = i/10; t = ang(x)
        if t is not None and prev is not None and t > 14.5:
            M = .011*G*(L/2000)*math.sin(math.radians(t)); F = M*math.radians(t - prev)/(.0005)
            if F > best: best, at, tt = F, x, t
            if i % 50 == 7 or i % 100 == 0: print(f'  x {x:.0f} flap {t:.0f} deg, moment {M*1000:.2f} mNm, push {F*1000:.0f} mN')
        prev = t
    print('largest push needed', round(best, 3), 'N at x', at, 'flap', round(tt), 'deg; top moment', round(.011*G*.0375*1000, 2), 'mNm')
    xs = [i/10 for i in range(2217, 3510) if ang(i/10) and ang(i/10) > 14.5]; print('flap off its seat from x', xs[0], 'to', xs[-1], 'max', max(ang(q) for q in xs))
    print('--- heat (check of the designer\'s 32 W): room 22, box 4, XPS 0.033 W/mK, films 0.17, door two panes 2.8 W/m2K')
    k, f, dT = .033, .17, 18; A = dict(sides=(2*.246*1.018, .025), back=(.285*1.018, .05), ends=(2*.285*.246, .05)); s = 0
    for n, (a, t) in A.items(): q = a*dT/(t/k + f); s += q; print(' ', n, round(a, 3), 'm2', round(t*1000), 'mm U', round(1/(t/k + f), 2), round(q, 1), 'W')
    q = .285*1.018*2.8*dT; s += q; print('  door', round(.285*1.018, 3), round(q, 1), 'W; outlet 2 to 3 W; total', round(s + 2, 1), 'to', round(s + 3, 1))
    E = .355*4.18*18; print('one can 22 to 4 C:', round(E, 1), 'kJ; 24 cans', round(24*E), 'kJ;', [(hh, round(24*E*1000/3600/hh, 1)) for hh in (6, 12, 24)], 'W on top')
    print('capacity needed 24 h', round(32 + 24*E*1000/86400, 1), ' 12 h', round(32 + 24*E*1000/43200, 1))
    g = lambda T, RH: (lambda z: 243.12*z/(17.62 - z))(math.log(RH) + 17.62*T/(243.12 + T)); print('dew point 22 C at 30, 40, 50, 60 %:', [round(g(22, q), 1) for q in (.3, .4, .5, .6)])
    print('air flow to carry 32 W at 5 K:', round(32/(1.27*1005*5)*3600, 1), 'm3/h;  at 3 K', round(32/(1.27*1005*3)*3600, 1))
    print('--- thermistor 10 k to 0 V, 10 k to 3.3 V, B 3950 example')
    for T in (-30, -10, 0, 1, 4, 7, 10, 25, 50): rr = 10*math.exp(3950*(1/(T + 273.15) - 1/298.15)); print(' ', T, 'C', round(rr, 1), 'k', round(3.3*rr/(rr + 10), 2), 'V')
    print('filter 4.7 k x 100 nF', 4700*1e-7*1000, 'ms')
    print('two switches', {n: round(3.3*q/(q + 10), 2) for n, q in (('both closed', 2.2), ('a open', 6.9), ('b open', 12.2), ('both open', 16.9))})
    print('--- order station'); b = 10/9600*1000
    for m in ('TAP 12 04A1B2C3', 'TAP 9999 04A1B2C3D4E5F6', 'OK 12', 'HB', 'QUEUED 12', 'ACK OK 12', 'STATE ACCEPTED', 'STATE READING'): print(' ', m, len(m) + 1, 'characters', round((len(m) + 1)*b, 1), 'ms')
    etu = 128/13.56e6; print('bit', round(etu*1e6, 2), 'us; rate', round(1/etu/1000, 1), 'kbit/s; subcarrier', 13.56e6/16/1e3, 'kHz; wavelength', round(299.79/13.56, 1), 'm')
    by4 = 2 + 2 + 5 + 9 + 3; print('card dialogue 4 byte number', by4, 'bytes, bits', 9 + by4*9 + 8, round((9 + by4*9 + 8)*etu*1000, 2), 'ms; 7 byte adds', round(19*9*etu*1000, 2), 'ms (without waiting times)')
    def cap(c, br): t = sum(int(q*br*.6) for q in c)*24*20/255; return round(t), round(min(1, 300/t), 2) if t else 1
    for n, c, br in (('blue idle top', (0, 60, 255), .35), ('green full', (0, 255, 40), 1), ('red flash', (255, 0, 0), 1), ('fault', (255, 0, 0), .08), ('offline top', (255, 0, 0), .15)): print(' ', n, cap(c, br), 'mA, factor')
    for n, c in (('blue spin', (0, 60, 255)), ('amber spin', (255, 110, 0))): print(' ', n, round(sum(sum(int(q*.6*(1 - j/6)**2) for q in c) for j in range(6))*20/255), 'mA')
    print('ring data 24 x 24 bits x 1.25 us =', 24*24*1.25, 'us'); print('LED input needs 0.7 x 5.0 =', 3.5, ' 0.7 x 4.2 =', round(.7*4.2, 2), 'V')
    print('blue spin one turn', 24*35, 'ms; green fill', 24*40, 'ms; green chase', 24*60, 'amber', 24*80)
