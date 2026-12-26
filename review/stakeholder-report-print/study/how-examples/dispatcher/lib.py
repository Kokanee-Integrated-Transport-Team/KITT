"""Loads the planner and the small test railway from the repository, read only, with 30 s lift stops and
with counters in the search. Nothing is written there."""
import sys, re, types, pathlib, json
sys.dont_write_bytecode = True
R = pathlib.Path('C:/Users/Matthew/Ron/KITT-dispatcher'); sys.path.insert(0, str(R))
from services.pi_services import traffic_planner as real
src = (R/'services/pi_services/traffic_planner.py').read_text(encoding='utf-8')
def sub(a, b, n=1):
    global src
    assert src.count(a) == n, (src.count(a), a); src = src.replace(a, b)
LOG = {}
# counters only: no line of the search is changed in what it computes
sub("        best, best_cost, front = None, INF, [root]\n", "        best, best_cost, front = None, INF, [root]\n        _L = dict(depth=[], safe=[], given=given, root=root, tested=0); LOG['last'] = _L; LOG.setdefault('all', []).append(_L)\n")
sub("                if c < best_cost and safe(node):\n                    best, best_cost = node, c\n",
    "                if LOG.get('full') and safe(node):\n                    _L['safe'].append((c, depth, node))\n                if c < best_cost and safe(node):\n                    best, best_cost = node, c\n")
sub("            rows = []\n            for node in front:\n                for i, r in enumerate(runners):\n", "            rows = []\n            _d = dict(front=len(front), cand=0, refused=0, dear=0, kept=0, same=0, best=best_cost); _L['depth'].append(_d)\n            for node in front:\n                for i, r in enumerate(runners):\n")
sub("                        result = run(node, i, m)\n                        if result is not None", "                        result = run(node, i, m)\n                        _d['cand'] += 1\n                        _d['refused'] += result is None\n                        _d['dear'] += result is not None and not result[1] < best_cost + 1\n                        if result is not None")
sub("                if key in known:\n                    continue\n", "                if key in known:\n                    _d['same'] += 1\n                    continue\n")
sub("            front = following[:given.beam]\n", "            front = following[:given.beam]\n            _d['kept'] = len(front); _d['worked'] = len(following); _L.setdefault('fronts', [[root]]).append(front)\n")
sub("                new.move = Planned(", "                new.writes = writes\n                new.move = Planned(")
sub('    __slots__ = ("at", "free", "who", "value", "bound", "up", "move")', '    __slots__ = ("at", "free", "who", "value", "bound", "up", "move", "writes")')
sub("        if best is None:\n            return None\n", "        _L['tried'] = tried; _L['best'] = best; _L['cost'] = best_cost\n        if best is None:\n            return None\n")
sub('                late += e + (0 if s.stopped and not q else start * min(1, e / 12))' if 0 else "                    late += e + (0 if s.stopped and not q else start * min(1, e / 12))\n", "                    late += e + (0 if s.stopped and not q else start * min(1, e / 12))\n                req.append((tuple(ids), s.ready + offset + late, need, holder))\n")
sub("            writes: List[Tuple[int, float]] = []\n", "            writes: List[Tuple[int, float]] = []\n            req = []\n")
sub("            t.value = value(i, t)\n            return t,", "            t.value = value(i, t)\n            t.req, t.pen, t.prof, t.r_at = req, c, p, (s.ready, late)\n            return t,")
sub('"ok", "done", "value", "tail")', '"ok", "done", "value", "tail", "req", "pen", "prof", "r_at")')
tp = types.ModuleType('tp'); tp.__dict__['LOG'] = LOG; tp.__file__ = str(R/'x'); sys.modules['tp'] = tp
exec(compile(src, 'traffic_planner(counted)', 'exec'), tp.__dict__)
s2 = (R/'tests/unit/traffic_sim.py').read_text(encoding='utf-8').replace('from services.pi_services import traffic_planner as tp', 'import tp')
assert s2.count('self.now + 45') == 2; s2 = s2.replace('self.now + 45', 'self.now + 30')
sim = types.ModuleType('sim'); sim.__file__ = str(R/'tests/unit/traffic_sim.py'); sys.modules['sim'] = sim
exec(compile(s2, 'traffic_sim(30 s)', 'exec'), sim.__dict__)
class AnyFreeWay(tp.Permission):
    def __init__(self, track, signals): self.track, self.topo = track, tp.rw.Topology(signals)
    def ask(self, name, start, to):
        way = next((r for r in self.topo.routes(start[0], self.track.leaving(start)) if r.block == to[0]), None)
        return tp.Answer(True, '', way.needs) if way else tp.Answer(False, 'no way')
    def ahead(self, name, start, to): return tp.Answer(True)
