"""Both-ways check of the full-size route (paper only): from any section, going either way,
which sections can a train reach without ever backing up? Track plan only: no lengths,
no signals, no other trains.

A turnout is (toe, leg, leg): from the toe a train may take either leg, from a leg only the toe.
Each section has two ends; a train enters at one and leaves at the other.
"""


def plan(tl_flipped, expansion):
    t = {
        'T-L': ('N1', 'N2', 'WELL') if tl_flipped else ('N2', 'N1', 'WELL'),
        'T-E': ('E0', 'N2', 'WELL'),
        'load 1': ('E0', 'E1', 'LOADING'), 'load 2': ('E2', 'E1', 'LOADING'),
        'unload 1': ('E2', 'E3', 'UNLOADING'), 'unload 2': ('S1', 'E3', 'UNLOADING'),
    }
    if expansion:
        t.update({
            'T-W': ('N1', 'WEST LEG', 'NA'), 'T-S': ('S1', 'WEST LEG', 'LINK'),
            'T-A': ('NB', 'NA', 'ARRIVAL N'), 'T-J': ('ARRIVAL S', 'ARRIVAL N', 'LINK'),
            'pass 1': ('UTURN', 'NORTH MAIN', 'NORTH SIDING'), 'pass 2': ('NB', 'NORTH MAIN', 'NORTH SIDING'),
            'pass 3': ('ARRIVAL S', 'SOUTH MAIN', 'SOUTH SIDING'), 'pass 4': ('UTURN', 'SOUTH MAIN', 'SOUTH SIDING'),
        })
    else:
        t['joint W'] = ('N1', 'WEST LEG')
        t['joint S'] = ('S1', 'WEST LEG')
    return t


def check(t):
    ends = {}
    for name, secs in t.items():
        for s in secs:
            ends.setdefault(s, []).append(name)
    assert all(len(v) == 2 for v in ends.values()), {k: v for k, v in ends.items() if len(v) != 2}

    def nxt(sec, to):                      # a train in sec heading for point `to`
        toe, legs = t[to][0], t[to][1:]
        for s in (legs if sec == toe else (toe,)):
            a, b = ends[s]
            yield s, (b if a == to else a)

    states = [(s, e) for s in ends for e in ends[s]]
    bad = {}
    for st in states:
        seen, todo = set(), [st]
        while todo:
            for n in nxt(*todo.pop()):
                if n not in seen:
                    seen.add(n)
                    todo.append(n)
        miss = set(ends) - {s for s, _ in seen}
        if miss:
            bad[st] = miss
    turn = any(True for s in ends for e in ends[s]
               if (s, [x for x in ends[s] if x != e][0]) in reach(nxt, (s, e)))
    return len(ends), len(states), bad, turn


def reach(nxt, st):
    seen, todo = set(), [st]
    while todo:
        for n in nxt(*todo.pop()):
            if n not in seen:
                seen.add(n)
                todo.append(n)
    return seen


for exp in (False, True):
    for flip in (False, True):
        n, m, bad, turn = check(plan(flip, exp))
        print(f"{'full build-out' if exp else 'phase 1'}, lounge junction {'turned around' if flip else 'as in D-554'}: "
              f"{n} sections, {m} section-and-direction starts, {len(bad)} starts that cannot reach everything; "
              f"a train can be turned end for end: {turn}")
        lost = {}
        for (s, e), miss in bad.items():
            for x in miss:
                lost[x] = lost.get(x, 0) + 1
        if lost:
            print('   sections some starts can never reach:', ', '.join(f'{k} ({v})' for k, v in sorted(lost.items())))
