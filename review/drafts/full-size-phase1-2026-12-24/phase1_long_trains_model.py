"""Phase 1 rest-state model with long trains (D-703). Paper only. Print-only.
A train rests only in a stand at least L + 0.17 m long (E). It may run through
any chain of stands it cannot rest in, without stopping, if every one of them
and the stand at the end are free (taken whole). Sidings both 1.5 m (E).
Not covered: timing, faults, tail release mid-leg, district current, pushing.
"""
import itertools
CW = [("NW","NE"),("NW","WLo"),("NE","LM"),("NE","LS"),("WE","LM"),("WE","LS"),
      ("WLo","WR"),("WR","WE"),("LM","UM"),("LM","US"),("LS","UM"),("LS","US"),
      ("UM","SL"),("US","SL"),("SL","WL"),("WL","NW")]
LEN = dict(NW=4.2, NE=3.9, SL=8.1, WL=4.0, WLo=6.4, WR=6.0, WE=1.0, LM=0.76, LS=0.76, UM=0.76, US=0.76)
STATION = {"LS","US"}          # long trains never use the station sidings, even to pass
TRAINS = dict(BEER=0.35, PAIR=0.42, FREIGHT6=1.5, FREIGHT20=4.0, PASS=5.0)
MARG = dict(LM=0.17, LS=0.17, UM=0.17, US=0.17)
def fits(t, s):
    L = TRAINS[t]
    if s in ("LM","LS","UM","US"): return L + 0.17 <= LEN[s]
    if s == "WE": return L + 0.43 <= LEN[s]
    return L + 0.17 <= LEN[s]
def analyse(roster, senses, well=True):
    edges = [e for e in CW if well or not ({"WLo","WR","WE"} & set(e))]
    stands = sorted({s for e in edges for s in e})
    cw, ccw = {}, {}
    for a, b in edges: cw.setdefault(a, []).append(b); ccw.setdefault(b, []).append(a)
    n = len(roster)
    def dests(i, s, d, occ):
        out = set(); seen = set(); todo = [s]
        while todo:
            x = todo.pop()
            for t in d.get(x, []):
                if t in occ and t != s: continue
                long_ = TRAINS[roster[i]] > 0.6
                if long_ and t in STATION: continue
                if fits(roster[i], t): out.add(t)
                elif t not in seen and t != s: seen.add(t); todo.append(t)
        return out
    def nxt(state):
        occ = set(state); res = []
        for i, s in enumerate(state):
            for sense, d in (("cw", cw), ("ccw", ccw)):
                if senses[i] in (sense, "free"):
                    for t in dests(i, s, d, occ):
                        if t != s: res.append(state[:i] + (t,) + state[i+1:])
        return res
    states = [st for st in itertools.permutations(stands, n) if all(fits(roster[i], st[i]) for i in range(n))]
    succ = {s: nxt(s) for s in states}
    dead = sum(1 for s in states if not succ[s])
    # good set by repeated pruning: keep states from which every train can reach every stand it fits, inside the set
    import sys
    index, low, onst, stk, comp, comps, c = {}, {}, set(), [], {}, [], 0
    for root in states:
        if root in index: continue
        work = [(root, 0)]
        while work:
            v, pi = work.pop()
            if pi == 0: index[v] = low[v] = c; c += 1; stk.append(v); onst.add(v)
            rec = False
            for j in range(pi, len(succ[v])):
                w = succ[v][j]
                if w not in index: work.append((v, j+1)); work.append((w, 0)); rec = True; break
                elif w in onst: low[v] = min(low[v], index[w])
            if rec: continue
            if low[v] == index[v]:
                mem = []
                while True:
                    w = stk.pop(); onst.discard(w); comp[w] = len(comps); mem.append(w)
                    if w == v: break
                comps.append(mem)
            if work: u = work[-1][0]; low[u] = min(low[u], low[v])
    G = 0
    for mem in comps:
        if len(mem) < 2: continue
        if all({m[i] for m in mem} == {s for s in stands if fits(roster[i], s)} for i in range(n)): G += len(mem)
    return len(states), dead, G
for t in TRAINS:
    print(t, TRAINS[t], "rests in:", [s for s in LEN if fits(t, s)])
rosters = [("BEER","BEER","FREIGHT6"), ("BEER","BEER","FREIGHT20"), ("BEER","BEER","PASS"),
           ("BEER","BEER","FREIGHT20","PASS"), ("BEER","BEER","FREIGHT6","PASS")]
for r in rosters:
    for well in (True, False):
        for label, senses in (("any direction", ("free",)*len(r)), ("all clockwise, forward only", ("cw",)*len(r)),
                              ("beer trains free, long trains clockwise only", tuple("free" if x == "BEER" else "cw" for x in r))):
            st, dead, G = analyse(r, senses, well)
            print(f"{'+'.join(r)} | wellness {'open' if well else 'shut'} | {label}: states {st}, no-move {dead}, good set {G}")
