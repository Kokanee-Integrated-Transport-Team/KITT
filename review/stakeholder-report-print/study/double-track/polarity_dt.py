"""polarity_dt.py: rail polarity of the three layouts of the double track study (paper only; nothing built or measured).

Method of study/turning/polarity.py, extended:
  * sections and their joints: a joint of end to start keeps the left rail on the left; end to end or start to start swaps it
    (polarity.py lines 2 and 7). Here the joints are not typed by hand: two section ends join where they meet within
    0.6 map units and run on smoothly (their outward directions are opposite). Two legs of one turnout leave a point in
    the same direction and are not joined to each other; each is joined to the toe.
  * check 1 (polarity.py method): two-colour the section graph; a joint whose colours disagree is a place where rails of
    opposite polarity meet.
  * check 2 (independent): both rails of every section drawn 0.3 units left and right of the centre line; rail ends that
    touch are joined; a short is a section whose left and right rail end up joined.
  * gaps: a gap cuts both rails of a section at a map point (turning-design.md section 2.2 table). The two pieces are not joined.
  * districts: the pieces between gaps. For each gap the setting a district needs to match its neighbour is worked out;
    a district whose gaps need two different settings must be a reversing district (output in MAIN_AUTO).
  * for the as-drawn layout the joints found here are compared with polarity.py's hand-typed list, and polarity.py is run.
Usage: python polarity_dt.py  (writes polarity_result.txt beside this file)"""
import os, sys, math, itertools, subprocess, io
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import geom, g1map
U = 36.1; OUT = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); OUT.append(s)

def poly(d): return [p for s in g1map.subpaths(d, .25) for p in s]
def length(p): return sum(math.dist(a, b) for a, b in zip(p, p[1:]))
def head(p, e):
    if e == 's': a = p[0]; b = next(q for q in p if math.dist(q, a) > .2)
    else: b = p[-1]; a = next(q for q in reversed(p) if math.dist(q, b) > .2)
    d = math.dist(a, b); return ((b[0]-a[0])/d, (b[1]-a[1])/d)
def cut(p, pt, check=True):
    """split a polyline at the point nearest to pt"""
    best = None
    for i, (a, b) in enumerate(zip(p, p[1:])):
        dx, dy = b[0]-a[0], b[1]-a[1]; L2 = dx*dx+dy*dy or 1e-9; t = max(0, min(1, ((pt[0]-a[0])*dx+(pt[1]-a[1])*dy)/L2))
        q = (a[0]+dx*t, a[1]+dy*t); dd = math.dist(q, pt)
        if best is None or dd < best[0]: best = (dd, i, q)
    dd, i, q = best; assert dd < 3 or not check, ('gap point not on the section', pt, dd)
    return p[:i+1]+[q], [q]+p[i+1:], dd

def pieces(L, gaps):
    """sections cut at the gap points. gaps: {name: (section, (x, y))}. Returns {piece: polyline}, gap points per piece pair"""
    G = {k: poly(d) for k, d in L.items()}; cuts = {}
    for g, (s, pt) in gaps.items():
        cands = [k for k in G if k == s or k.startswith(s+'#')]
        best = min(cands, key=lambda k: cut(G[k], pt, False)[2])
        a, b, _ = cut(G[best], pt); n = sum(1 for k in G if k.startswith(s+'#'))
        G.pop(best); ka, kb = f'{s}#{n}', f'{s}#{n+1}'; G[ka], G[kb] = a, b
        for g2, (x, y, q2) in list(cuts.items()):                                # an earlier cut on the piece just split
            nw = lambda o: (ka if min(math.dist(q2, a[0]), math.dist(q2, a[-1])) < .05 else kb) if o == best else o
            cuts[g2] = (nw(x), nw(y), q2)
        cuts[g] = (ka, kb, b[0])
    return G, cuts

def joints(G, gap_pts):
    E = [(k, e, G[k][0 if e == 's' else -1], head(G[k], e)) for k in G for e in 'se']; J = []
    for (a, ea, p, h), (b, eb, q, k) in itertools.combinations(E, 2):
        if a == b or math.dist(p, q) > .6: continue
        if any(math.dist(p, g) < .05 for g in gap_pts): continue                 # a gap: the rails are cut here
        oa = h if ea == 's' else (-h[0], -h[1]); ob = k if eb == 's' else (-k[0], -k[1])  # pointing from the joint into the section
        if oa[0]*ob[0]+oa[1]*ob[1] < -.5: J.append(((a, ea), (b, eb)))
    return J

def colour(G, J):
    """check 1: two colours, polarity.py style. Returns (colour per piece, list of joints where opposite rails meet)"""
    adj = {k: [] for k in G}
    for (a, ea), (b, eb) in J:
        s = 1 if ea == eb else 0                                                 # end-end or start-start swaps
        adj[a].append((b, s, ((a, ea), (b, eb)))); adj[b].append((a, s, ((a, ea), (b, eb))))
    col = {}; bad = []
    for r in G:
        if r in col: continue
        col[r] = 0; Q = [r]
        while Q:
            x = Q.pop()
            for y, s, j in adj[x]:
                c = col[x] ^ s
                if y not in col: col[y] = c; Q.append(y)
                elif col[y] != c and j not in bad: bad.append(j)
    return col, bad, adj

def rails(G, gap_pts, h=.3, eps=.15):
    """check 2: follow both rails. Returns pieces whose two rails are joined (shorts)"""
    par = {}
    def f(x):
        par.setdefault(x, x)
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    def u(a, b): par[f(a)] = f(b)
    ends = []
    for k, p in G.items():
        for e in 'se':
            pt = p[0] if e == 's' else p[-1]; dx, dy = head(p, e); n = (dy, -dx)         # left of the direction the path is written
            ends.append(((k, 'L'), (pt[0]+n[0]*h, pt[1]+n[1]*h), pt)); ends.append(((k, 'R'), (pt[0]-n[0]*h, pt[1]-n[1]*h), pt))
    for (r1, p1, c1), (r2, p2, c2) in itertools.combinations(ends, 2):
        if r1 == r2: continue
        if math.dist(p1, p2) < eps and not any(math.dist(c1, g) < .05 for g in gap_pts):
            if r1[0] != r2[0]: u(r1, r2)
    return sorted(k for k in G if f((k, 'L')) == f((k, 'R')))

def districts(G, J, gaps, cuts):
    adj = {k: set() for k in G}
    for (a, _), (b, _) in J: adj[a].add(b); adj[b].add(a)
    comp = {}; C = []
    for k in G:
        if k in comp: continue
        C.append([]); Q = [k]; comp[k] = len(C)-1
        while Q:
            x = Q.pop(); C[-1].append(x)
            for y in adj[x]:
                if y not in comp: comp[y] = comp[x]; Q.append(y)
    lens = [sum(length(G[k]) for k in c)/U for c in C]
    return C, comp, lens

def gap_settings(G, J, cuts, comp, col):
    """for each gap: which two districts it joins and whether the district beyond must be in step (0) or swapped (1)
    relative to the colouring found. Both pieces at a gap were one section, so the left rail runs straight on."""
    R = {}
    for g, (ka, kb, _) in cuts.items():
        R[g] = (comp[ka], comp[kb], col[ka] ^ col[kb])
    return R

def cycle_through(G, J, joint):
    """shortest cycle of joined sections that uses one joint: path between its two pieces without that joint, plus the joint.
    A check of the joint graph: a train cannot run every such cycle, because some pass a turnout from leg to leg.
    Returns (pieces on the cycle, number of swaps): odd = no consistent rail polarity on it"""
    (a, ea), (b, eb) = joint; adj = {k: [] for k in G}
    for j in J:
        if j == joint: continue
        (x, ex), (y, ey) = j; s_ = 1 if ex == ey else 0; adj[x].append((y, s_)); adj[y].append((x, s_))
    prev = {a: (None, 0)}; Q = [a]
    for x in Q:
        for y, s_ in adj[x]:
            if y not in prev: prev[y] = (x, prev[x][1] + s_); Q.append(y)
    if b not in prev: return None, None
    path = [b]
    while prev[path[-1]][0] is not None: path.append(prev[path[-1]][0])
    return path[::-1], prev[b][1] + (1 if ea == eb else 0)

def cycles(name, L, sel):
    G, _ = pieces(L, {}); J = joints(G, [])
    say(f'--- {name}: the shortest cycle of joined sections through each joint named (no gaps; a check of the joint graph: a train cannot run all of them, '
        'because some pass a turnout from leg to leg). Odd number of swaps = no consistent rail polarity on the cycle')
    for j in J:
        (a, ea), (b, eb) = j
        if any({a, b} == set(x) for x in sel):
            p, n = cycle_through(G, J, j)
            say(f'  joint {a}{ea}-{b}{eb}: ' + ('no loop through it' if p is None else f'{n} swap(s), {"ODD" if n % 2 else "even"}: ' + ' > '.join(p)))

def analyse(name, L, gaps, note=''):
    say(f'\n=== {name}: {note}')
    G, cuts = pieces(L, gaps); gp = [c[2] for c in cuts.values()]
    J = joints(G, gp); col, bad, adj = colour(G, J); sh = rails(G, gp)
    say(f'  sections/pieces {len(G)}, joints {len(J)}, gaps {len(gaps)}: {", ".join(f"{g} on {s} at {p}" for g, (s, p) in gaps.items()) or "none"}')
    if bad:
        import random
        seen = set()
        for seed in range(40):                                                   # the same colouring started from other sections
            ks = list(G); random.Random(seed).shuffle(ks); seen.add(len(colour({k: G[k] for k in ks}, J)[1]))
        say(f'  check 1 (colouring): NO assignment of rail polarity exists (short circuit). The colouring meets a contradiction at {len(bad)} joint(s) '
            f'{[f"{a[0]}{a[1]}-{b[0]}{b[1]}" for a, b in bad]}; started from 40 other section orders it meets one at {min(seen)} to {max(seen)}: '
            'the number and places depend on the section it starts from and do not locate the fault')
    else:
        say('  check 1 (colouring): a consistent assignment of rail polarity exists (0 conflicts)')
    say(f'  check 2 (rails followed): sections with both rails joined: {sh}')
    C, comp, lens = districts(G, J, gaps, cuts)
    if gaps:
        main = next((comp[k] for ref in ('N1', 'B2') for k in G if k.split('#')[0] == ref), max(range(len(C)), key=lambda i: lens[i])); S = gap_settings(G, J, cuts, comp, col)
        for i, c in enumerate(C):
            if i == main: continue
            gs = [(g, S[g][2] if S[g][0] == i else S[g][2]) for g in S if i in S[g][:2]]
            nb = sorted({S[g][1] if S[g][0] == i else S[g][0] for g, _ in gs})
            sets = {v for _, v in gs}
            say(f'  district {i}: {round(lens[i], 2)} m, pieces {sorted(c)}')
            if not gs: say('     (no gap: a dead end or a loose piece)')
            say(f'     gaps and setting relative to the colouring (0 / 1): {gs}; neighbours {["main" if n == main else n for n in nb]}; '
                + ('NEEDS BOTH SETTINGS: reversing district' if len(sets) > 1 else 'one setting only: no flip needed'))
        say(f'  main district (never flips; holds N1, or track B where N1 is not built): {round(lens[main], 2)} m')
        for g in S:
            a, b, v = S[g]
            if a == b: say(f'  {g}: both sides in district {"main" if a == main else a}; ' + ('rails of OPPOSITE polarity face each other across it: a wheel on it shorts the track' if v else 'same polarity both sides: the gap does nothing'))
    return bad, sh, (G, J, cuts, C, lens)

# gap places: turning-design.md section 2.2 table (map x, y)
WG = {'W-G1': ('L1', (751, 288)), 'W-G2': ('L2', (770, 288)), 'W-G4': ('E1', (891, 299))}
PG = {'P-G1': ('NA', (568, 296)), 'P-G2': ('WYE', (563, 312))}

if __name__ == '__main__':
    say('Polarity check of the double track study, written by polarity_dt.py. Paper only.')
    # ---- 0. the joint finder against polarity.py's hand-typed list (as drawn)
    AD = geom.layout('AD')
    G, _ = pieces(AD, {}); Jg = {frozenset(((a, ea), (b, eb))) for (a, ea), (b, eb) in joints(G, [])}
    src = io.open(os.path.join(H, '..', 'turning', 'polarity.py'), encoding='utf-8').read()
    ns = {}; exec(src.split('L=dict')[0], ns); Jp = {frozenset(((a[:-1], a[-1]), (b[:-1], b[-1]))) for a, bs in ns['J'].items() for b in bs}
    say('\n0. Joint finder against study/turning/polarity.py (as drawn, without CR and NL):')
    say(f'   polarity.py joints {len(Jp)}, found from the geometry {len(Jg)}; only in polarity.py: {[sorted(x) for x in Jp - Jg]}; only found here: {[sorted(x) for x in Jg - Jp]}')
    r = subprocess.run([sys.executable, '-I', os.path.join(H, '..', 'turning', 'polarity.py')], capture_output=True, text=True)
    say('   polarity.py itself prints:'); [say('     ' + l) for l in r.stdout.strip().splitlines()]

    # ---- 1. as drawn
    analyse('AD as drawn, no gaps', AD, {})
    analyse('AD as drawn, gaps of turning-design.md 2.2 (W-G1 to W-G4, P-G1 to P-G3)', AD, {**WG, 'W-G3': ('N2', (877, 293)), **PG, 'P-G3': ('ARRS', (556, 472))})
    # ---- 2. as drawn plus the two short links
    SL = geom.layout('SL')
    analyse('SL two short links, no gaps', SL, {})
    analyse('SL two short links, the eight gaps of turning-design.md 2.2 (P-G3 on the redrawn arrival leg, P-G4 on TS)', SL,
            {**WG, 'W-G3': ('NX', (877, 293)), **PG, 'P-G3': ('ARA', (573, 479)), 'P-G4': ('TSL', (568, 473))})
    analyse('SL two short links, without P-G4 (to show it is needed)', SL, {**WG, 'W-G3': ('NX', (877, 293)), **PG, 'P-G3': ('ARA', (573, 479))})
    # ---- 3. double track with handover
    DT = geom.layout('DT')
    analyse('DT double track with handover, no gaps', DT, {})
    dtg = {**WG, 'W-G3': ('N2a', (877, 293)), **PG, 'P-G3': ('ARRS', (556, 472))}
    analyse('DT with the seven gaps of the as-drawn layout (W-G1 to W-G4, P-G1 to P-G3), none at X1 or X2', DT, dtg)
    for drop in ('W-G1', 'W-G2', 'W-G3', 'W-G4', 'P-G1', 'P-G2', 'P-G3'):
        analyse(f'DT without {drop} (to show each gap is needed: the district then cannot flip)', DT, {k: v for k, v in dtg.items() if k != drop})
    analyse('DT, Windermere gaps only (Port district left out)', DT, {k: v for k, v in dtg.items() if k.startswith('W')})
    analyse('DT, crossover diagonals cut at both ends only (the coordinator\'s reading), no other gap', DT,
            {'X1-n': ('XD1', geom.g1map.at(DT['XD1'], .2)[0]), 'X1-s': ('XD1', geom.g1map.at(DT['XD1'], .8)[0]),
             'X2-e': ('XD2', geom.g1map.at(DT['XD2'], .2)[0]), 'X2-w': ('XD2', geom.g1map.at(DT['XD2'], .8)[0])})
    cycles('DT', DT, [('XD1', 'CM'), ('XD1', 'B1'), ('XD2', 'S1a'), ('XD2', 'B3'), ('N2a', 'WE'), ('N2b', 'B1'), ('N2a', 'N2b')])
    # ---- 4. DT plus the arrival link
    DTS = geom.layout('DTS')
    analyse('DTS double track plus arrival link, no gaps', DTS, {})
    analyse('DTS with W-G1 to W-G4, P-G1, P-G2, P-G3 on the arrival curve, P-G4 on the link', DTS,
            {**WG, 'W-G3': ('N2a', (877, 293)), **PG, 'P-G3': ('ARA', (573, 479)), 'P-G4': ('TSL', (568, 473))})
    # ---- 5. the pure two-loop line (test of the coordinator's reading only)
    DOG = geom.layout('DOG')
    analyse('DOG pure two loops joined by the double track, without the crossovers', {k: v for k, v in DOG.items() if not k.startswith('XD')}, {})
    analyse('DOG pure two loops with both crossovers, no gaps', DOG, {})
    cycles('DOG', DOG, [('XD1', 'CM'), ('XD1', 'B1'), ('XD2', 'S1a'), ('XD2', 'B3'), ('N2b', 'B1'), ('WE', 'E1')])
    analyse('DOG with each crossover diagonal cut at both ends (crossovers as reversing sections)', DOG,
            {'X1-n': ('XD1', geom.g1map.at(DOG['XD1'], .2)[0]), 'X1-s': ('XD1', geom.g1map.at(DOG['XD1'], .8)[0]),
             'X2-e': ('XD2', geom.g1map.at(DOG['XD2'], .2)[0]), 'X2-w': ('XD2', geom.g1map.at(DOG['XD2'], .8)[0])})
    analyse('DOG with each loop cut off at both ends (loops as reversing sections)', DOG,
            {'N-A': ('E1', (891, 299)), 'N-B': ('N2b', (830, 296)), 'S-A': ('ARRS', (556, 472)), 'S-B': ('WC', (568, 420))})
    io.open(os.path.join(H, 'polarity_result.txt'), 'w', encoding='utf-8').write('\n'.join(OUT) + '\n')
