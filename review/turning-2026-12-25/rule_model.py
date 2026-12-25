"""The rule for several trains, run on the drawn track with the new legs. A model on paper: nothing here is measured.
Trains run forward only, at one steady speed, and stop at the end of a booking. No braking curves, no lost detections, no operator.
Rule under test (turning-design.md, section 5): book the whole passage to a standing place in one step; bookings share no track; two bookings that still have a gap of
the same district ahead or under them must all need one setting; beer with an order first, by age; a booking is given only if every train can still get everywhere afterwards;
no RELEASE at a lift while a gap of that district is occupied. A separate check looks at the real positions of the trains every step and knows nothing of the bookings.
Usage: python -I rule_model.py path/to/index.html [hours] [seeds] [number of one case, 0 to 9]"""
import sys, os, random, itertools
from collections import deque, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import final_check as F
M = F.M; CL = .28; DT = .5; DWELL = 45.
def build(path, phase, tb, ts, siding=False):
    g = F.track(path, phase, tb, ts)
    if siding:                                                                       # trial: a second long track beside the south side of the kitchen
        x = 592 if ts else 586; g['S0'] = F.flat('M891.4 440 V450 Q891.4 469.8 871 469.8 H820'); g['S1'] = F.flat(f'M820 469.8 H{x}'); g['S1b'] = F.flat(f'M820 469.8 C810 469.8 805 456 795 456 H{x+25} C{x+15} 456 {x+10} 469.8 {x} 469.8')
    N = F.Net(g, F.GTS if ts else F.GAPS); node = {}
    for x in N.E:                                                                    # every place where ends meet is one node
        if x not in node:
            n = len(set(node.values())); Q = [x]; node[x] = n
            while Q:
                for y in N.J[Q.pop()]:
                    if y not in node: node[y] = n; Q.append(y)
    return N, node
LONGP = ['S1', 'S1b', 'SM', 'SS', 'NM', 'NS']; BEERP = LONGP+['WT', 'WC', 'WB', 'N2b', 'WE']
MARK = {'WT': 32, 'WE': 34, 'SM': 150}
class World:
    def __init__(s, path, phase, tb, ts, siding=False):
        s.N, s.node = build(path, phase, tb, ts, siding); s.w = {k: v/M for k, v in s.N.w.items()}; s.bit = {}
        for k in s.N.p: s.bit[k] = 1 << len(s.bit)
        for n in set(s.node.values()): s.bit['n', n] = 1 << len(s.bit)
        s.gset = {k: v[2] for k, v in s.N.g.items()}; s.hc = {}
    def nose(s, k, f, L):
        if k in MARK and L < 1: a = MARK[k]/M; return min((a if f else s.w[k]-a)+L/2, s.w[k]-CL)
        return min(s.w[k]-CL, s.w[k]/2+L/2)
    def hops(s, st, beer):
        if (st, beer) in s.hc: return s.hc[st, beer]
        P = [p for p in (BEERP if beer else LONGP) if p in s.w]; out = []; stack = [((st,), 0.)]
        while stack:
            path, t = stack.pop()
            for y in s.N.go(path[-1]):
                if y in path or t > 45: continue                                     # a piece may come twice, the other way round, if the whole train fits in between
                c = [n for n, z in enumerate(path) if z[0] == y[0]]
                if c and sum(s.w[z[0]] for z in path[c[-1]+1:]) < (.47 if beer else 5.1)+.6: continue
                q = path+(y,)
                if y[0] in P: out.append((q, t+s.w[y[0]]))
                if y[0] not in P or y[0] == 'WE': stack.append((q, t+s.w[y[0]]))
        best = defaultdict(list)
        for q, t in sorted(out, key=lambda z: z[1]):
            if len(best[q[-1]]) < 10: best[q[-1]].append(q)
        r = []
        for to, l in best.items():
            for q in l:
                m = 0
                for a, b in zip(q, q[1:]): m |= s.bit[b[0]] | s.bit['n', s.node[a[0], 1 if a[1] else 0]]
                r.append((q, to, m))
        s.hc[st, beer] = r; return r
def plan_space(W, trains):
    """all states (standing place and sense of every train), the ones from which every other safe state can be reached, and the hops between them"""
    beer = [t[1] < 1 for t in trains]; PL = [[(p, f) for p in (BEERP if b else LONGP) if p in W.w for f in (True, False)] for b in beer]
    def succ(P):
        for i, st in enumerate(P):
            occ = 0
            for j, o in enumerate(P):
                if j != i: occ |= W.bit[o[0]]
            for q, to, m in W.hops(st, beer[i]):
                if not m & occ: yield i, q, to, m, P[:i]+(to,)+P[i+1:]
    S = [P for P in itertools.product(*PL) if len({x[0] for x in P}) == len(P)]; fw = {P: list(succ(P)) for P in S}; bw = defaultdict(list)
    for P, l in fw.items():
        for e in l: bw[e[4]].append(P)
    def spread(a, nb):
        seen = {a}; Q = deque([a])
        while Q:
            for y in nb(Q.popleft()):
                if y not in seen: seen.add(y); Q.append(y)
        return seen
    best = set()
    for a in random.Random(1).sample(S, min(len(S), 200 if len(S) < 1000 else 12)):
        if a in best: continue
        c = spread(a, lambda P: [e[4] for e in fw[P]]) & spread(a, lambda P: bw[P])
        if len(c) > len(best): best = c
    return S, best, fw, bw
class Sim:
    def __init__(s, W, space, trains, seed, start, v=.154, beerfirst=True, relrule=True, orders='BD', every=240., turnlong=.5, blind=False):
        s.blind = blind
        s.W = W; s.S, s.safe, s.fw, s.bw = space; s.T = trains; s.R = random.Random(seed); s.v = v; s.bf = beerfirst; s.rr = relrule; s.dest = orders; s.every = every; s.tl = turnlong
        s.P = start; n = len(trains); s.act = [None]*n; s.t = 0.; s.goal = [None]*n; s.age = [0.]*n; s.job = [None]*n; s.dw = [0.]*n; s.DM = {}; s.queue = []; s.nexto = 5.; s.deliv = []; s.rel = [0., 0]; s.viol = 0; s.contr = 0
        s.turn = defaultdict(int); s.stand = [0.]*n; s.maxstand = [0.]*n; s.done = [0]*n; s.flips = 0; s.set = {'W': 'N', 'P': 'M'}; s.heldlong = 0.
        s.pos = [((st,), W.nose(st[0], st[1], trains[i][1])) for i, st in enumerate(start)]; s.hold = [W.bit[st[0]] for st in start]; s.left = [[] for _ in trains]
    def dist(s, i, g):
        k = i, g
        if k not in s.DM:
            D = {P: 0 for P in s.safe if P[i] in g}; Q = deque(D)
            while Q:
                x = Q.popleft()
                for y in s.bw[x]:
                    if y in s.safe and y not in D: D[y] = D[x]+1; Q.append(y)
            s.DM[k] = D
        return s.DM[k]
    def goals(s):
        while s.t >= s.nexto: s.queue.append((s.nexto, s.R.choice(s.dest))); s.nexto += s.R.expovariate(1/s.every)
        for i, (n, L) in enumerate(s.T):
            if L < 1:
                if s.job[i] is None and s.queue: s.job[i] = [*s.queue.pop(0), 0]; s.goal[i] = None
                j = s.job[i]; g = (('WT', True), ('WT', False)) if j is None or j[2] == 0 else tuple((dict(B='WE', D='SM')[j[1]], f) for f in (True, False))
                other = any(s.goal[k] and s.goal[k][0][0] == 'WT' for k in range(len(s.T)) if k != i and s.T[k][1] < 1)
                if j is None and other: g = None
                if g != s.goal[i]: s.goal[i] = g; s.age[i] = j[0] if j else s.t
            elif s.goal[i] is None or s.P[i] in s.goal[i] and s.act[i] is None:
                p, f = s.P[i]; f2 = (not f) if s.R.random() < s.tl or sum(q in s.W.w for q in LONGP) == 1 else f; s.goal[i] = ((s.R.choice([q for q in LONGP if q in s.W.w and (q != p or f2 != f)]), f2),); s.age[i] = s.t; s.done[i] += 1
    def order(s):
        k = [i for i in range(len(s.T)) if s.goal[i]]; return sorted(k, key=lambda i: ((not (s.job[i] is not None)) if s.bf else 0, s.age[i]))
    def free(s, i, q, m):
        for j in range(len(s.T)):
            if j != i and s.hold[j] & m: return False
        mine = [g for x in q[1:] for g, z in s.W.N.g.items() if z[0] == x[0]]
        for d in 'WP':
            a = {s.W.gset[g] for g in mine if g[0] == d}; b = {s.W.gset[g] for j in range(len(s.T)) if j != i for g in s.left[j] if g[0] == d}
            if a and b and len(a | b) > 1 and not s.blind: return False
        return True
    def ready(s, i): return s.act[i] is None and s.dw[i] <= 0
    def need(s, i): return (s.act[i][2]-s.act[i][1])/s.v if s.act[i] else max(0, s.dw[i])
    def control(s):
        o = s.order()
        for r, i in enumerate(o):
            D = s.dist(i, s.goal[i]); d0 = D.get(s.P, None)
            if not d0: continue
            c = []
            for k, q, to, m, P2 in s.fw[s.P]:
                if not s.ready(k) or P2 not in s.safe or D.get(P2, 99) != d0-1: continue
                if any(s.dist(h, s.goal[h]).get(P2, 99) > s.dist(h, s.goal[h]).get(s.P, 99) for h in o[:r]): continue
                L = s.T[k][1]; run = sum(s.W.w[x[0]] for x in q)
                if not s.free(k, q, m): continue
                bad = False
                for h in o[:r]:                                                      # would it hold up a beer that comes before it?
                    if s.job[h] is None or not s.bf or h == k: continue
                    Dh = s.dist(h, s.goal[h]); dh = Dh.get(s.P, 99); nx = [e for e in s.fw[s.P] if e[0] == h and Dh.get(e[4], 99) < dh]
                    if nx and all(e[3] & (m | s.W.bit[s.P[k][0]]) for e in nx) and s.need(h) < (run+L)/s.v: bad = True
                if not bad: c.append((k != i, run, k, q, to, m, P2))
            if c: s.grant(min(c, key=lambda z: z[:3])); return True
        return False
    def grant(s, c):
        _, run, i, q, to, m, P2 = c; L = s.T[i][1]; a = s.W.nose(*q[0], L); e = sum(s.W.w[x[0]] for x in q[:-1])+s.W.nose(*to, L); s.act[i] = [q, a, e]; s.P = P2; s.hold[i] |= m
        s.left[i] = [g for x in q[1:] for g, z in s.W.N.g.items() if z[0] == x[0]]
        if L > 1 and q[0][1] != to[1]: s.turn[self_name(s.T, i), 'cw>ccw' if q[0][1] else 'ccw>cw', 'room' if any(x[0] in F.ROOM for x in q) else 'away'] += 1
        s.maxstand[i] = max(s.maxstand[i], s.stand[i]); s.stand[i] = 0
    def under(s, i):
        q, x = s.pos[i]; L = s.T[i][1]; o = 0; pc = set(); gs = set(); nd = set()
        for (k, f) in q:
            a, b = o, o+s.W.w[k]
            if b > x-L and a < x:
                pc.add(k)
                for g, z in s.W.N.g.items():
                    if z[0] == k and x-L < o+((z[1]/M) if f else s.W.w[k]-z[1]/M) < x: gs.add(g)
            if x-L < b < x: nd.add(s.W.node[k, 1 if f else 0])
            o = b
        return pc, gs, nd
    def step(s):
        s.t += DT; s.goals()
        for i, a in enumerate(s.act):
            if a:
                a[1] = min(a[1]+s.v*DT, a[2]); q, x, e = a; L = s.T[i][1]; s.pos[i] = (q, x); o = 0; h = 0
                for n, (k, f) in enumerate(q):
                    o += s.W.w[k]
                    if o > x-L: h |= s.W.bit[k]
                    if n < len(q)-1 and o+CL > x-L: h |= s.W.bit['n', s.W.node[k, 1 if f else 0]]
                s.hold[i] = h; o = 0; lf = []
                for k, f in q:
                    for g, z in s.W.N.g.items():
                        if z[0] == k and o+(z[1]/M if f else s.W.w[k]-z[1]/M) > x-L and (k, f) != q[0]: lf.append(g)
                    o += s.W.w[k]
                s.left[i] = lf
                if x >= e: s.act[i] = None; s.pos[i] = ((q[-1],), s.W.nose(*q[-1], L)); s.hold[i] = s.W.bit[q[-1][0]]; s.left[i] = []; s.arrive(i)
            elif s.goal[i] and s.P[i] not in s.goal[i]: s.stand[i] += DT; s.maxstand[i] = max(s.maxstand[i], s.stand[i])
        U = [s.under(i) for i in range(len(s.T))]                                    # the separate check, from positions only
        for i in range(len(s.T)):
            for j in range(i):
                if U[i][0] & U[j][0] or U[i][2] & U[j][2]: s.viol += 1
        for d in 'WP':
            z = {s.W.gset[g] for u in U for g in u[1] if g[0] == d}
            if len(z) > 1: s.contr += 1
            elif z and z != {s.set[d]}: s.set[d] = z.pop(); s.flips += 1
        for i in range(len(s.T)):
            if s.dw[i] > 0:
                s.dw[i] -= DT
                if s.dw[i] <= 0:
                    d = 'P' if s.P[i][0] == 'SM' else 'W'
                    if s.rr and any(g[0] == d for u in U for g in u[1]): s.dw[i] = DT; s.rel[0] += DT; s.relw = getattr(s, 'relw', 0)+DT; s.relmax = max(getattr(s, 'relmax', 0), s.relw)
                    else:
                        s.rel[1] += 1; s.relw = 0; j = s.job[i]; j[2] += 1
                        if j[2] == 2: s.job[i] = None; s.goal[i] = None
        while s.control(): pass
    def arrive(s, i):
        j = s.job[i]
        if j and s.goal[i] and s.P[i] in s.goal[i]:
            s.dw[i] = DWELL
            if j[2] == 1: s.deliv.append((s.t-j[0], j[1]))
    def started(s):
        for i in range(len(s.T)):
            j = s.job[i]
            if j and j[2] == 0 and s.dw[i] <= 0 and s.act[i] is None and s.P[i][0] == 'WT': s.dw[i] = DWELL
def self_name(T, i): return T[i][0]
def run(W, space, trains, seed, start, hours, **k):
    s = Sim(W, space, trains, seed, start, **k)
    while s.t < hours*3600: s.step(); s.started()
    return s
if __name__ == '__main__':
    path = sys.argv[1]; H = float(sys.argv[2]) if len(sys.argv) > 2 else 2; NS = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    P3T = [('BEER-01', .47), ('BEER-02', .47), ('FREIGHT-01', 5.1), ('PASS-01', 4.9)]; P2T = P3T[:3]; q = lambda v, p: sorted(v)[min(len(v)-1, int(p*len(v)))] if v else 0
    CASES = [('Phase 3, TB and TS', 3, True, True, P3T, {}), ('Phase 3, TB and TS, first come first served', 3, True, True, P3T, dict(beerfirst=False)), ('Phase 3, TB and TS, no RELEASE rule', 3, True, True, P3T, dict(relrule=False)), ('Phase 3, TB and TS, few orders', 3, True, True, P3T, dict(every=1500.)), ('Phase 3, TB and TS, SETTINGS IGNORED (proves that the check sees faults)', 3, True, True, P3T, dict(blind=True)), ('Phase 3, TB only', 3, True, False, P3T, {}), ('Phase 2, TB, one beer train and the 20-car freight', 2, True, False, [P3T[0], P3T[2]], dict(orders='B', every=400.)), ('Phase 2, TB, two beer trains and the 20-car freight', 2, True, False, P2T, dict(orders='B')), ('Phase 2, TB, the same with a second long track S1b', 2, True, False, P2T, dict(orders='B', siding=True)), ('Phase 3 without TB and TS', 3, False, False, P3T, {})]
    for name, ph, tb, ts, tr, kw in CASES if len(sys.argv) < 5 else [CASES[int(sys.argv[4])]]:
        kw = dict(kw); W = World(path, ph, tb, ts, kw.pop('siding', False)); sp = plan_space(W, tr); A = []; none = set(); NL = sum(L > 1 for _, L in tr)
        for mix in itertools.product((True, False), repeat=len(tr)):
            for sd in range(NS):
                r = random.Random(sd*100+sum(b << i for i, b in enumerate(mix))); c = [P for P in sp[1] if all(P[i][1] == mix[i] for i in range(len(tr)))]
                if not c: none.add(mix); continue
                A.append(run(W, sp, tr, sd, r.choice(sorted(c)), H, **kw))
        d = [x for a in A for x, _ in a.deliv]; T = defaultdict(int)
        for a in A:
            for (n, w, r), c in a.turn.items(): T[w, r] += c
        if not A: print(name, 'no run'); continue
        print(f'{name}: {len(A)} runs of {H} h, {2**len(tr)} mixes of directions; states {len(sp[0])}, largest group in which every state can be reached from every other {len(sp[1])}, mixes of directions outside the largest group {len(none)}'); print(f'   same track or turnout under two trains: {sum(a.viol for a in A)}; contrary gaps of a district under trains: {sum(a.contr for a in A)}; flips {sum(a.flips for a in A)}')
        print(f'   beers delivered {len(d)}, left waiting {sum(len(a.queue)+sum(j is not None for j in a.job) for a in A)}; order to delivery min: middle {q(d,.5)/60:.1f}, 90 % {q(d,.9)/60:.1f}, worst {max(d, default=0)/60:.1f}')
        print(f'   long trains: journeys {sum(sum(a.done[-NL:]) for a in A)}, turns {dict(T)}, longest stand {max(max(a.maxstand[-NL:]) for a in A)/60:.0f} min, runs without a finished long journey {sum(min(a.done[-NL:]) < 2 for a in A)}')
        print(f'   RELEASE: {sum(a.rel[1] for a in A)}, wait for a free gap {sum(a.rel[0] for a in A)/max(1, sum(a.rel[1] for a in A)):.1f} s each on average, longest {max(getattr(a, "relmax", 0) for a in A):.0f} s', flush=True)
