"""Phase 1 rest-state model, both directions (D-701). Paper only. Print-only.

Sections that hold a train at rest ("stands") are nodes. A move takes a train
from one stand to the next stand through the turnout or hatch zone between
them. A move is taken whole or not at all (the route task holds every section
of the leg first), so at rest no train is ever in a turnout or hatch zone.

Covers: every placement of N different trains on the stands, every order of
single moves, for (a) trains free to run either way, (b) every mix of
forward-only senses. Reports: states with no legal move, states from which
some train can never again reach some stand ("doomed"), and whether the rule
"admit a move only if the state after it is still in the good set" keeps
every train able to reach every stand for ever.

Does NOT cover: timing, two moves at once (safe by whole-leg reservation, any
set of moves that share no section equals some one-at-a-time order), faults,
a train longer than its stand, the west leg variants (same graph: only lengths
differ), phases after phase 1, a stand shut by a station that is busy.
"""
import itertools, sys

# clockwise edges (north straight east, east leg south, south leg west, west leg north)
def graph(variant):
    e = [("NW","NE"),("NW","WLo"),("NE","LM"),("NE","LS"),("WE","LM"),("WE","LS"),
         ("WLo","WR"),("WR","WE"),
         ("LM","UM"),("LM","US"),("LS","UM"),("LS","US"),
         ("UM","SL"),("US","SL"),("SL","WL"),("WL","NW")]
    if variant == "room_through_only":      # no train rests between the hatches
        e = [x for x in e if "WR" not in x] + [("WLo","WE")]
    if variant == "unload_no_bypass":       # 1.2 m unloading siding too short to clear
        e = [x for x in e if "UM" not in x and "US" not in x] + \
            [("LM","U"),("LS","U"),("U","SL")]
    if variant == "wellness_shut":          # a hatch failed closed or route locked out
        e = [x for x in e if not ({"WLo","WR","WE"} & set(x))]
    if variant == "wellness_shut_unload_no_bypass":
        e = [x for x in e if not ({"WLo","WR","WE","UM","US"} & set(x))] + \
            [("LM","U"),("LS","U"),("U","SL")]
    if variant == "plus_north_siding":      # D-698(2): passing siding inside the loop on NW
        e = [x for x in e if x not in (("WL","NW"),("NW","NE"),("NW","WLo"))] + \
            [("WL","NWm"),("WL","NWs"),("NWm","NE"),("NWm","WLo"),("NWs","NE"),("NWs","WLo")]
    return e

def analyse(edges, senses):
    stands = sorted({s for ed in edges for s in ed})
    n = len(senses)
    cw = {}; ccw = {}
    for a, b in edges:
        cw.setdefault(a, []).append(b); ccw.setdefault(b, []).append(a)
    def nxt(state):
        occ = set(state); out = []
        for i, s in enumerate(state):
            opts = []
            if senses[i] in ("cw", "free"): opts += cw.get(s, [])
            if senses[i] in ("ccw", "free"): opts += ccw.get(s, [])
            for t in opts:
                if t not in occ:
                    out.append(state[:i] + (t,) + state[i+1:])
        return out
    states = list(itertools.permutations(stands, n))
    succ = {s: nxt(s) for s in states}
    dead = [s for s in states if not succ[s]]
    # Tarjan SCC, iterative
    index = {}; low = {}; onst = set(); st = []; comp = {}; comps = []; c = 0
    for root in states:
        if root in index: continue
        work = [(root, 0)]
        while work:
            v, pi = work.pop()
            if pi == 0:
                index[v] = low[v] = c; c += 1; st.append(v); onst.add(v)
            rec = False
            for j in range(pi, len(succ[v])):
                w = succ[v][j]
                if w not in index:
                    work.append((v, j + 1)); work.append((w, 0)); rec = True; break
                elif w in onst:
                    low[v] = min(low[v], index[w])
            if rec: continue
            if low[v] == index[v]:
                members = []
                while True:
                    w = st.pop(); onst.discard(w); comp[w] = len(comps); members.append(w)
                    if w == v: break
                comps.append(members)
            if work:
                u = work[-1][0]; low[u] = min(low[u], low[v])
    # good component: every train visits every stand inside it
    good = set()
    for k, members in enumerate(comps):
        if len(members) < 2: continue
        if all(len({m[i] for m in members}) == len(stands) for i in range(n)):
            good.add(k)
    # G = states that are in a good component (staying in G keeps everything reachable)
    G = {s for s in states if comp[s] in good}
    # can-reach-G set
    pred = {}
    for s in states:
        for t in succ[s]: pred.setdefault(t, []).append(s)
    reach = set(G); todo = list(G)
    while todo:
        x = todo.pop()
        for p in pred.get(x, []):
            if p not in reach: reach.add(p); todo.append(p)
    doomed = [s for s in states if s not in reach]
    return dict(stands=len(stands), states=len(states), dead=len(dead), good_comps=len(good),
                G=len(G), can_reach_G=len(reach), doomed=len(doomed),
                dead_example=dead[0] if dead else None,
                doomed_example=doomed[0] if doomed else None)

def run():
    variants = ["base", "room_through_only", "unload_no_bypass", "wellness_shut",
                "wellness_shut_unload_no_bypass", "plus_north_siding"]
    for v in variants:
        edges = graph(v)
        print("==", v)
        for n in (1, 2, 3, 4, 5):
            if n > 3 and v not in ("base", "plus_north_siding", "wellness_shut"): continue
            r = analyse(edges, ("free",) * n)
            print(f" {n} trains, either way: stands {r['stands']} states {r['states']} "
                  f"no-move {r['dead']} good-set {r['G']} doomed {r['doomed']}")
            if n <= 3:
                seen = set()
                for senses in itertools.product(("cw", "ccw"), repeat=n):
                    key = tuple(sorted(senses))
                    if key in seen: continue
                    seen.add(key)
                    r = analyse(edges, senses)
                    print(f"   forward-only {'/'.join(senses)}: states {r['states']} no-move {r['dead']} "
                          f"good-set {r['G']} can-reach-good {r['can_reach_G']} doomed {r['doomed']}"
                          + (f" e.g. {r['doomed_example']}" if r['doomed_example'] else ""))
            if n == 3:
                for senses in (("free", "cw", "ccw"), ("free", "free", "cw")):
                    r = analyse(edges, senses)
                    print(f"   mixed {'/'.join(senses)}: no-move {r['dead']} good-set {r['G']} doomed {r['doomed']}")

if __name__ == "__main__":
    run()
