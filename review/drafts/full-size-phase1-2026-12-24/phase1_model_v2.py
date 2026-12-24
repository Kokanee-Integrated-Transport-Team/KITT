"""Phase 1 rest-state model, draft 2. Paper only. Print-only.

Adds to phase1_both_ways_model.py (attack 1, finding B4):
- a stand list PER TRAIN (a train may rest only where it stands clear);
- THROUGH LEGS: a train may run through a stand it cannot rest in, without
  stopping, if that stand and the stand beyond are both free (taken whole);
- a train that rests foul (beer train in a 1.2 m unloading siding) also shuts
  the track beside it.
Roster: beer train, beer train, coupled pair.

Does NOT cover: timing, faults, two moves at once (safe by whole-leg
reservation), a stand shut because its machine is busy, later phases.
"""
import itertools

CW = [("NW","NE"),("NW","WLo"),("NE","LM"),("NE","LS"),("WE","LM"),("WE","LS"),
      ("WLo","WR"),("WR","WE"),
      ("LM","UM"),("LM","US"),("LS","UM"),("LS","US"),
      ("UM","SL"),("US","SL"),("SL","WL"),("WL","NW")]
WELL = {"WLo","WR","WE"}

def setup(sizes, wellness_open):
    edges = [e for e in CW if wellness_open or not (WELL & set(e))]
    stands = sorted({s for e in edges for s in e})
    if sizes == "D700":      # loading 1.5 m, unloading 1.2 m (E)
        bar = {"beer": {"UM"}, "pair": {"UM","US"}}
        foul = {("beer","US"): "UM"}
    else:                    # both sidings 1.5 m (E): every train clears every stand
        bar = {"beer": set(), "pair": set()}
        foul = {}
    return edges, stands, bar, foul

def analyse(sizes, wellness_open, senses, through=True, roster=("beer","beer","pair")):
    edges, stands, bar, foul = setup(sizes, wellness_open)
    cw, ccw = {}, {}
    for a, b in edges:
        cw.setdefault(a, []).append(b); ccw.setdefault(b, []).append(a)
    n = len(roster)
    def blocked(state):
        occ = set(state)
        for i, s in enumerate(state):
            f = foul.get((roster[i], s))
            if f: occ.add(f)
        return occ
    def legal(state):
        if len(set(state)) < n: return False
        for i, s in enumerate(state):
            if s in bar[roster[i]]: return False
        # a fouled stand may not be occupied by another train
        for i, s in enumerate(state):
            f = foul.get((roster[i], s))
            if f and f in state: return False
        return True
    def nxt(state):
        occ = blocked(state); out = []
        for i, s in enumerate(state):
            dirs = []
            if senses[i] in ("cw","free"): dirs.append(cw)
            if senses[i] in ("ccw","free"): dirs.append(ccw)
            for d in dirs:
                for t in d.get(s, []):
                    if t in occ: continue
                    if t not in bar[roster[i]]:
                        ns = state[:i] + (t,) + state[i+1:]
                        if legal(ns): out.append(ns)
                    elif through:
                        for u in d.get(t, []):
                            if u in occ or u in bar[roster[i]]: continue
                            ns = state[:i] + (u,) + state[i+1:]
                            if legal(ns): out.append(ns)
        return out
    states = [s for s in itertools.permutations(stands, n) if legal(s)]
    succ = {s: nxt(s) for s in states}
    dead = sum(1 for s in states if not succ[s])
    index, low, onst, st, comp, comps, c = {}, {}, set(), [], {}, [], 0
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
                elif w in onst: low[v] = min(low[v], index[w])
            if rec: continue
            if low[v] == index[v]:
                mem = []
                while True:
                    w = st.pop(); onst.discard(w); comp[w] = len(comps); mem.append(w)
                    if w == v: break
                comps.append(mem)
            if work:
                u = work[-1][0]; low[u] = min(low[u], low[v])
    good = []
    for k, mem in enumerate(comps):
        if len(mem) < 2: continue
        ok = True
        for i in range(n):
            need = set(stands) - bar[roster[i]]
            if {m[i] for m in mem} != need: ok = False; break
        if ok: good.append(k)
    G = {s for s in states if comp[s] in good}
    pred = {}
    for s in states:
        for t in succ[s]: pred.setdefault(t, []).append(s)
    reach = set(G); todo = list(G)
    while todo:
        x = todo.pop()
        for p in pred.get(x, []):
            if p not in reach: reach.add(p); todo.append(p)
    return len(states), dead, len(G), len(states) - len(reach), len(good)

def row(label, sizes, well, sense_sets, through=True):
    res = [analyse(sizes, well, s, through) for s in sense_sets]
    st = res[0][0]
    print(f"  {label}: states {st}, no-move {min(r[1] for r in res)}..{max(r[1] for r in res)}, "
          f"good set {min(r[2] for r in res)}..{max(r[2] for r in res)}, "
          f"doomed {min(r[3] for r in res)}..{max(r[3] for r in res)}, "
          f"good classes {min(r[4] for r in res)}..{max(r[4] for r in res)}")

free = [("free",)*3]
same = [("cw",)*3, ("ccw",)*3]
mixed = [s for s in itertools.product(("cw","ccw"), repeat=3) if len(set(s)) == 2]
one_fwd = [("free","free","cw"), ("free","cw","free"), ("cw","free","free"),
           ("free","free","ccw"), ("free","ccw","free"), ("ccw","free","free")]
for sizes in ("D700", "both1.5"):
    for well in (True, False):
        print(f"== sidings {sizes}, wellness {'open' if well else 'shut'}")
        row("any direction", sizes, well, free)
        row("all the same way, forward only", sizes, well, same)
        row("two free, one forward only", sizes, well, one_fwd)
        row("mixed ways, forward only", sizes, well, mixed)
        if sizes == "D700":
            row("any direction, NO through leg", sizes, well, free, through=False)
            row("same way, NO through leg", sizes, well, same, through=False)
