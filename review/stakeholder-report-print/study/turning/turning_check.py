"""Second, independent check of the turning design. Paper only: nothing here is measured.
Reads the drawn paths from the map page and works from their GEOMETRY, not from the joint list in polarity.py.
 1 lengths and scale   2 rail polarity, both rails followed one by one   3 which gaps are needed, per phase
 4 can a train turn running forward only   5 the shortest turn for each train, each way, with the polarity followed on the way
Units: map units; M = 36.1 units per metre (scale check in part 1). Train lengths are estimates.
Usage: python -I turning_check.py path/to/train-paths/index.html"""
import re, math, sys, heapq, itertools
M = 36.1
html = open(sys.argv[1], encoding='utf-8').read()
P = dict(re.findall(r"(\w+):'(M[^']+)'", re.search(r"const P=\{(.*?)\};", html).group(1)))
NEW = {'TB': 'M891.4 330 A34 34 0 0 0 857.4 296'}                        # proposed turn-back leg, see turning-design.md
def arc(x0, y0, r, sweep, x1, y1):                                       # circle only, small arc or half circle
    dx, dy = (x0-x1)/2, (y0-y1)/2; d2 = dx*dx+dy*dy; r = max(r, math.sqrt(d2))
    k = math.sqrt(max(0, r*r-d2)/d2)*(1 if sweep else -1)
    cx, cy = (x0+x1)/2+k*dy, (y0+y1)/2-k*dx
    a0, a1 = math.atan2(y0-cy, x0-cx), math.atan2(y1-cy, x1-cx)
    if sweep and a1 < a0: a1 += 2*math.pi
    if not sweep and a1 > a0: a1 -= 2*math.pi
    return [(cx+r*math.cos(a0+(a1-a0)*i/200), cy+r*math.sin(a0+(a1-a0)*i/200)) for i in range(1, 201)]
def points(d):
    t = re.findall(r'[A-Za-z]|-?\d+\.?\d*', d); i = 0; p = []; x = y = 0
    while i < len(t):
        c = t[i]; i += 1; n = {'M': 2, 'L': 2, 'H': 1, 'V': 1, 'Q': 4, 'C': 6, 'A': 7}[c]; v = list(map(float, t[i:i+n])); i += n
        if c in 'ML': x, y = v; p.append((x, y))
        elif c == 'H': x = v[0]; p.append((x, y))
        elif c == 'V': y = v[0]; p.append((x, y))
        elif c == 'A': p += arc(x, y, v[0], v[4], v[5], v[6]); x, y = v[5], v[6]
        else:
            q = [(x, y)]+[(v[k], v[k+1]) for k in range(0, n, 2)]
            for j in range(1, 201):
                r = q; u = j/200
                while len(r) > 1: r = [((1-u)*a[0]+u*b[0], (1-u)*a[1]+u*b[1]) for a, b in zip(r, r[1:])]
                p.append(r[0])
            x, y = q[-1]
    return p
def split(p, f):                                                         # cut a polyline in two at length f
    s = 0
    for i, (a, b) in enumerate(zip(p, p[1:])):
        d = math.dist(a, b)
        if s+d >= f: m = (a[0]+(b[0]-a[0])*(f-s)/d, a[1]+(b[1]-a[1])*(f-s)/d); return p[:i+1]+[m], [m]+p[i+1:]
        s += d
ln = lambda p: sum(math.dist(a, b) for a, b in zip(p, p[1:]))
G = {k: points(v) for k, v in P.items()}
def build(secs, leg=False):
    g = {k: G[k] for k in secs}
    if leg: n = g.pop('N2'); g['N2'], g['N2b'] = split(n, ln(n)-(857.4-796)); g['TB'] = points(NEW['TB'])
    return g
def head(p, end):                                                        # direction of travel at start or end
    a, b = (p[0], next(q for q in p if math.dist(q, p[0]) > .05)) if end == 's' else (next(q for q in reversed(p) if math.dist(q, p[-1]) > .05), p[-1])
    d = math.dist(a, b); return (b[0]-a[0])/d, (b[1]-a[1])/d
def joints(g):                                                           # which ends run on smoothly into each other
    E = [(k+e, g[k][0 if e == 's' else -1], head(g[k], e)) for k in g for e in 'se']; J = []
    for (a, p, h), (b, q, k) in itertools.combinations(E, 2):
        if a[:-1] == b[:-1] or math.dist(p, q) > .6: continue
        oa = h if a[-1] == 'e' else (-h[0], -h[1]); ob = k if b[-1] == 'e' else (-k[0], -k[1])   # direction pointing out of the section
        if oa[0]*ob[0]+oa[1]*ob[1] < -.95: J.append((a, b))
    return J
def shorts(g, J, cut):                                                   # follow both rails; report sections whose two rails meet
    par = {(k, r): (k, r) for k in g for r in 'LR'}
    def f(x):
        while par[x] != x: x = par[x]
        return x
    for a, b in J:
        if frozenset((a, b)) in cut: continue
        for ra in 'LR':                                                  # rail position: left of travel, seen on the ground
            for rb in 'LR':
                def pos(e, r): h = head(g[e[:-1]], e[-1]); s = 1 if r == 'L' else -1; return h[1]*s, -h[0]*s
                if math.dist(pos(a, ra), pos(b, rb)) < .5: par[f((a[:-1], ra))] = f((b[:-1], rb))
    return [k for k in g if f((k, 'L')) == f((k, 'R'))], f
P1 = 'WW WA WT WQ WX WE N2 L2'.split(); P1T = P1+['L1', 'L3', 'N1']
P2 = P1T+'E1 CM E2 NW S1 WLOW WC WB WJ WTOP'.split(); P3 = P2+'WYE NA NB NM NS UT SM SS ARRS'.split()
C = lambda *x: {frozenset(i.split('/')) for i in x}
WIN = C('WWs/L1e', 'WWs/L2e', 'WEe/N2s', 'WEe/E1s'); PORT = C('NBe/NAs', 'NBe/WYEs', 'S1e/ARRSs')
# distance of each gap from the toe of its turnout, map units, and the section it lies in
GAP = {'WWs/L1e': ('L1', 'e', 28.5), 'WWs/L2e': ('L2', 'e', 28.5), 'WEe/N2s': ('N2', 's', 35), 'WEe/E1s': ('E1', 's', 35),
       'NBe/NAs': ('NA', 's', 40), 'NBe/WYEs': ('WYE', 's', 40), 'S1e/ARRSs': ('ARRS', 's', 30)}
DIST = {k: ('W' if frozenset(k.split('/')) in WIN else 'P') for k in GAP}
if __name__ == '__main__':
    old = dict(re.findall(r'(\w+)=(\d+)', re.search(r'L=dict\((.*?)\)', open(__file__.replace('turning_check', 'polarity')).read()).group(1)))
    print('1 LENGTHS, map units (mine, polarity.py)'); print('  ', ', '.join(f'{k} {ln(G[k]):.0f}/{old.get(k, "-")}' for k in G))
    print(f'   scale: plan 77 ft 4 in x 39 ft 6 in = {77.333*.3048:.2f} x {39.5*.3048:.2f} m; map {907.2-74.5:.1f} x {554.5-120:.1f} units -> {(907.2-74.5)/(77.333*.3048):.1f} and {(554.5-120)/(39.5*.3048):.1f} units/m')
    print('2, 3 POLARITY: sections whose two rails meet')
    for name, secs, leg, cuts in [('phase 1 as planned, loop only, no gap', P1, 0, set()), ('phase 1 with the triangle and N1 as a tail, no gap', P1T, 0, set()), ('  the same, Windermere gaps', P1T, 0, WIN),
            ('phase 2, no gap', P2, 0, set()), ('phase 2, Windermere gaps', P2, 0, WIN), ('phase 2, Windermere gaps, new leg', P2, 1, WIN),
            ('phase 3, no gap', P3, 0, set()), ('phase 3, Windermere only', P3, 0, WIN), ('phase 3, Port only', P3, 0, PORT), ('phase 3, both', P3, 0, WIN | PORT), ('phase 3, both, new leg', P3, 1, WIN | PORT)]:
        g = build(secs, leg); J = joints(g); bad, _ = shorts(g, J, cuts); print(f'   {name}: {"SHORT, " + str(len(bad)) + " sections" if bad else "clean"}')
    for name, secs, leg, cuts in [('phase 1 with triangle', P1T, 0, WIN), ('phase 2', P2, 0, WIN), ('phase 3', P3, 0, WIN | PORT), ('phase 3 + new leg', P3, 1, WIN | PORT)]:
        g = build(secs, leg); J = joints(g); real = [c for c in cuts if any(frozenset(j) == c for j in J)]
        print(f'   {name}: leave out one gap place ->', '; '.join(f'{"/".join(sorted(c))} {"SHORT" if shorts(g, J, cuts-{c})[0] else "clean"}' for c in real))
def groups(g, J, cut):                                                   # does the district need polarity 0 or 1 to match the outside at each gap?
    left = [k for k in g]; col = {}; comp = {}; n = 0
    adj = {k: [] for k in g}
    for a, b in J:
        if frozenset((a, b)) in cut: continue
        s = a[-1] == b[-1]; adj[a[:-1]].append((b[:-1], s)); adj[b[:-1]].append((a[:-1], s))
    for r in left:
        if r in col: continue
        col[r] = 0; comp[r] = n; Q = [r]
        while Q:
            x = Q.pop()
            for y, s in adj[x]:
                if y not in col: col[y] = col[x] ^ s; comp[y] = n; Q.append(y)
        n += 1
    out = {}
    for k in GAP:
        a, b = k.split('/')
        if a[:-1] in g and b[:-1] in g: out[k] = (col[a[:-1]] ^ col[b[:-1]] ^ (a[-1] == b[-1]), comp[b[:-1]], comp[a[:-1]])
    return out, comp
# ---- turning: search over real positions of the whole train
def follow(g, J):
    S = {}
    for a, b in J:
        for x, y in ((a, b), (b, a)):                                    # leaving section x at its end x[-1], entering y at y[-1]
            S.setdefault((x[:-1], x[-1] == 'e'), []).append((y[:-1], y[-1] == 's'))
    return S
FREE = {'L3', 'WYE', 'TB'}                                               # sections without a clockwise sense
def turn(g, J, L, cw, start, CL=10, bar=True, maxrev=4, on=None):
    """shortest turn of a train of length L. cost: direction changes, metres pushed, metres run. bar: a pushed train may not run cars first over the lift centre of A or B."""
    S = follow(g, J); W = {k: ln(p) for k, p in g.items()}; MARK = {'WT': 32.0, 'WE': 34.0}
    rev = lambda s: (s[0], not s[1])
    def sweeps(path, t0, t1):                                            # does the leading end of a pushed train run over a lift centre?
        x = 0
        for k, f in path:
            if k in MARK and t1 < x+(MARK[k] if f else W[k]-MARK[k]) < t0: return True
            x += W[k]
        return False
    tot = lambda p: sum(W[k] for k, _ in p)
    k0 = (start, cw); path = (k0,); h = min(W[start]-1, L+1)
    if L+1 > W[start]-1: raise SystemExit('start section too short')
    heap = [((0, 0, 0), 0, path, round(h, 2), 'f', ())]; seen = set(); n = 1
    while heap:
        cost, _, path, h, mode, log = heapq.heappop(heap)
        while len(path) > 1 and h-L > W[path[0][0]]+1e-6: h = round(h-W[path[0][0]], 2); path = path[1:]     # tail left a section
        while len(path) > 1 and h <= tot(path[:-1])+1e-6 and mode == 'b': path = path[:-1]
        key = (path, round(h), mode)
        if key in seen: continue
        seen.add(key)
        if mode == 'f' and log and all(f != cw for k, f in path if k not in FREE) and any(k not in FREE for k, f in path) and (not on or all(k in on for k, _ in path)): return cost, log, path, h
        def push(m2, p2, h2, run, start_h, p_from):
            nonlocal n
            c = (cost[0]+(m2 != mode), cost[1]+(run if m2 == 'b' else 0), cost[2]+run)
            if c[0] > maxrev or c[2] > 4000: return
            if m2 == 'b' and bar and sweeps(p2, start_h-L, h2-L): return
            l2 = log+((m2, p2, start_h, h2),); heapq.heappush(heap, (c, n, p2, round(h2, 2), m2, l2)); n += 1
        for m2 in 'fb':
            if m2 != mode and cost[2] == 0: continue
            if m2 == 'f':
                T = tot(path); ev = []; x = 0
                for i, (s, s2) in enumerate(zip(path, path[1:])):        # tail clear of a turnout that splits behind it
                    x += W[s[0]]
                    if len(S.get(rev(s2), [])) > 1 and x+CL+L > h+.01: ev.append(x+CL+L)
                stops = [e for e in ev if e < T]
                if stops: push('f', path, min(stops), min(stops)-h, h, path)
                elif T-h > .01 or True:
                    for s in S.get(path[-1], []): push('f', path+(s,), T+.02, T+.02-h, h, path+(s,))
                    if not S.get(path[-1]) and T-CL > h+.01: push('f', path, T-CL, T-CL-h, h, path)
            else:
                x = 0; ev = []                                          # nose clear of a turnout that splits ahead of it
                for s, s2 in zip(path, path[1:]):
                    x += W[s[0]]
                    if len(S.get(s, [])) > 1 and x-CL < h-.01: ev.append(x-CL)
                stops = [e for e in ev if e-L > 0]
                if stops: push('b', path, max(stops), h-max(stops), h, path)
                else:
                    run = h-L
                    for s in S.get(rev(path[0]), []): push('b', (rev(s),)+path, L-.02+W[s[0]], run+.02, h+W[s[0]], (rev(s),)+path)
def tell(g, J, cut, L, res):
    """walk the found move in steps of half a unit; which gaps lie under the train, which polarity they need, and the free run in between"""
    gr, comp = groups(g, J, cut); W = {k: ln(p) for k, p in g.items()}; out = []; run = 0; last = {}; now = {}; flips = []; both = 0; seq = []
    for mode, path, h0, h1 in res[1]:
        n = max(1, int(abs(h1-h0)*2)); base = run
        for i in range(n+1):
            h = h0+(h1-h0)*i/n; r = base+abs(h1-h0)*i/n; x = 0; under = {}
            for k, f in path:
                for key, (sec, end, off) in GAP.items():
                    if sec != k or key not in gr: continue
                    pos = off if end == 's' else W[k]-off; pos = x+(pos if f else W[k]-pos)
                    if h-L < pos < h: under.setdefault(DIST[key], set()).add((gr[key][0], key))
                x += W[k]
            for d, s in under.items():
                q = {a for a, _ in s}
                if len(q) > 1: both += 1
                a = q.pop()
                for _, key in s:
                    if (key, mode) not in [q[:2] for q in seq[-2:]]: seq.append((key, mode, a))
                if d in now and now[d] != a: flips.append((d, last[d], r))
                now[d] = a; last[d] = r
        run += abs(h1-h0)
    return flips, both, seq
def words(res):
    o = []
    for mode, path, h0, h1 in res[1]:
        t = 'forward' if mode == 'f' else 'pushed'
        if o and o[-1][0] == t:
            o[-1][2] += abs(h1-h0); ks = [k for k, _ in (path if mode == 'f' else path[::-1])]
            o[-1][1] += [k for k in ks if k not in o[-1][1]] if True else []
        else: o.append([t, [k for k, _ in (path if mode == 'f' else path[::-1])], abs(h1-h0)])
    return '; '.join(f'{t} {d/M:.1f} m over {" ".join(k)}' for t, k, d in o)
if __name__ == '__main__':
    print('   polarity each gap needs (0 and 1 are the two settings of that district):')
    for name, secs, leg, cuts in [('phase 1 with triangle', P1T, 0, WIN), ('phase 2', P2, 0, WIN), ('phase 3', P3, 0, WIN | PORT), ('phase 3 + new leg', P3, 1, WIN | PORT)]:
        g = build(secs, leg); J = joints(g); gr, _ = groups(g, J, cuts); print('  ', name, {k: v[0] for k, v in gr.items()})
    print('   ways between two gaps that need different polarity, forward, and what is left when the whole train is inside (m):')
    for name, secs, leg, cuts in [('phase 2 and 3', P3, 0, WIN | PORT)]:
        g = build(secs, leg); J = joints(g); gr, _ = groups(g, J, cuts); S = follow(g, J); W = {k: ln(p) for k, p in g.items()}
        def way(a, b):                                                   # enter the district at gap a, leave at gap b
            def io(k): sec, end, off = GAP[k]; t = k.split('/')[0]; return (t[:-1], t[-1] == 's'), off
            (s0, o0), (s1, o1) = io(a), io(b); q = [(W[s0[0]], (s0,))]; seen = set()
            while q:
                d, p = heapq.heappop(q); x = p[-1]
                if x == (s1[0], not s1[1]) : return d+o0+o1, p
                if x in seen: continue
                seen.add(x)
                for y in S.get(x, []):
                    if y[0] in ('L1', 'L2', 'N2', 'E1', 'NA', 'WYE') or x == ('ARRS', False) or (y == ('ARRS', True) and x[0] == 'S1'): continue
                    if a.startswith('S1') or b.startswith('S1'): pass
                    heapq.heappush(q, (d+W[y[0]], p+(y,)))
        for a, b in [('WWs/L1e', 'WEe/N2s'), ('WWs/L2e', 'WEe/E1s'), ('WWs/L1e', 'WEe/E1s'), ('WWs/L2e', 'WEe/N2s')]:
            d, p = way(a, b); print(f'   {a} to {b}: {"flip" if gr[a][0] != gr[b][0] else "no flip"}, {d/M:.1f} m; free run ' + ', '.join(f'{t} {d/M-l:.1f}' for t, l in (('BEER', .47), ('F6', 1.84), ('PASS', 4.9), ('F20', 5.1))))
        d = W['NB']+W['NM']+W['UT']+W['SM']+W['ARRS']-30+40; print(f'   NBe/WYEs to S1e/ARRSs: flip, {d/M:.1f} m; free run ' + ', '.join(f'{t} {d/M-l:.1f}' for t, l in (('BEER', .47), ('PASS', 4.9), ('F20', 5.1))))
        print('   outside, between the two gaps of the same district (is a long train on both at once?):', f'N2 gap to L2 gap {(W["N2"]-35+28.5)/M:.1f} m, same polarity')
        for d in ('W', 'P'): print('   track in district', d, f"{sum(W[k] for k in (['WW','WA','WT','WQ','WX','WE'] if d == 'W' else ['NB','NM','NS','UT','SM','SS','ARRS']))/M:.1f} m")
    print('4 FORWARD ONLY: from clockwise, can a train ever run counter-clockwise, and back?')
    for name, secs, leg in [('phase 1 loop', P1, 0), ('phase 1 with triangle and tail', P1T, 0), ('phase 2', P2, 0), ('phase 3', P3, 0), ('phase 2 + new leg', P2, 1), ('phase 3 + new leg', P3, 1)]:
        g = build(secs, leg); S = follow(g, joints(g))
        def reach(x):
            q = [x]; s = {x}
            while q:
                for y in S.get(q.pop(), []):
                    if y not in s: s.add(y); q.append(y)
            return s
        a = any(not f and k not in FREE for k, f in reach(('WW', True))); b = any(f and k not in FREE for k, f in reach(('WW', False))); print(f'   {name}: cw to ccw {"yes" if a else "NO"}, ccw to cw {"yes" if b else "NO"}')
    print('5 TURNS (metres; pushed = cars first). Free run = way between the last wheel off one gap and the first wheel on the next gap that needs the other polarity')
    T = dict(BEER=.47, F6=1.84, PASS=4.9, F20=5.1)
    for name, secs, leg, cuts, trains, st in [('phase 1 with triangle and tail', P1T, 0, WIN, ['BEER', 'F6'], 'WW'), ('phase 2', P2, 0, WIN, ['BEER', 'F6', 'F20'], 'S1'), ('phase 3', P3, 0, WIN | PORT, ['BEER', 'PASS', 'F20'], 'S1'),
            ('phase 2 + new leg', P2, 1, WIN, ['BEER', 'F20'], 'S1'), ('phase 3 + new leg', P3, 1, WIN | PORT, ['BEER', 'PASS', 'F20'], 'S1')]:
        for t in trains:
            for cw in (True, False):
                if t == 'F6' and secs is P2: continue
                g = build(secs, leg); J = joints(g); r = turn(g, J, T[t]*M, cw, st, on=P1 if secs is P1T else None)      # phase 1: finished only when back on the loop
                if not r: print(f'   {name}, {t}, {"cw to ccw" if cw else "ccw to cw"}: none found'); continue
                fl, both, seq = tell(g, J, cuts, T[t]*M, r); c = r[0]
                print(f'   {name}, {t}, {"cw to ccw" if cw else "ccw to cw"}: {c[0]} changes of direction, pushed {c[1]/M:.1f}, run {c[2]/M:.1f}. {words(r)}\n        gaps: {" > ".join(f"{k}({m},{a})" for k, m, a in seq)}; flips {[(d, round((b-a)/M, 1)) for d, a, b in fl]}; contrary gaps under the train at once: {both}')
