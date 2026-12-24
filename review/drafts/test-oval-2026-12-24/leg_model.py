"""Exhaustive check of the leg rule on the test oval's track plan (paper only).

A train rests in a stand (B3..B6). A leg takes the curve and the destination stand
together, or neither. State per train: ('S', stand), ('L', from, curve, to, phase)
phase 0 = still in the origin stand, 1 = in the curve, 2 = in the destination,
curve not yet free. Every order of events is explored.
"""
import sys
from collections import deque

NORTH, SOUTH = ('B3', 'B4'), ('B5', 'B6')


def legs(stands):
    for a in stands:
        for b in stands:
            if (a in NORTH) != (b in NORTH):
                for c in ('B1', 'B2'):
                    yield a, c, b


def held(t):
    if t[0] == 'S':
        return {t[1]}
    _, a, c, b, p = t
    return ({a} if p < 2 else set()) | {c, b}


def occupied(t):
    if t[0] == 'S':
        return {t[1]}
    _, a, c, b, p = t
    return [{a, c}, {c, b}, {c, b}][p] if p else {a}


def step(state, all_legs, one_way):
    """Yield (kind, new state)."""
    for i, t in enumerate(state):
        rest = state[:i] + state[i + 1:]
        taken = set().union(*[held(x) for x in rest]) if rest else set()
        if t[0] == 'S':
            for a, c, b in all_legs:
                if a != t[1] or c in taken or b in taken:
                    continue
                if one_way and c != ('B2' if a in NORTH else 'B1'):
                    continue
                yield 'start', state[:i] + (('L', a, c, b, 0),) + state[i + 1:]
        else:
            _, a, c, b, p = t
            new = ('L', a, c, b, p + 1) if p < 2 else ('S', b)
            yield 'move', state[:i] + (new,) + state[i + 1:]


def explore(n, stands, one_way):
    from itertools import permutations
    L = list(legs(stands))
    starts = [tuple(('S', s) for s in p) for p in permutations(stands, n)]
    seen, q, clash, stuck, both = set(starts), deque(starts), 0, 0, 0
    graph = {}
    while q:
        s = q.popleft()
        occ = [occupied(t) for t in s]
        for i in range(n):
            for j in range(i):
                clash += bool(occ[i] & occ[j])
        both = max(both, sum(t[0] == 'L' for t in s))
        nxt = [x for _, x in step(s, L, one_way)]
        graph[s] = nxt
        stuck += not nxt
        for x in nxt:
            if x not in seen:
                seen.add(x)
                q.append(x)
    # can every train still reach every stand from every state? (backward search)
    back = {}
    for s, xs in graph.items():
        for x in xs:
            back.setdefault(x, []).append(s)
    unreachable = 0
    for i in range(n):
        for st in stands:
            goal = [s for s in graph if s[i] == ('S', st)]
            ok, q = set(goal), deque(goal)
            while q:
                for p in back.get(q.popleft(), []):
                    if p not in ok:
                        ok.add(p)
                        q.append(p)
            unreachable += len(graph) - len(ok)
    return len(seen), clash, stuck, unreachable, both


print('stands                 way      trains states  shared_block  stuck  cannot_reach_a_stand  most_moving_at_once')
for name, stands in (('all four', NORTH + SOUTH), ('B3 B4 B5 (one south)', ('B3', 'B4', 'B5'))):
    for one_way in (True, False):
        for n in range(1, len(stands) + 1):
            r = explore(n, stands, one_way)
            print(f"{name:22} {'one way' if one_way else 'both':8} {n:6} {r[0]:6} {r[1]:13} {r[2]:6} {r[3]:21} {r[4]:20}")
