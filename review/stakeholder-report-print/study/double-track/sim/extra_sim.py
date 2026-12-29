"""extra_sim.py <results.jsonl> <out.json>: two extra views for simulation.md.
1. Track B in use (double track only): share of simulated time each train had its middle on track B's line (mz.side[1]).
2. Phase 3 mean beer delivery time difference by destination (B or E), double track against as drawn and against two short
   links, paired by job, 99 % percentile bootstrap over jobs (4,000 resamples)."""
import json, sys, random, statistics
R = {}
for l in open(sys.argv[1], encoding='utf-8'):
    r = json.loads(l); R[r['id']] = r
def tot(r):
    if r.get('exc') or r.get('red') or r.get('touch') or r.get('own') or r.get('gone') or r.get('late') or r.get('dead'): return None
    return (r.get('b') or {}).get('total')
out = {'track_B_share': {}, 'phase3_by_destination': {}}
for ph in (2, 3):
    rs = [r for i, r in R.items() if i.startswith('double track|%d|' % ph)]
    T = sum(r['T'] for r in rs); o = {}
    for t in ('b1', 'b2', 'fr', 'pa'):
        s = sum(((r.get('mz') or {}).get('side') or {}).get(t, [0, 0, 0])[1] for r in rs)
        if any(t in (r.get('dist') or {}) for r in rs): o[t] = round(s / T, 3)
    o['runs_with_a_train_on_B'] = round(sum(1 for r in rs if any(v[1] > 0 for v in ((r.get('mz') or {}).get('side') or {}).values())) / len(rs), 3)
    out['track_B_share'][ph] = o
rnd = random.Random(3)
for to in 'bd':
    for base in ('as drawn', 'two short links'):
        keys = sorted('|'.join(i.split('|')[1:]) for i in R if i.startswith('double track|3|') and i.split('|')[4] == to)
        pr = [(tot(R['double track|' + k]), tot(R.get(base + '|' + k) or {})) for k in keys]
        pr = [(x, y) for x, y in pr if x is not None and y is not None]
        d = [x - y for x, y in pr]
        bs = sorted(statistics.fmean([d[rnd.randrange(len(d))] for _ in d]) for _ in range(4000))
        out['phase3_by_destination']['%s vs %s' % ({'b': 'to B', 'd': 'to E'}[to], base)] = dict(n=len(d), mean=round(statistics.fmean(d), 1), r99=[round(bs[20], 1), round(bs[3979], 1)],
                                                                                              mean_dt=round(statistics.fmean([x for x, _ in pr]), 1), mean_base=round(statistics.fmean([y for _, y in pr]), 1))
json.dump(out, open(sys.argv[2], 'w'), indent=1)
print(json.dumps(out, indent=1))
