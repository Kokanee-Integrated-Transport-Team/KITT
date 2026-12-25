"""Attack on turning-design.md: own reading of the drawn track. Paper only, nothing measured.
Does not import turning_check.py or polarity.py. Usage: python -I attack_check.py path/to/index.html
Method: every drawn curve is cut at every gap place and at every place where tracks meet. A state is (piece, direction).
Two rails meet wrongly if and only if the same piece can be reached in both directions through joined track,
where a joint may be used from any end to any end (electrically a turnout joins all three of its ends)."""
import re, math, sys
from collections import deque, defaultdict
M = 36.1
src = open(sys.argv[1], encoding='utf-8').read()
RAW = dict(re.findall(r"(\w+):'(M[^']+)'", re.search(r'const P=\{(.*?)\};', src).group(1)))
def flat(d, n=400):
    tok = re.findall(r'[MLHVQCA]|-?[\d.]+', d); i = 0; pts = []; cur = (0., 0.)
    while i < len(tok):
        c = tok[i]; i += 1; k = dict(M=2, L=2, H=1, V=1, Q=4, C=6, A=7)[c]; v = [float(t) for t in tok[i:i+k]]; i += k
        if c in 'ML': cur = (v[0], v[1]); pts.append(cur)
        elif c == 'H': cur = (v[0], cur[1]); pts.append(cur)
        elif c == 'V': cur = (cur[0], v[0]); pts.append(cur)
        elif c == 'Q':
            a, b, e = cur, (v[0], v[1]), (v[2], v[3])
            for j in range(1, n+1):
                t = j/n; pts.append(tuple((1-t)**2*a[q]+2*t*(1-t)*b[q]+t*t*e[q] for q in (0, 1)))
            cur = e
        elif c == 'C':
            a, b, f, e = cur, (v[0], v[1]), (v[2], v[3]), (v[4], v[5])
            for j in range(1, n+1):
                t = j/n; pts.append(tuple((1-t)**3*a[q]+3*t*(1-t)**2*b[q]+3*t*t*(1-t)*f[q]+t**3*e[q] for q in (0, 1)))
            cur = e
        else:                                                    # circle: centre found by search on the bisector
            r, sweep, e = v[0], v[4], (v[5], v[6]); mx, my = (cur[0]+e[0])/2, (cur[1]+e[1])/2
            dx, dy = e[0]-cur[0], e[1]-cur[1]; d = math.hypot(dx, dy); r = max(r, d/2); h = math.sqrt(max(0, r*r-d*d/4))
            s = 1 if sweep else -1; cx, cy = mx-s*h*dy/d, my+s*h*dx/d
            a0 = math.atan2(cur[1]-cy, cur[0]-cx); da = 2*math.asin(min(1, d/2/r))*s
            pts += [(cx+r*math.cos(a0+da*j/n), cy+r*math.sin(a0+da*j/n)) for j in range(1, n+1)]; cur = e
    return pts
LEN = lambda p: sum(math.dist(a, b) for a, b in zip(p, p[1:]))
def cut(p, s):
    acc = 0
    for i in range(len(p)-1):
        d = math.dist(p[i], p[i+1])
        if acc+d >= s: t = (s-acc)/d; m = tuple(p[i][q]+t*(p[i+1][q]-p[i][q]) for q in (0, 1)); return p[:i+1]+[m], [m]+p[i+1:]
        acc += d
def at(p, s): return cut(p, s)[1][0]
C0 = {k: flat(v) for k, v in RAW.items()}
W = {k: LEN(v) for k, v in C0.items()}
CO = ('CR', 'NL')
GAPS = {'W-G1': ('L1', W['L1']-.79*M, 'N'), 'W-G2': ('L2', W['L2']-.79*M, 'W'), 'W-G3': ('N2', .97*M, 'W'), 'W-G4': ('E1', .97*M, 'N'),
        'P-G1': ('NA', 1.11*M, 'M'), 'P-G2': ('WYE', 1.11*M, 'Y'), 'P-G3': ('ARRS', .83*M, 'M')}
TB = flat('M891.4 330 A34 34 0 0 0 857.4 296')
class Net:
    def __init__(s, drop=(), tb=False, extra=None):
        s.c = {k: v for k, v in C0.items() if k not in drop}
        if tb: s.split('N2', LEN(s.c['N2'])-(857.4-796), 'N2b'); s.c['TB'] = TB
        for k, (into, p, where) in (extra or {}).items():
            s.c[k] = p
            for sec, xy, new in into: q = s.c[sec]; L = LEN(q); s.split(sec, min((math.dist(at(q, L*j/2000), xy), L*j/2000) for j in range(1, 2000))[1], new)
        s.w = {k: LEN(v) for k, v in s.c.items()}; ends = {}
        for k, p in s.c.items():
            for e, a, b in ((0, p[0], p[1]), (1, p[-1], p[-2])): d = math.dist(a, b); ends[k, e] = (a, ((b[0]-a[0])/d, (b[1]-a[1])/d))
        s.J = defaultdict(list); E = list(ends)
        for i, x in enumerate(E):
            for y in E[i+1:]:
                (p, u), (q, v) = ends[x], ends[y]
                if x[0] != y[0] and math.dist(p, q) < 1 and u[0]*v[0]+u[1]*v[1] < -.7: s.J[x].append(y); s.J[y].append(x)
    def split(s, k, d, new): a, b = cut(s.c[k], d); s.c[k], s.c[new] = a, b
    def go(s, st): k, f = st; return [(y, e == 0) for y, e in s.J[k, 1 if f else 0]]      # leave piece k; entering y at end e
    def bad(s, gaps):
        """electric check: walk from every piece in every way a rail joins, not only the way a train can run. Gap = joint removed at its section end nearest the toe."""
        col = {}; wrong = 0
        dead = set()
        for g in gaps: sec, off, _ = GAPS[g]; dead.add((sec, 1 if off > s.w.get(sec, 1e9)/2 and sec in ('L1', 'L2') else 0))
        for r in s.c:
            if (r in col): continue
            col[r] = 1; Q = deque([r])
            while Q:
                x = Q.popleft()
                for e in (0, 1):
                    for y, f in s.J[x, e]:
                        if (x, e) in dead or (y, f) in dead: continue
                        c = col[x]*(1 if e != f else -1)
                        if y not in col: col[y] = c; Q.append(y)
                        elif col[y] != c: wrong += 1
        return wrong//2
OUT = {'S1': 1, 'N1': 1}
P3 = CO; P2 = CO+('WYE', 'NA', 'NB', 'NM', 'NS', 'UT', 'SM', 'SS', 'ARRS')
WG = [g for g in GAPS if g[0] == 'W']; PG = [g for g in GAPS if g[0] == 'P']
print('SCALE, map units per metre (site sizes from the plan reading of 2026-12-24 and the layout study)')
for n, u, m in (('suite, long side', 907.2-74.5, 23.57), ('suite, short side', 554.5-120, 12.04), ('wellness room, east-west clear', 907.2-800.1, 2.92), ('wellness room, north-south clear', 277.3-120, 4.32), ('wellness wall to corridor wall', 495.1-277.3, 6.0)): print(f'   {n}: {u/m:.1f}')
print('LENGTHS m:', {k: round(v/M, 2) for k, v in W.items()})
print('POLARITY, wrong meetings of rails (0 = clean)')
for n, net, g in (('phase 2, no gap', Net(P2), []), ('phase 2, W gaps', Net(P2), WG), ('phase 2, W gaps, TB', Net(P2, True), WG), ('phase 3, no gap', Net(P3), []), ('phase 3, W only', Net(P3), WG), ('phase 3, P only', Net(P3), PG), ('phase 3, both', Net(P3), WG+PG), ('phase 3, both, TB, Creston and Nelson', Net((), True), WG+PG)): print(f'   {n}: {net.bad(g)}')
print('GAP COORDINATES:', {g: tuple(round(z) for z in at(C0[s], o)) for g, (s, o, _) in GAPS.items()})
rnd = lambda x: round(x/M, 2)
print('HATCHES: wall 1 at x 800.1, wall 2 at y 277.3')
h1 = 800.1-790; h2 = 277.3-264
print(f"   along the track wall to wall by A: {rnd(W['WA']-h1+W['WT']+W['WX']+W['WE']+h2)} m; W-G1 to hatch 1 {rnd(.79*M+W['WW']+h1)} m; hatch 2 to toe {rnd(h2)} m; tracks N2 and E1 apart at hatch 2: {round(min((abs(y-277.3), abs(x-891.4)) for x, y in C0['N2'])[1]/M*1000)} mm")
B = 212-178; print(f"   B to toe {rnd(W['WE']-B)} m; W-G1 to toe after B {rnd(.79*M+W['WW']+W['WA']+W['WT']+W['WX']+W['WE'])} m; A mark (WT 32) to toe {rnd(W['WT']-32+W['WX']+W['WE'])} m")
# exhaustive walk: every forward path, any start, both senses; train of length L
def walk(net, L, reach=40*M, tb=False):
    D = lambda st: net.w[st[0]]
    P = {}
    for g, (s, o, a) in GAPS.items():
        if s not in net.c: continue
        P.setdefault(s, []).append((o, g, a))
    contrary = set(); both = set(); free = {}; own = set(); start = set()
    for k in net.c:
        for f in (True, False): start.add((k, f))
    for s0 in start:
        stack = [((s0,), 0.)]
        while stack:
            path, tot = stack.pop(); T = tot+D(path[-1])
            pos = []; x = 0
            for k, f in path:
                for o, g, a in P.get(k, []): pos.append((x+(o if f else net.w[k]-o), g, a))
                x += net.w[k]
            pos.sort()
            for i, (p, g, a) in enumerate(pos):
                for q, h, b in pos[i+1:]:
                    if q-p < L:
                        if g[0] == h[0] and a != b: contrary.add((g, h, rnd(q-p)))
                        if g[0] != h[0]: both.add((g, h, rnd(q-p)))
                    if g[0] == h[0] and a != b: free[(g, h)] = min(free.get((g, h), 1e9), q-p)
                    if g[0] == h[0] and a == b: free[(g, h, 'same')] = min(free.get((g, h, 'same'), 1e9), q-p)
            if T < reach:
                for n in net.go(path[-1]):
                    if n not in path: stack.append((path+(n,), T))
    return contrary, both, free
print('WALK: every forward way, all starts, both senses')
for nm, net in (('phase 2 + TB', Net(P2, True)), ('phase 3 + TB', Net(P3, True))):
    for L in (5.1, 5.1*1.15, 8.0):
        c, b, fr = walk(net, L*M, 34*M); print(f'   {nm}, train {L:.2f} m: contrary gaps of one district at once {sorted(c)}; on both districts at once {sorted(b)}')
    print('     shortest way between contrary gaps:', {a+'>'+b: rnd(v) for (a, b, *r), v in sorted(fr.items()) if not r}); print('     between equal gaps:', {a+'>'+b: rnd(v) for (a, b, *r), v in sorted(fr.items()) if r})
print('TURNING, forward only; turned = runs over S1 the other way round')
ROOM = {'WA', 'WT', 'WQ', 'WX', 'WE', 'WW'}
def reach(net, st, ban=()):
    seen = {st}; Q = deque([st])
    while Q:
        for n in net.go(Q.popleft()):
            if n[0] not in ban and n not in seen: seen.add(n); Q.append(n)
    return seen
# second turn-back leg, proposal: S curve from the west leg (WLOW north of the S1 corner) to the arrival leg, topology only
TS = flat('M568 428 C568 456 546 462 546 495')
extra = {'TS': ([('ARRS', (546, 495), 'ARRSb'), ('WC', (568, 428), 'WCb')], TS, None)}
for nm, net in (('phase 2', Net(P2)), ('phase 2 + TB', Net(P2, True)), ('phase 3', Net(P3)), ('phase 3 + TB', Net(P3, True)), ('phase 3 + TB + TS', Net(P3, True, extra))):
    for ban, t in (((), 'all track'), (ROOM, 'wellness room not used')):
        r = {}
        for cw in (True, False): r[cw] = ('S1', not cw) in reach(net, ('S1', cw), ban)      # turned = back on S1 the other way round
        loop = any(('S1', True) in reach(net, n, ban) for n in net.go(('S1', True)) if n[0] not in ban); loopb = any(('S1', False) in reach(net, n, ban) for n in net.go(('S1', False)) if n[0] not in ban)
        print(f'   {nm}, {t}: cw to ccw {r[True]}, ccw to cw {r[False]}; full lap possible cw {loop}, ccw {loopb}')
net = Net(P3, True, extra)
print('   TS polarity with P-G3 where it is (0 = clean):', net.bad(WG+PG), '; TS length', rnd(LEN(TS)))
n2 = Net(P2, True); seq = ['N1', 'L3', 'N2b', 'TB', 'CM', 'E2', 'NW', 'S1', 'WLOW', 'WC', 'WJ', 'WTOP']; print('   kitchen lap round the room by L3 and TB:', rnd(sum(n2.w[k] for k in seq)), 'm; polarity gaps on it: none' if not any(GAPS[g][0] in seq for g in WG) else '')
print('   normal Nelson lap through the room:', rnd(sum(W[k] for k in ['N1','L1','WW','WA','WT','WX','WE','E1','CM','E2','NW','S1','WLOW','WC','WJ','WTOP'])), 'm')
print('CLAIM TIMES for a 5.1 m train')
g32 = (W['N2']-.97*M+W['L2']*1-W['L2']+.0)/M
way = (W['N2']-.97*M+W['L2']-.79*M)/M
lapw = way+(.79*M+W['WW']+W['WA']+W['WT']+W['WX']+W['WE']+.97*M)/M
for v in (.154, .103): print(f'   {v*1000:.0f} mm/s: one gap {5.1/v:.0f} s; Windermere loop, W-G3 to W-G2 {way:.2f} m, setting W held {(way+5.1)/v:.0f} s of a {lapw/v:.0f} s lap')
pw = (.79*M+W['N1']+1.11*M+0)/M; print('   P-G1 to W-G1 by L1:', round((GAPS['W-G1'][1]+W['N1']+W['NA']-1.11*M)/M, 2), 'm')

# polarity setting a gap on TS would need: compare the district's sense at TS with its sense at P-G2 and P-G3
def sense(net, gaps, extra_dead=()):
    dead = set(extra_dead)
    for g in gaps: sec, off, _ = GAPS[g]; dead.add((sec, 1 if sec in ('L1', 'L2') else 0))
    col = {}; comp = {}; n = 0
    for r in net.c:
        if r in col: continue
        col[r] = 1; comp[r] = n; Q = deque([r])
        while Q:
            x = Q.popleft()
            for e in (0, 1):
                for y, f in net.J[x, e]:
                    if (x, e) in dead or (y, f) in dead or y in col: continue
                    col[y] = col[x]*(1 if e != f else -1); comp[y] = n; Q.append(y)
        n += 1
    return col, comp
col, comp = sense(net, WG+PG, {('TS', 0)}); s_ts = col['TS']*col['WC']; s_wye = col['NB']*col['WYE']; s_arr = col['S1']*col['ARRS']; s_na = col['NB']*col['NA']
print('   TS with its own gap: district count', len(set(comp.values())), '; equal rails at P-G1, P-G2, P-G3, TS:', s_na, s_wye, s_arr, s_ts, '(equal numbers = same setting)')
print('HOLDING A 5.1 m TRAIN INSIDE THE ROOM, distances from W-G1 along the track')
g0 = .79*M; H1 = g0+W['WW']+h1; ES = g0+W['WW']+W['WA']; EB = ES+W['WT']; Bm = EB+W['WX']+B; toe = EB+W['WX']+W['WE']; H2 = toe+h2
print('   ', {k: rnd(v) for k, v in dict(hatch1=H1, bypass_start=ES, bypass_end=EB, B=Bm, toe=toe, hatch2=H2, W_G3=toe+.97*M).items()})
ok = [n for n in range(int(5.1*M), int(toe)) if all(not (n-5.1*M-.15*M < q < n+.15*M) for q in (H1, H2)) and not n-5.1*M < Bm < n]
print('    nose positions that leave both hatches (0.15 m) and B free:', len(ok)); ok = [n for n in range(int(5.1*M), int(toe)) if all(not (n-5.1*M-.15*M < q < n+.15*M) for q in (H1, H2))]; print('    nose positions that leave both hatches free, B blocked:', (rnd(min(ok)), rnd(max(ok))) if ok else 'none')
for L in (1.84, 4.9): ok = [n for n in range(int(L*M), int(toe)) if all(not (n-L*M-.15*M < q < n+.15*M) for q in (H1, H2)) and not n-L*M < Bm < n]; print(f'    {L} m train, both hatches and B free:', (rnd(min(ok)), rnd(max(ok))) if ok else 'none')
a = W['WLOW']+W['WC']+W['WJ']+W['WTOP']+W['N1']+W['L1']-g0; b = W['NW']+W['E2']+W['CM']+W['E1']-.97*M
print('LAST LONG STANDING PLACE BEFORE THE ROOM IS S1: S1 to W-G1', rnd(a), 'm; S1 to W-G4', rnd(b), 'm')
for v in (.154, .103): print(f'   claim held from S1 until the last car of 5.1 m is over the gap, {v*1000:.0f} mm/s: {(a/M+5.1)/v:.0f} s and {(b/M+5.1)/v:.0f} s')
print('TB turnout on N2: straight track east of its toe', rnd(862-857.4), 'm, a 258 mm turnout needs 0.26 m')
r = min((abs(1/((lambda p,q,s: 2*((q[0]-p[0])*(s[1]-p[1])-(q[1]-p[1])*(s[0]-p[0]))/(math.dist(p,q)*math.dist(q,s)*math.dist(p,s)))(C0['WW'][i-20], C0['WW'][i], C0['WW'][i+20]))) for i in range(60, 380))); print('smallest radius of the WW corner as drawn', rnd(r), 'm; as a true quarter circle', rnd(20.1), 'm')
groups = defaultdict(list); [groups[v].append(k) for k, v in comp.items()]; print('   districts found with TS gapped:', [sorted(v) for v in groups.values()])
print('   closest approach of TS to the C siding WB:', rnd(min(math.dist(p, q) for p in TS[20:-20:5] for q in C0['WB'][::5])), 'm')
