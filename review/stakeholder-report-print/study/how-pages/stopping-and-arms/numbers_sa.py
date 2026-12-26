"""Every calculated or simulated number of these pages that is not printed in the design files. Writes numbers.json.  python -I numbers_sa.py
Uses backing-design/stop_model.py (stop model, 40,000 runs per case) unchanged. Nothing is measured."""
import importlib.util, io, json, math, os, random
D = os.path.dirname(os.path.abspath(__file__))
S = importlib.util.spec_from_file_location('stop_model', os.path.join(D, '..', '..', 'backing-design', 'stop_model.py')); M = importlib.util.module_from_spec(S); S.loader.exec_module(M)
N = 40000; out = {}
def nominal(H=112.5, arm=450., lag=.2, b=80., f=1.0):
    """pulled car at table speed: way to go (mm), speed, time from the arm beam; reaction 0.2 s and braking 80 mm/s2 as in stop_model.leg"""
    go = arm + H + 241; v = 103.*f; t = 0.; dt = .002; goal = v; q = [(0., 50.*f)]; creep = 16 + .33*50*f + (50*f)**2/60; tr = []; ev = {}; armed = 0
    marks = {'b1': H + 8 + H + 241, 'b2': H - 8 + H + 241, 'arm clear': arm - H, 'b3': 2*H + 241 - H + 8 - 112.5 + 112.5 - 0, 'creep': creep, 'stop beam': 8.}
    marks['b3'] = H + 241 - (H - 8); marks['b4'] = H + 241 - (H + 8)
    while v > 0 or t < 1:
        for k, g in marks.items():
            if k not in ev and go <= g: ev[k] = round(t, 1); q += [(t, 15.*f)] if k == 'creep' else [(t + .1, 0.)] if k == 'stop beam' else []
        for a, g in q:
            if t >= a + lag: goal = g
        v = max(goal, v - b*dt) if v > goal else v
        go -= v*dt; t += dt; tr.append((round(t, 2), round(go, 1), round(v, 1)))
    ev['rest'] = (round(t, 1), round(go, 1)); return ev, tr[::25] + [tr[-1]]
random.seed(87)
ev, tr = nominal(); out['pull'] = ev; out['trace'] = tr
for c in (10, 15, 20, 30):
    e = sorted(M.arrival('pull', creep=float(c))[0] for _ in range(N)); h = [0]*60
    for x in e: h[max(0, min(59, int(math.floor(x)) + 15))] += 1
    out[f'hist{c}'] = [round(x/N, 5) for x in h]; print(c, 'middle', round(e[N//2], 1), '99 %', round(e[N//200], 1), round(e[-N//200], 1), 'worst', round(e[-1]), 'in 8:', sum(abs(x) <= 8 for x in e)/N)
print('events', ev)
g = [2*112.5/v for v in (35, 50, 65)]; print('b1 to b3, 225 mm:', [round(x, 2) for x in g]); print('creep point', [(v, round(16 + .33*v + v*v/60, 1)) for v in (35, 50, 65)])
print('overrun at creep 19.5 mm/s:', 8 + 19.5*.04 + 19.5**2/60, '+ slack 3; at 65 mm/s:', 8 + 65*.04 + 65**2/60)
# guard and dead rail: histogram of the front, B
def ends(half, arm, b, slack, guard=None, v0=103.):
    r = []
    for _ in range(N):
        v, a, go = v0*random.uniform(.7, 1.3), math.exp(random.uniform(math.log(30), math.log(300))), b
        if guard: go = min(go, half - guard + v*random.uniform(.15, .25))
        r.append(half - go - v*v/2/a - sum(random.uniform(1, 3) for _ in range(slack)) - arm)
    r.sort(); return [round(r[0]), round(r[N//100]), round(r[N//2]), round(r[-N//100]), round(r[-1])]
out['A'] = {n: [ends(h, 450, b, s) for h in (1000, 825)] for n, b, s in (('loco', 220, 0), ('car', 466, 1), ('freight', 410, 0))}
out['B'] = {n: [ends(1100, 480, b, s), ends(1100, 480, b, s, 900)] for n, b, s in (('loco', 220, 0), ('car', 466, 1), ('freight', 410, 0), ('ends', 1820, 0), ('six', 1820, 7), ('twenty', 5110, 21))}
print('A 1000, 825 [worst, 1 %, middle, 99 %, best]', out['A']); print('B dead only, with guard', out['B'])
print('run-on v2/2a:', [(v, a, round(v*v/2/a)) for v in (72, 103, 134) for a in (30, 106, 300)])
# arm
for w in (0, 45, 75, 85): print(w, 'deg: tip at', round(88 - 113*math.cos(math.radians(w)), 1), 'from the track centre,', round(16 + 113*math.sin(math.radians(w)), 1), 'high; free of the outline', round(88 - 113*math.cos(math.radians(w)) - 22.5, 1))
for r in (20, 45, 61, 113): print('r', r, 'up', round(204/r, 2), 'N, down', round(17.6/r, 2), round(6.6/r, 2), 'N')
I = 6*.5**3/12; Mo = 2000*I*math.pi/2/15; print('neck: I', I, 'moment at 90 deg', round(Mo, 1), 'N mm; force at the track centre', round(Mo/(88 - 53.5), 2), 'N; strain', .5*math.pi/2/2/15, 'bend radius', 15/(math.pi/2))
print('angles per s', 85/6, 85/7, 85/10, 85/11, ' 75 of 85 deg:', 75/85); print('blade', 113*3*1.2*1.24e-3, 'g')
print('clear point', [(v, round(v*v/2/10.27 + .5*v)) for v in (154, 103)]); print('timer clock', 8192/47, 'Hz, Q8 period', 47/32, [x/32 for x in (44.5, 49.5)])
print('coils A', 2*41.7 + 60, 'B', 2*41.7 + 30 + 60)
json.dump(out, io.open(os.path.join(D, 'numbers.json'), 'w'))
