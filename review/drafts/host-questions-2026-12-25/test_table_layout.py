"""Two-sheet test layout for KITT (paper study): geometry, checks, polarity, turning, drawing.

Run:  python test_table_layout.py      (writes test-table.svg beside this file, prints the checks)
Units mm and degrees. Origin: south-west corner of sheet 1. x east, y north.
ESTIMATES: positions come from the 4x8 ft plan, not from the table. The turnout is modelled from
three figures: 258 mm long, 12 degrees, and 50.8 mm between tracks (25.4 mm offset at the leg end).
Check them against the maker's own full-size plan sheet before cutting anything.
"""
import math, pathlib

IN = 25.4
SHEET_L, SHEET_W = 96 * IN, 48 * IN          # 2438.4 x 1219.2
JOINT = SHEET_L
LEN = 2 * SHEET_L
R22 = 22 * IN                                 # 558.8, the limit of D-541
TL, TA, OFF = 258.0, 12.0, 25.4               # turnout length, angle, offset at leg end
FOUL = 13 * 304.8 / 87.1                      # 45.5: 13 ft track centres, NMRA RP-7.1 Classic
d = math.radians
STEP = 2.0

T_ = TL - OFF / math.tan(d(TA)) - 20.0        # tangent length after a 20 mm lead
RT_DIV = T_ / math.tan(d(TA / 2))             # effective radius of the diverging route
TAIL = (OFF - T_ * math.sin(d(TA))) / math.sin(d(TA))


class Path:
    def __init__(s, x, y, h):
        s.p = [(x, y)]; s.x, s.y, s.h = x, y, h; s.len = 0.0; s.rmin = 1e9

    def line(s, L):
        n = max(1, int(L / STEP))
        x, y = s.x, s.y
        for i in range(1, n + 1):
            s.p.append((x + L * i / n * math.cos(d(s.h)), y + L * i / n * math.sin(d(s.h))))
        s.x, s.y = s.p[-1]; s.len += L
        return s

    def arc(s, R, a):                         # a > 0 turns left
        L = R * abs(d(a)); n = max(2, int(L / STEP)); sg = 1 if a > 0 else -1
        cx, cy = s.x - sg * R * math.sin(d(s.h)), s.y + sg * R * math.cos(d(s.h))
        for i in range(1, n + 1):
            t = s.h + a * i / n
            s.p.append((cx + sg * R * math.sin(d(t)), cy - sg * R * math.cos(d(t))))
        s.x, s.y = s.p[-1]; s.h += a; s.len += L; s.rmin = min(s.rmin, R)
        return s


tracks, turnouts, order = {}, {}, []


def add(name, path, kind):
    tracks[name] = (path, kind)


def turnout(name, x, y, h, side, kind='new'):
    """side +1: diverges left seen from the toe; -1 right. Returns (through end, diverging end)."""
    th = Path(x, y, h).line(TL)
    dv = Path(x, y, h).line(20).arc(RT_DIV, side * TA).line(TAIL)
    turnouts[name] = dict(toe=(x, y), h=h, side=side, th=th, dv=dv, kind=kind)
    add(name + '.th', th, kind); add(name + '.dv', dv, kind)
    return th, dv


def go(p):
    return Path(p.x, p.y, p.h)


def siding(a, b, name, kind):
    """Joins two diverging legs that lead to the same parallel track."""
    s1 = 1 if turnouts[a]['side'] < 0 else -1
    pa = go(turnouts[a]['dv']).arc(RT_DIV, s1 * TA)
    pb = go(turnouts[b]['dv']).arc(RT_DIV, -s1 * TA)
    assert abs(pa.y - pb.y) < .01, (pa.y, pb.y)
    pa.line(abs(pb.x - pa.x)); xy = pb.p[::-1]
    pa.p += xy[1:]; pa.len += pb.len
    add(name, pa, kind)


# ---------------------------------------------------------------- sheet 1, as it is
CY, CXW, CXE = SHEET_W / 2, 25 * IN, 71 * IN
YN1, YS1 = CY + R22, CY - R22
X_W, X_E = CXW + 2 * IN, CXE - 2 * IN         # turnout toes, 2 in from the curve ends (track-plan.svg)
turnout('T1', X_W, YN1, 0, -1, 'old'); turnout('T2', X_E, YN1, 180, 1, 'old')
turnout('T3', X_E, YS1, 180, -1, 'old'); turnout('T4', X_W, YS1, 0, 1, 'old')
b1 = Path(X_W, YS1, 180).line(2 * IN).arc(R22, -180).line(2 * IN); add('B1', b1, 'old')
add('B3', go(turnouts['T1']['th']).line(X_E - X_W - 2 * TL), 'old')
add('B5', go(turnouts['T4']['th']).line(X_E - X_W - 2 * TL), 'old')
siding('T1', 'T2', 'B4', 'old'); siding('T4', 'T3', 'B6', 'old')

# ---------------------------------------------------------------- new east end and sheet 2
SEP = 2 * OFF + 2 * R22 * math.cos(d(TA))     # the two lines a 22 in curve with two turnouts needs
YN, YS = CY + SEP / 2, CY - SEP / 2
SH = YN - YN1; RS = 1000.0
a = math.degrees(math.acos(1 - SH / 2 / RS))
sn = Path(X_E, YN1, 0).arc(RS, a).arc(RS, -a); ss = Path(X_E, YS1, 0).arc(RS, -a).arc(RS, a)
sn.h = ss.h = 0
add('SN', sn, 'new'); add('SS', ss, 'new')
turnout('X1', sn.x, YN, 0, -1); turnout('X2', ss.x, YS, 0, 1)
b2 = go(turnouts['X1']['dv']).arc(R22, -(180 - 2 * TA)); add('B2', b2, 'new')
D1X = JOINT + 37
TH = 67.0                                     # steepest heading in the reversing leg; leaves a straight between its curves
t_mid = (SEP - 2 * OFF - 2 * R22 * (math.cos(d(TA)) - math.cos(d(TH)))) / math.sin(d(TH))
turnout('W1', D1X, YN, 0, -1)
w = go(turnouts['W1']['dv']).arc(R22, -(TH - TA)).line(t_mid).arc(R22, TH - TA); add('RV', w, 'rev')
D2X = w.x + TL
turnout('W2', D2X, YS, 180, -1)
add('N0', go(turnouts['X1']['th']).line(D1X - sn.x - TL), 'new')
RF = SEP / 2; XC = LEN - 60 - RF
S1X, S2X = D1X + TL + 12, XC - 5
turnout('S1', S1X, YN, 0, -1); turnout('S2', S2X, YN, 180, 1)
add('N1', go(turnouts['W1']['th']).line(12), 'new')
add('N2', go(turnouts['S1']['th']).line(S2X - S1X - 2 * TL), 'new')
siding('S1', 'S2', 'N3', 'stn')
P1X = D2X + 6
turnout('P1', P1X, YS, 0, 1); add('E0', Path(D2X, YS, 0).line(6), 'new')
fc = go(turnouts['P1']['th']).line(XC - P1X - TL).arc(RF, 180).line(XC - S2X); add('B7', fc, 'new')
turnout('R1', D1X, YS, 0, 1, 'rough')
add('R1stub', go(turnouts['R1']['dv']).line(90), 'rough')
add('S0', go(turnouts['X2']['th']).line(D1X - ss.x - TL), 'new')
hl = go(turnouts['R1']['th']).line(D2X - TL - D1X - TL); add('B8', hl, 'new')
sp = go(turnouts['P1']['dv']).arc(R22, 90 - TA); PL = 280.0
add('PL', sp, 'prog'); add('PG', go(sp).line(PL), 'prog')
HATCH, HZ = 2978.0, 30.0                      # hatch mock-up, and half the strip kept free of standing trains

# ---------------------------------------------------------------- checks
ok = True


def chk(name, val, cond):
    global ok
    ok &= cond
    print(f"  {'ok  ' if cond else 'FAIL'} {name}: {val}")


def dist(A, B):
    return min(((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2, p) for p in A[::3] for q in B[::3])


print('1. JOINTS (position error mm, heading error deg)')
def same(n, p, x, y, h):
    e = math.hypot(p.x - x, p.y - y); dh = abs((p.h - h + 180) % 360 - 180)
    chk(n, f'{e:.3f} mm, {dh:.3f} deg', e < .05 and dh < .01)
T = turnouts
same('B1 to T1 toe', b1, X_W, YN1, 0)
same('B2 to X2 diverging leg', b2, T['X2']['dv'].x, T['X2']['dv'].y, T['X2']['dv'].h + 180)
same('RV to W2 diverging leg', w, T['W2']['dv'].x, T['W2']['dv'].y, T['W2']['dv'].h + 180)
same('B7 to S2 toe', fc, S2X, YN, 180)
same('B8 to W2 through leg', hl, T['W2']['th'].x, YS, 0)
for n in ('B4', 'B6', 'N3'):
    ends = {'B4': 'T2', 'B6': 'T3', 'N3': 'S2'}[n]; q = tracks[n][0].p[-1]; r = T[ends]['dv']
    chk(n + ' to ' + ends, f'{math.hypot(q[0]-r.x, q[1]-r.y):.3f} mm', math.hypot(q[0]-r.x, q[1]-r.y) < .05)

print('2. PLYWOOD (track centre line to the nearest edge of the 4877 x 1219 mm top)')
m = min((min(x, y, LEN - x, SHEET_W - y), n, round(x), round(y)) for n, (p, k) in tracks.items() for x, y in p.p)
chk('least distance to an edge', f'{m[0]:.1f} mm at {m[1]} ({m[2]}, {m[3]})', m[0] >= 35)
for n, t in T.items():
    xs = [t['toe'][0], t['th'].x]
    if min(xs) < JOINT < max(xs): chk(n + ' lies over the sheet joint', '', False)
jc = []
for n, (p, k) in tracks.items():
    for u, v in zip(p.p, p.p[1:]):
        if (u[0] - JOINT) * (v[0] - JOINT) < 0:
            jc.append((n, round(u[1]), round(math.degrees(math.atan2(v[1]-u[1], v[0]-u[0])))))
print('  tracks over the sheet joint (track, y, heading):', jc)

print('3. RADII'); r = min((p.rmin, n) for n, (p, k) in tracks.items())
chk('least radius', f'{r[0]:.1f} mm ({r[0]/IN:.2f} in) at {r[1]}', r[0] >= R22 - .01)
print(f'  turnout diverging route, effective radius {RT_DIV:.0f} mm; far curve {RF:.0f} mm; '
      f'S bends {RS:.0f} mm; straight between the two curves of RV {t_mid:.0f} mm')

print('4. CROSSINGS AND SPACING (pairs that do not meet at a turnout or a joint)')
def touch(A, B):
    return any(math.hypot(a[0]-b[0], a[1]-b[1]) < 8 for a in (A[0], A[-1]) for b in (B[0], B[-1]))
def seg(a, b, c, e):
    o = lambda p, q, r: (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])
    return o(a, b, c) * o(a, b, e) < -1e-9 and o(c, e, a) * o(c, e, b) < -1e-9
names = list(tracks); cross, near = [], []
for i, n in enumerate(names):
    A = tracks[n][0].p
    for mm in names[i+1:]:
        B = tracks[mm][0].p
        sm = n.split('.')[0] == mm.split('.')[0] and '.' in n and '.' in mm
        if not sm:
            for u, v in zip(A[::5], A[5::5]):
                if any(abs(c[0]-u[0]) < 25 and abs(c[1]-u[1]) < 25 and seg(u, v, c, e) for c, e in zip(B[::5], B[5::5])):
                    cross.append((n, mm)); break
        if not sm and not touch(A, B):
            q = dist(A, B); near.append((math.sqrt(q[0]), n, mm, tuple(round(z) for z in q[1])))
near.sort(); chk('crossings', cross or 'none', not cross)
def meets(n):                                 # turnouts a track belongs to or starts at
    if '.' in n: return {n.split('.')[0]}
    A = tracks[n][0].p; near_ = lambda q: any(math.hypot(q[0]-z[0], q[1]-z[1]) < 8 for z in (A[0], A[-1]))
    return {t for t, v in T.items() if near_(v['toe']) or near_(v['th'].p[-1]) or near_(v['dv'].p[-1])}
# two legs of one turnout converge by nature: those pairs are judged by the clear lengths in part 5
# W1 with S1 and W2 with P1 sit end to end (12 and 6 mm apart), so each two count as one group here
grp = lambda n: {{'S1': 'W1', 'P1': 'W2'}.get(z, z) for z in meets(n)}
far = [q for q in near if q[0] < 50.7 and not grp(q[1]) & grp(q[2])]
print('  nearest pairs that share no turnout:', [(round(q[0]), q[1], q[2]) for q in near if not grp(q[1]) & grp(q[2])][:6])
chk('unexpected pairs that share no turnout and are closer than 50.8 mm', far or 'none', not far)

print(f'5. CLEAR STANDING LENGTH (every point {FOUL:.1f} mm or more from the tracks named)')
def chain(*ns):
    out = []
    for n, rev in ns:
        out += tracks[n][0].p[::-1] if rev else tracks[n][0].p
    return out
def clear(A, others, lo=None, hi=None):
    O = [q for n in others for q in tracks[n][0].p[::2]]
    best = cur = 0.0; s0 = None; res = None; st = None
    for u, v in zip(A, A[1:]):
        good = (lo is None or v[0] >= lo) and (hi is None or v[0] <= hi) and \
            min((v[0]-q[0])**2 + (v[1]-q[1])**2 for q in O) >= FOUL**2
        if good:
            if cur == 0: st = v
            cur += math.hypot(v[0]-u[0], v[1]-u[1])
            if cur > best: best, res = cur, (st, v)
        else: cur = 0.0
    return best, res
def sheet1(foul, lead=2*IN, ret=None):
    """Clear length of a sheet 1 siding by formula, for another fouling distance or return curve."""
    ret = ret or RT_DIV; toe = X_E - X_W + 2*(2*IN - lead)
    s_ = (OFF - ret*(1-math.cos(d(TA)))) / math.sin(d(TA))
    full = s_*math.cos(d(TA)) + ret*math.sin(d(TA)); back = math.sqrt(2*ret*(2*OFF-foul))
    return toe - 2*TL - 2*full + 2*back
def show(n, A, others, lo=None, hi=None):
    L, r = clear(A, others, lo, hi)
    print(f'  {n:46s} {L:6.0f} mm; longest train {max(0, L-170):5.0f} mm;  x {r[0][0]:.0f} to {r[1][0]:.0f}')
    return L
print('  (longest train = clear length less 170: beams 55 mm inside each end plus 60 mm, multi-train-logic 4.4)')
show('B4 north bypass (B3 the same), sheet 1', chain(('T1.dv', 0), ('B4', 0), ('T2.dv', 1)), ['T1.th', 'B3', 'T2.th'])
show('B6 south bypass (B5 the same), sheet 1', chain(('T4.dv', 0), ('B6', 0), ('T3.dv', 1)), ['T4.th', 'B5', 'T3.th'])
show('N3 siding on sheet 2 (N2 main the same)', chain(('S1.dv', 0), ('N3', 0), ('S2.dv', 1)), ['S1.th', 'N2', 'S2.th'])
show('B2 east curve', chain(('X1.dv', 0), ('B2', 0), ('X2.dv', 1)), ['X1.th', 'X2.th', 'N0', 'S0', 'R1.th'])
show('RV reversing leg', chain(('W1.dv', 0), ('RV', 0), ('W2.dv', 1)), ['W1.th', 'N1', 'W2.th', 'B8', 'S1.th', 'S1.dv', 'N3'])
show('B8 west of the hatch (R1 locked)', chain(('X2.th', 0), ('S0', 0), ('R1.th', 0), ('B8', 0)), ['X2.dv', 'B2'], hi=HATCH - HZ)
show('B8 east of the hatch', chain(('B8', 0), ('W2.th', 1)), ['W2.dv', 'RV'], lo=HATCH + HZ)
show('B7 far curve, P1 to S2', chain(('P1.th', 0), ('B7', 0)), ['P1.dv', 'PL'])
show('PG and PL spur', chain(('P1.dv', 0), ('PL', 0), ('PG', 0)), ['P1.th', 'B7'])
print(f'  sheet 1 siding, tracks 40 mm apart is enough: {sheet1(40):.0f} mm; 22 in return curves: {sheet1(FOUL, ret=R22):.0f} mm; '
      f'both: {sheet1(40, ret=R22):.0f} mm; both and turnouts moved out to the curve ends: {sheet1(40, 0, R22):.0f} mm')
print(f"  tail for backing up, W2 toe to S2 toe: {P1X-D2X+TL+fc.len:.0f} mm; shortest dead-end tail for a 450 mm train: {55+450+60+55} mm past the toe")
print(f"  wye on a straight of a 4x8 sheet needs {2*(TL+R22*(1-math.sin(d(TA)))):.0f} mm from toe to toe; sheet 1 has {46*IN:.0f} mm of straight")
print(f"  8x8 square: a track straight on past T2 that then turns north at 22 in reaches x = {X_E+TL+R22:.0f}, sheet edge {SHEET_L:.0f}")
print(f"  RV gap to gap {w.len:.0f} mm; B7 length {fc.len:.0f} mm; loop 1 {b1.len+2*(X_E-X_W)+sn.len*2+2*TL+b2.len:.0f} mm; "
      f"big loop {b1.len+2*(X_E-X_W)+2*sn.len+(S2X-sn.x)+(P1X-ss.x)+TL+fc.len:.0f} mm")

print('6. POLARITY: which single section, cut and fed apart, removes every rail clash')
S = {'B1': ('T4', 't', 'T1', 't'), 'B3': ('T1', 'm', 'T2', 'm'), 'B4': ('T1', 'd', 'T2', 'd'), 'SN': ('T2', 't', 'X1', 't'),
     'B2': ('X1', 'd', 'X2', 'd'), 'N0': ('X1', 'm', 'W1', 't'), 'RV': ('W1', 'd', 'W2', 'd'), 'N1': ('W1', 'm', 'S1', 't'),
     'N2': ('S1', 'm', 'S2', 'm'), 'N3': ('S1', 'd', 'S2', 'd'), 'B7': ('S2', 't', 'P1', 'm'), 'E0': ('P1', 't', 'W2', 't'),
     'B8': ('W2', 'm', 'R1', 'm'), 'S0': ('R1', 't', 'X2', 'm'), 'SS': ('X2', 't', 'T3', 't'), 'B5': ('T3', 'm', 'T4', 'm'),
     'B6': ('T3', 'd', 'T4', 'd'), 'PL': ('P1', 'd', 'END', 'p')}
at = {}
for n, (a1, a2, b1_, b2_) in S.items(): at[(a1, a2)] = (n, 0); at[(b1_, b2_)] = (n, 1)
def nxt(n, e):                                 # leave section n by end e: list of (section, end entered)
    t, l = S[n][2 * e], S[n][2 * e + 1]
    return [at[(t, k)] for k in (('m', 'd') if l == 't' else ('t',)) if (t, k) in at]
def clash(cut):
    ph = {}; bad = 0
    for s0 in S:
        if s0 in ph or s0 in cut: continue
        ph[s0] = 1; q = [s0]
        while q:
            n = q.pop()
            for e in (0, 1):
                for mm, en in nxt(n, e):
                    if mm in cut: continue
                    val = ph[n] * (1 if e == 1 else -1) * (1 if en == 0 else -1)
                    if mm not in ph: ph[mm] = val; q.append(mm)
                    elif ph[mm] != val: bad += 1
    return bad
print('  nothing cut:', 'clash' if clash(()) else 'no clash')
print('  one section that is enough:', [n for n in S if not clash((n,))] or 'none')

print('7. TURNING AND REACH (forward running only, then with backing up)')
def fwd(start):
    seen, q = {start}, [start]
    while q:
        n, e = q.pop()                         # train in n, nose toward end e
        for mm, en in nxt(n, e):
            s = (mm, 1 - en)
            if s not in seen: seen.add(s); q.append(s)
    return seen
cw = fwd(('B1', 1)); ccw = fwd(('B1', 0))
print('  clockwise train, forward only, can come back counter-clockwise:', ('B1', 0) in cw)
print('  counter-clockwise train, forward only, can come back clockwise:', ('B1', 1) in ccw)
def moves(start):                              # Dijkstra on number of changes of direction
    import heapq
    best = {}; h = [(0, start[0], start[1], 1), (0, start[0], start[1], 0)]
    while h:
        c, n, e, f = heapq.heappop(h)
        if (n, e, f) in best: continue
        best[(n, e, f)] = c
        heapq.heappush(h, (c + 1, n, e, 1 - f))
        out = e if f else 1 - e
        for mm, en in nxt(n, out):
            heapq.heappush(h, (c, mm, (1 - en) if f else en, f))
    return best
z = moves(('B1', 0)); print('  counter-clockwise to clockwise, stops with a change of direction:', z[('B1', 1, 1)])
print('  sections met forward, clockwise start :', sorted({n for n, e in cw}), '\n  sections not met:', sorted(set(S) - {n for n, e in cw}))
print('  sections not met, counter-clockwise start:', sorted(set(S) - {n for n, e in ccw}))

print('8. LONG CARS ON A CURVE (overhang mm: middle inward, end outward)')
for n, L, B in (('SD40-2, 68 ft 10 in', 68.83, 43.5), ('53 ft flat car', 53, 40), ('85 ft passenger car', 85, 59.5), ('89 ft flat car', 89.3, 66)):
    L, B = L*304.8/87.1, B*304.8/87.1
    print(f'  {n:22s} model {L:4.0f} mm; 22 in: in {B*B/8/R22:4.1f} out {(L*L-B*B)/8/R22:4.1f}; 36 in: in {B*B/8/914.4:4.1f} out {(L*L-B*B)/8/914.4:4.1f}'
          f'; radius / length at 22 in {R22/L:.1f}')
new = sum(p.len for n, (p, k) in tracks.items() if k != 'old' and '.' not in n)
print(f'9. COUNTS: new flex track {new/1000:.1f} m ({math.ceil(new*1.1/914.4)} lengths of 3 ft with 10 % waste); new turnouts '
      f"{sum(t['kind'] != 'old' for t in T.values())}: right-hand {sum(t['kind']!='old' and t['side']<0 for t in T.values())}, left-hand {sum(t['kind']!='old' and t['side']>0 for t in T.values())}")
print('10. TURNOUT POSITIONS (toe x, y; leg end x)')
for n, t in T.items(): print(f"  {n}: toe ({t['toe'][0]:.0f}, {t['toe'][1]:.0f}), legs end x {t['th'].x:.0f}, {'left' if t['side']>0 else 'right'}-hand")
print(f'  curve centres: B1 ({CXW:.0f}, {CY:.0f}); B2 ({T["X1"]["dv"].x - R22*math.sin(d(TA)):.0f}, {CY:.0f}) R {R22:.0f}; B7 ({XC:.0f}, {CY:.0f}) R {RF:.0f}')
print(f'  RV corners: starts ({T["W1"]["dv"].x:.0f}, {T["W1"]["dv"].y:.0f}), ends ({w.x:.0f}, {w.y:.0f}); PG ({sp.x:.0f}, {sp.y:.0f}) to ({sp.x:.0f}, {sp.y+PL:.0f}); hatch x {HATCH:.0f}')
print('\nALL CHECKS', 'PASS' if ok else 'FAIL')

# ---------------------------------------------------------------- drawing
K, MX, MY = .3, 40, 92
W, H = LEN * K + 2 * MX, SHEET_W * K + MY + 176
P = lambda x, y: (MX + x * K, MY + (SHEET_W - y) * K)
COL = {'old': '#5b6770', 'new': '#0f6e56', 'rev': '#c2410c', 'stn': '#6d28d9', 'prog': '#1d4ed8', 'rough': '#b91c1c'}
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}" font-family="Arial, sans-serif" font-size="13" fill="#1f2933">',
     '<title>KITT two-sheet test layout, proposal, not measured</title>', f'<rect width="{W:.0f}" height="{H:.0f}" fill="#fff"/>',
     f'<text x="{MX}" y="30" font-size="20" font-weight="bold">Two-sheet test layout, 4 x 16 ft: proposal on paper, positions not measured</text>',
     f'<text x="{MX}" y="52">Sheet 1 keeps its west curve, both sidings and T1 to T4. Only its east curve is laid again. All curves 22 in radius (559 mm) or wider.</text>']
for i, n in ((0, 'Sheet 1 (today)'), (1, 'Sheet 2 (new)')):
    x, y = P(i * SHEET_L, SHEET_W)
    o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{SHEET_L*K:.1f}" height="{SHEET_W*K:.1f}" fill="{"#f6f2e9" if i == 0 else "#eef4ef"}" stroke="#8a8577"/>')
    o.append(f'<text x="{x+6:.1f}" y="{y-8:.1f}" font-weight="bold">{n}: 2438 x 1219 mm</text>')
for n, (p, k) in tracks.items():
    pts = ' '.join('%.1f,%.1f' % P(*q) for q in p.p[::4] + [p.p[-1]])
    o.append(f'<polyline points="{pts}" fill="none" stroke="{COL[k]}" stroke-width="{5 if n == "PG" else 3}"/>')
def gap(path, i=0):
    a_, b_ = path.p[i], path.p[i + 1 if i == 0 else i - 1]
    q = math.atan2(b_[1]-a_[1], b_[0]-a_[0]) + math.pi/2; X, Y = P(*a_)
    o.append(f'<line x1="{X-8*math.cos(q):.1f}" y1="{Y+8*math.sin(q):.1f}" x2="{X+8*math.cos(q):.1f}" y2="{Y-8*math.sin(q):.1f}" stroke="#111" stroke-width="2"/>')
for n in ('RV',): gap(tracks[n][0], 0); gap(tracks[n][0], -1)
gap(tracks['PG'][0], 0)
def txt(x, y, s, c='#1f2933', a='middle', w_='normal'):
    X, Y = P(x, y); o.append(f'<text x="{X:.1f}" y="{Y:.1f}" fill="{c}" text-anchor="{a}" font-weight="{w_}">{s}</text>')
for n, t in T.items():
    X, Y = P(*t['toe']); o.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="4" fill="#fff" stroke="{COL[t["kind"]]}" stroke-width="2"/>')
    top = t['toe'][1] > CY
    if n == 'R1': continue
    txt(t['toe'][0] + (40 if t['h'] == 0 else -40), t['toe'][1] + (-78 if top else 48), n, COL[t['kind']], w_='bold')
for x, y, s, c in ((330, 610, 'B1', COL['old']), (1219, 1040, 'B4 bypass', COL['old']), (1219, 1180, 'B3', COL['old']),
                   (1219, 150, 'B6 bypass', COL['old']), (1219, 60, 'B5', COL['old']), (2590, 640, 'B2', COL['new']),
                   (3400, 1055, 'N3 siding: LOADING', COL['stn']), (3500, 1190, 'N2 main', COL['new']), (4770, 610, 'B7', COL['new']),
                   (3440, 72, 'B8: UNLOADING', COL['stn'])):
    txt(x, y, s, c, w_='bold')
txt(3300, 660, 'RV: reversing leg', COL['rev'], 'start', 'bold'); txt(3300, 600, f'{w.len/1000:.2f} m between its gaps', COL['rev'], 'start')
txt(sp.x - 40, sp.y + 190, 'PROG', COL['prog'], 'end', 'bold'); txt(sp.x - 40, sp.y + 130, 'drive-on', COL['prog'], 'end')
txt(2475, 215, 'R1 roughed in, always red', COL['rough'], 'start', 'bold')
X, Y = P(HATCH, YS); o.append(f'<rect x="{X-6:.1f}" y="{Y-22:.1f}" width="12" height="33" fill="none" stroke="#111" stroke-width="2.5"/>')
txt(HATCH, 135, 'hatch mock-up', '#111', 'middle', 'bold')
y0 = MY + SHEET_W * K + 34; X, _ = P(0, 0)
o.append(f'<line x1="{X}" y1="{y0-14}" x2="{X+300}" y2="{y0-14}" stroke="#111"/><path d="M{X} {y0-19}v10 M{X+300} {y0-19}v10" stroke="#111"/><text x="{X+308}" y="{y0-9}">1000 mm</text>')
leg = [('old', 'Track of today, not touched'), ('new', 'New main track'), ('rev', 'Reversing leg of the wye, cut in both rails at both ends'),
       ('stn', 'Siding on sheet 2; station places in capitals'), ('prog', 'Spur; thick part is the programming track'), ('rough', 'Turnout for a later phase, locked, always red')]
for i, (k, s) in enumerate(leg):
    lx, ly = MX + (i % 3) * 460, y0 + 26 + (i // 3) * 24
    o.append(f'<line x1="{lx}" y1="{ly-4}" x2="{lx+30}" y2="{ly-4}" stroke="{COL[k]}" stroke-width="4"/><text x="{lx+38}" y="{ly}">{s}</text>')
o += [f'<text x="{MX}" y="{y0+80}">The wye: turnouts X1, X2 and W2 are its three corners; its sides are B2, RV and B8. W1 joins RV to the north line so a clockwise train turns without backing up.</text>',
      f'<text x="{MX}" y="{y0+102}">Small circles mark the toe (single-track end) of each turnout. Black ticks: both rails cut. Other block gaps are not drawn. Made by test_table_layout.py.</text>', '</svg>']
pathlib.Path(__file__).with_name('test-table.svg').write_text('\n'.join(o), encoding='utf-8')
