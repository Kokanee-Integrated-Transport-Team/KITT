"""Rest-state graph of the test oval for two track plans (paper only, no faults, no timing).

Plan A (draft 1): trains rest only in the straights B3..B6; a move takes a whole curve.
Plan B (idea): extra gaps at the turnout toes make the middle of each curve a stand
(AW, AE, about 1.7 m) and leave the two turnouts of each end as one "throat" (W, E).
Plan C: as B, but each turnout is its own section (T1..T4).

A LONG train does not fit a straight: resting there it also holds what is behind it
(plan A: the curve it came over; plan B: the throat it came over). It fits an arc stand.
Reports, per mix of short (S) and long (L) trains: rest states reachable from good starts,
states with no move, and the largest set of states among which every train can go on for
ever and visit every stand it may use (the dispatcher keeps to that set).
"""
from itertools import permutations, product

N, S = ('B3', 'B4'), ('B5', 'B6')


def moves_A(one_way):
    for a in N + S:
        for b in N + S:
            if (a in N) != (b in N):
                for c in ('B1', 'B2'):
                    if one_way and c != ('B2' if a in N else 'B1'):
                        continue
                    yield a, c, b


def moves_B(one_way, T=('W', 'E', 'E', 'W')):
    # clockwise: AW -T1-> north -T2-> AE -T3-> south -T4-> AW
    T1, T2, T3, T4 = T
    for x in N:
        yield 'AW', T1, x
        yield x, T2, 'AE'
        if not one_way:
            yield x, T1, 'AW'
            yield 'AE', T2, x
    for x in S:
        yield 'AE', T3, x
        yield x, T4, 'AW'
        if not one_way:
            yield x, T3, 'AE'
            yield 'AW', T4, x


def moves_C(one_way):
    return moves_B(one_way, ('T1', 'T2', 'T3', 'T4'))


def graph(plan, mix, one_way):
    mv = list({'A': moves_A, 'B': moves_B, 'C': moves_C}[plan](one_way))
    stands = N + S if plan == 'A' else ('AW', 'AE') + N + S
    ways = {'A': ('B1', 'B2'), 'B': ('W', 'E'), 'C': ('T1', 'T2', 'T3', 'T4')}[plan]
    ends = {}

    def rests(kind):
        for s in stands:
            if kind == 'L' and s in N + S:
                for w in ways:
                    if any(b == s and c == w for _, c, b in mv):
                        yield s, w
            else:
                yield s, None

    states = []
    for combo in product(*[list(rests(k)) for k in mix]):
        if len({s for s, _ in combo}) == len(mix):
            hs = [w for _, w in combo if w]
            if len(hs) == len(set(hs)):
                states.append(combo)
    g = {}
    for st in states:
        out = []
        for i, (s, h) in enumerate(st):
            occ = {x for j, (x, _) in enumerate(st) if j != i}
            held = {w for j, (_, w) in enumerate(st) if j != i and w}
            for a, c, b in mv:
                if a != s or b in occ or c in held or (mix[i] == 'L' and h == c):
                    continue          # a long train never backs out over the way it still holds
                rest = (b, c if mix[i] == 'L' and b in N + S else None)
                out.append(st[:i] + (rest,) + st[i + 1:])
        g[st] = out
    return g, stands


def scc(g):
    idx, low, onst, st, out, n = {}, {}, set(), [], [], [0]
    for root in g:
        if root in idx:
            continue
        work = [(root, iter(g[root]))]
        idx[root] = low[root] = n[0]; n[0] += 1; st.append(root); onst.add(root)
        while work:
            v, it = work[-1]
            for w in it:
                if w not in idx:
                    idx[w] = low[w] = n[0]; n[0] += 1; st.append(w); onst.add(w)
                    work.append((w, iter(g[w])))
                    break
                if w in onst:
                    low[v] = min(low[v], idx[w])
            else:
                work.pop()
                if work:
                    low[work[-1][0]] = min(low[work[-1][0]], low[v])
                if low[v] == idx[v]:
                    comp = set()
                    while True:
                        w = st.pop(); onst.discard(w); comp.add(w)
                        if w == v:
                            break
                    out.append(comp)
    return out


print('plan mix      way      states  no_move  best_set  every_train_visits (in that set)')
for plan in 'ABC':
    for mix in ('SS', 'SSS', 'LSS', 'LLS', 'LLL', 'SSSS', 'LSSS', 'SSSSS', 'SSSSSS'):
        if plan == 'A' and len(mix) > 4:
            continue
        for one_way in (True, False):
            g, stands = graph(plan, mix, one_way)
            if not g:
                print(f'{plan}    {mix:8} {"one way" if one_way else "both":8} no legal rest state')
                continue
            dead = sum(not v for v in g.values())
            best = max(scc(g), key=len)
            live = len(best) > 1
            vis = [len({s[i][0] for s in best}) for i in range(len(mix))] if live else [0] * len(mix)
            print(f'{plan}    {mix:8} {"one way" if one_way else "both":8} {len(g):6} {dead:8} {len(best) if live else 0:9}  '
                  f'{" ".join(f"{v}/{len(stands)}" for v in vis)}')
