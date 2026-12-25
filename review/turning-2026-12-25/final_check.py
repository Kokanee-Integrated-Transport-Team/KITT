"""Third check of the turning design, with the new legs TB and TS as drawn in turning.svg. Paper only, nothing measured.
Written from scratch: uses nothing from polarity.py, turning_check.py or attack_check.py. Usage: python -I final_check.py path/to/train-paths/index.html
A state is (piece, sense). Rails are joined at every turnout, so the electric check joins every pair of ends that meet, not only the ways a train can run."""
import re, math, sys
from collections import deque, defaultdict
from itertools import combinations
M = 36.1                                                                  # map units per metre
def raw(path):
    s = open(path, encoding='utf-8').read(); return dict(re.findall(r"(\w+):'(M[^']+)'", re.search(r'const P=\{(.*?)\};', s).group(1)))
def flat(d, n=300):
    t = re.findall(r'[MLHVQCA]|-?[\d.]+', d); i = 0; P = []; x = y = 0.
    while i < len(t):
        c = t[i]; i += 1; k = dict(M=2, L=2, H=1, V=1, Q=4, C=6, A=7)[c]; v = [float(q) for q in t[i:i+k]]; i += k
        if c in 'ML': x, y = v; P.append((x, y))
        elif c == 'H': x = v[0]; P.append((x, y))
        elif c == 'V': y = v[0]; P.append((x, y))
        elif c == 'A':
            r, sw, ex, ey = v[0], v[4], v[5], v[6]; dx, dy = ex-x, ey-y; q = math.hypot(dx, dy); r = max(r, q/2); h = math.sqrt(max(0, r*r-q*q/4)); s = 1 if sw else -1
            cx, cy = (x+ex)/2-s*h*dy/q, (y+ey)/2+s*h*dx/q; a = math.atan2(y-cy, x-cx); da = 2*math.asin(min(1, q/2/r))*s
            P += [(cx+r*math.cos(a+da*j/n), cy+r*math.sin(a+da*j/n)) for j in range(1, n+1)]; x, y = ex, ey
        else:
            b = [(x, y)]+[(v[j], v[j+1]) for j in range(0, k, 2)]
            for j in range(1, n+1):
                z = b
                while len(z) > 1: z = [((1-j/n)*p[0]+j/n*q[0], (1-j/n)*p[1]+j/n*q[1]) for p, q in zip(z, z[1:])]
                P.append(z[0])
            x, y = b[-1]
    return P
ln = lambda p: sum(math.dist(a, b) for a, b in zip(p, p[1:]))
def cut(p, s):
    a = 0
    for i, (q, r) in enumerate(zip(p, p[1:])):
        d = math.dist(q, r)
        if d and a+d >= s: m = tuple(q[j]+(r[j]-q[j])*(s-a)/d for j in (0, 1)); return p[:i+1]+[m], [m]+p[i+1:]
        a += d
# ---- the changed and new pieces. TB: both toes moved 0.15 m; TS: straight on from the west leg; arrival leg bends off S1 as the mirror image of WLOW
Y_S = 500.0; R2 = (568-496.5)/2; R3 = 891.4-852.0
NEWP = {'S1': 'M891.4 440 V450 Q891.4 469.8 871 469.8 H592', 'WLOW': 'M592 469.8 A24 24 0 0 1 568 446',
        'ARRSa': f'M592 469.8 A24 24 0 0 0 568 493.8 V{Y_S:.0f}', 'TS': f'M568 446 V{Y_S:.0f}', 'ARRS': f'M568 {Y_S:.0f} A{R2} {R2} 0 0 1 496.5 {Y_S:.0f} V414.8 Q496.5 386.2 468 386.2 H452'}
NEWB = {'N2': 'M891.4 264 Q891.4 296 862 296 H852', 'N2b': 'M852 296 H796', 'E1': 'M891.4 264 V335.4', 'CM': 'M891.4 335.4 V384', 'TB': 'M891.4 335.4 A39.4 39.4 0 0 0 852 296'}
P1 = 'WW WA WT WQ WX WE N2 L2'.split(); P1T = P1+['L1', 'L3', 'N1']; P2 = P1T+'E1 CM E2 NW S1 WLOW WC WB WJ WTOP'.split(); P3 = P2+'WYE NA NB NM NS UT SM SS ARRS'.split()
def track(path, phase=3, tb=False, ts=False):
    r = raw(path); g = {k: r[k] for k in {1: P1, '1t': P1T, 2: P2, 3: P3}[phase]}
    if tb: g.update(NEWB)
    if ts: g.update(NEWP)
    return {k: flat(v) for k, v in g.items()}
# gap: piece, distance from the piece's start (or from its end if negative), setting
GAPS = {'W-G1': ('L1', -.79, 'N'), 'W-G2': ('L2', -.79, 'W'), 'W-G3': ('N2', .97, 'W'), 'W-G4': ('E1', .97, 'N'), 'P-G1': ('NA', 1.11, 'M'), 'P-G2': ('WYE', 1.11, 'Y'), 'P-G3': ('ARRS', .83, 'M')}
GTS = {**GAPS, 'P-G3': ('ARRSa', .60, 'M'), 'P-G4': ('TS', .75, 'Y')}
class Net:
    def __init__(s, p, gaps):
        s.p = p; s.w = {k: ln(v) for k, v in p.items()}; s.g = {}
        for k, (a, d, z) in gaps.items():
            if a in p: s.g[k] = (a, d*M if d > 0 else s.w[a]+d*M, z)
        E = {}
        for k, v in p.items():
            for e, a, b in ((0, v[0], next(q for q in v if math.dist(q, v[0]) > .02)), (1, v[-1], next(q for q in reversed(v) if math.dist(q, v[-1]) > .02))): d = math.dist(a, b); E[k, e] = (a, ((b[0]-a[0])/d, (b[1]-a[1])/d))
        s.J = defaultdict(list); s.E = E
        for x, y in combinations(E, 2):
            if x[0] != y[0] and math.dist(E[x][0], E[y][0]) < 1.2 and sum(a*b for a, b in zip(E[x][1], E[y][1])) < -.7: s.J[x].append(y); s.J[y].append(x)
    def go(s, st): return [(y, e == 0) for y, e in s.J[st[0], 1 if st[1] else 0]]
    def conflicts(s, use):
        """signed walk over half pieces; a gap cuts its piece in two. Returns wrong meetings and the setting each gap needs (sense of district against outside)."""
        cutp = {s.g[k][0]: s.g[k][1] for k in use if k in s.g}; nodes = {(k, e): None for k in s.p for e in (0, 1)}; nb = defaultdict(list)
        for k in s.p:
            if k not in cutp: nb[k, 0].append(((k, 1), 1)); nb[k, 1].append(((k, 0), 1))
        for (a, e), l in s.J.items():
            for b, f in l: nb[a, e].append(((b, f), 1 if e != f else -1))
        col, comp, bad = {}, {}, 0
        for r in nodes:
            if r in col: continue
            col[r] = 1; comp[r] = r; Q = deque([r])
            while Q:
                x = Q.popleft()
                for y, t in nb[x]:
                    if y not in col: col[y] = col[x]*t; comp[y] = comp[x]; Q.append(y)
                    elif col[y] != col[x]*t: bad += 1
        return bad//2, {k: col[s.g[k][0], 0]*col[s.g[k][0], 1] for k in use if k in s.g}, len(set(comp.values()))
    def walk(s, reach):
        """every forward way from every start, no piece twice in the same sense: smallest distance between any two gaps on one way"""
        near = {}; at = defaultdict(list)
        for k, (a, d, z) in s.g.items(): at[a].append((d, k))
        for k0, (a, d, _) in s.g.items():
            for f in (True, False):
                st = [((a, f), (s.w[a]-d if f else d), ((a, f),))]
                while st:
                    x, t, seen = st.pop()
                    if t > reach: continue
                    for y in s.go(x):
                        for dd, k in at[y[0]]:
                            q = t+(dd if y[1] else s.w[y[0]]-dd); near[k0, k] = min(near.get((k0, k), (1e9, [])), (q, [z[0] for z in seen]+[y[0]]))
                        if y not in seen: st.append((y, t+s.w[y[0]], seen+(y,)))
        return near
    def reach(s, st, ban=()):
        seen = {st}; Q = deque([st])
        while Q:
            for y in s.go(Q.popleft()):
                if y[0] not in ban and y not in seen: seen.add(y); Q.append(y)
        return seen
ROOM = {'WA', 'WT', 'WQ', 'WX', 'WE', 'WW'}
def minrad(p):
    q = [p[0]]
    for a in p[1:]:
        if math.dist(a, q[-1]) > .8: q.append(a)
    r = 1e9
    for a, b, c in zip(q, q[1:], q[2:]):
        A = abs((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]))
        if A > 1e-3: r = min(r, math.dist(a, b)*math.dist(b, c)*math.dist(a, c)/(2*A))
    return r
if __name__ == '__main__':
    f = sys.argv[1]; m = lambda x: round(x/M, 2)
    cases = {'phase 1 with triangle': (track(f, '1t'), GAPS), 'phase 2': (track(f, 2), GAPS), 'phase 2 + TB': (track(f, 2, True), GAPS), 'phase 3': (track(f, 3), GAPS), 'phase 3 + TB': (track(f, 3, True), GAPS), 'phase 3 + TB + TS': (track(f, 3, True, True), GTS)}
    print('1 POLARITY (0 = clean)')
    for n, (p, g) in cases.items():
        N = Net(p, g); use = list(N.g); b, z, c = N.conflicts(use); print(f'  {n}: no gap {N.conflicts([])[0]}, all {len(use)} gap places {b}, one left out {[N.conflicts([k for k in use if k != q])[0] for q in use]}, parts {c}, settings {z}')
    print('2 TURNING, forward only, seen from S1 (cw = drawn sense)')
    for n, (p, g) in cases.items():
        if 'S1' not in p: continue
        N = Net(p, g); print(f'  {n}:', '; '.join(f'{t}: cw to ccw {("S1", False) in N.reach(("S1", True), b)}, ccw to cw {("S1", True) in N.reach(("S1", False), b)}' for t, b in (('all track', ()), ('without the wellness room', ROOM))))
    print('3 DISTANCES BETWEEN GAPS on one forward way (m)')
    for n in ('phase 2 + TB', 'phase 3 + TB', 'phase 3 + TB + TS'):
        N = Net(*cases[n]); w = N.walk(42*M); set_ = {k: v[2] for k, v in N.g.items()}
        for t, c in (('contrary, one district', lambda a, b: a[0] == b[0] and set_[a] != set_[b]), ('two districts, under 9 m', lambda a, b: a[0] != b[0] and w[a, b][0] < 9*M)): print(f'  {n}, {t}:', {f'{a}>{b}': m(v[0]) for (a, b), v in sorted(w.items()) if c(a, b)})
    print('     ways:', {k: ' '.join(w[k][1]) for k in (('P-G4', 'P-G2'), ('P-G2', 'P-G3'), ('P-G2', 'P-G4')) if k in w})

    print('4 LENGTH and smallest radius of the new and changed pieces (m)')
    p = cases['phase 3 + TB + TS'][0]; old = track(f, 3)
    for k in ('TB', 'TS', 'ARRSa', 'ARRS', 'WLOW', 'S1', 'N2b', 'N2', 'WYE', 'NM', 'NS', 'SM', 'SS'): r = minrad(p[k]); print(f'  {k}: length {m(ln(p[k]))}, radius {m(r) if r < 1e5 else "straight"}' + (f'; drawn today length {m(ln(old[k]))}, radius {m(minrad(old[k])) if minrad(old[k]) < 1e5 else "straight"}' if k in old else ''))
    print('  lowest point of the arrival leg, map y', round(max(q[1] for q in p['ARRS']), 1), 'today', round(max(q[1] for q in old['ARRS']), 1), '; track in the plan today', m(sum(map(ln, old.values()))), 'new', m(sum(map(ln, p.values()))))
    d = lambda a, b: min(math.dist(x, y) for x in p[a][::4] for y in p[b][::4]); print('  TS to the C siding, closest approach away from the common toe', m(min(math.dist(x, y) for x in p['TS'][1:] for y in p['WB'] if y[1] < 445)))
    print('  TB turnout: straight track on N2 east of its toe', m(862-852), 'then curve; W-G3 to that turnout\'s far end', m(ln(p['N2'])-.97*M-.26*M))
    L = lambda s: sum(ln(p[k]) for k in s.split())
    print('5 LAPS (m)'); print('  round the room by L3 and TB:', m(L('N1 L3 N2b TB CM E2 NW S1 WLOW WC WJ WTOP')), '; Nelson Line', m(L('N1 L1 WW WA WQ WX WE E1 CM E2 NW S1 WLOW WC WJ WTOP')), '; Port Line alone by TS and the wye', m(L('ARRS SM UT NM NB WYE WJ WC TS')), '; big lap', m(L('ARRSa ARRS SM UT NM NB NA N1 L1 WW WA WQ WX WE E1 CM E2 NW S1')), '; big lap round the room', m(L('ARRSa ARRS SM UT NM NB NA N1 L3 N2b TB CM E2 NW S1')))
    print('6 ROOM'); a = 800.1-790; print('  between hatch walls, by A', m(L('WA WT WX WE')-a+13.3), '; B to toe', m(264-212), '; W-G1 to W-G3', m(L('WW WA WT WX WE')+(.79+.97)*M))
