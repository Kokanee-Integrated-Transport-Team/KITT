"""ana_sim.py <results.jsonl> [<results2.jsonl> ...] [--out summary.json] [--boot 4000]
Counts and ranges for simulation.md. One row per (layout, phase). Only jobs that every layout of the phase has run are used
(paired: the same order, direction mix and seed on every layout).
- unsafe: runs with an exception, a red signal passed, trains touching, two trains holding the same track, or a train on
  track that is out of the layout. Must be 0; if not, the timing of that row does not count.
- stuck: orders not delivered (late = not within 60 min, or the run ended with all trains still, or 'no way').
- beer delivery time = order given to can delivered (m3.js b.total, seconds). Mean; middle (half faster; even split = mean of
  the two middle beers, as the layout study); slow tenth (nearest rank: the beer below which 90 % of beers lie).
- ranges: 99 % percentile bootstrap over jobs (one job = order, direction mix, seed), the same resample for every layout, so the
  differences from the layout as drawn are paired.
- laps: full laps = passes through the wellness room (m3.js laps, as the layout study); laps along the kitchen south side
  (sim m3.js mz.ks); metres per hour (m3.js dist). All per hour of simulated time, warm start included, summed over runs.
- long train stops: stops of 3 s or more per hour (mz.hold), share of time standing in them (mz.hs), changes of running
  direction per hour (mz.rv).
- passes on the kitchen east and south stretch (mz.ev), per hour and as share of runs with at least one.
- beer held: beers that stood 3 s or more behind FREIGHT-01, PASS-01 or a missing plan (m3.js b.slong), as the layout study."""
import json, sys, random, statistics, math
opt = {sys.argv[i][2:]: sys.argv[i+1] for i in range(1, len(sys.argv)-1) if sys.argv[i].startswith('--')}
args = [a for i, a in enumerate(sys.argv[1:], 1) if not a.startswith('--') and not sys.argv[i-1].startswith('--')]
OUT = opt.get('out'); NB = int(opt.get('boot', 4000))
R = {}
for f in args:
    for l in open(f, encoding='utf-8'):
        r = json.loads(l); R[r['id']] = r
LAYS = ['as drawn', 'two short links', 'double track', 'as drawn, no west siding', 'two short links, no west siding']
def key(i):
    p = i.split('|'); return p[0], int(p[1]), '|'.join(p[2:])
by = {}
for i, r in R.items():
    lay, ph, k = key(i); by.setdefault(ph, {}).setdefault(lay, {})[k] = r
def unsafe(r): return bool(r.get('exc') or r.get('red') or r.get('touch') or r.get('own') or r.get('gone'))
def tot(r):
    b = r.get('b') or {}
    return b.get('total') if not unsafe(r) and not r.get('late') and not r.get('dead') else None
def middle(v):
    v = sorted(v); n = len(v)
    return v[n//2] if n % 2 else (v[n//2-1] + v[n//2]) / 2
def slow10(v):
    v = sorted(v); return v[max(0, math.ceil(0.9*len(v)) - 1)]
def stats(v): return dict(mean=statistics.fmean(v), middle=middle(v), slow10=slow10(v)) if v else None
def q(v, a): v = sorted(v); return v[min(len(v)-1, max(0, int(round(a*(len(v)-1)))))]
def rng(v): return [q(v, 0.005), q(v, 0.995)] if v else None
LONG = ('fr', 'pa')
def rates(rs):
    T = sum(r.get('T', 0) for r in rs) / 3600 or 1e-9; o = {}
    for t in LONG:
        if not any(t in (r.get('dist') or {}) for r in rs): continue
        o[t] = dict(full_laps_h=sum((r.get('laps') or {}).get(t, 0) for r in rs)/T,
                    south_laps_h=sum((r.get('mz', {}).get('ks') or {}).get(t, 0) for r in rs)/T,
                    m_h=sum((r.get('dist') or {}).get(t, 0) for r in rs)/T,
                    stops_h=sum((r.get('mz', {}).get('hold') or {}).get(t, 0) for r in rs)/T,
                    stand_share=sum((r.get('mz', {}).get('hs') or {}).get(t, 0) for r in rs)/(T*3600),
                    reverse_h=sum((r.get('mz', {}).get('rv') or {}).get(t, 0) for r in rs)/T)
    ev = {}
    for r in rs:
        for k, n in (r.get('mz', {}).get('ev') or {}).items():
            kd = k.split(':')[1]; ev[kd] = ev.get(kd, 0) + n
    o['passes_h'] = {k: v/T for k, v in ev.items()}
    o['passes_h_all'] = sum(ev.values())/T
    o['runs_with_pass'] = sum(1 for r in rs if r.get('mz', {}).get('ev'))/max(1, len(rs))
    o['beer_reverse_h'] = sum(n for r in rs for t, n in (r.get('mz', {}).get('rv') or {}).items() if t not in LONG)/T
    o['hours'] = T
    return o
summary = {}
for ph in sorted(by):
    lays = [l for l in LAYS if l in by[ph]]
    keys = sorted(set.intersection(*[set(by[ph][l]) for l in lays]))
    if not keys: continue
    rnd = random.Random(20261228 + ph)
    boots = [[rnd.randrange(len(keys)) for _ in keys] for _ in range(NB)]
    base = 'as drawn'
    for lay in lays:
        rs = [by[ph][lay][k] for k in keys]
        tt = [tot(r) for r in rs]
        v = [x for x in tt if x is not None]
        row = dict(layout=lay, phase=ph, runs=len(rs), unsafe=sum(unsafe(r) for r in rs),
                   unsafe_ids=[r['id'] for r in rs if unsafe(r)][:10],
                   stuck=sum(1 for r in rs if not unsafe(r) and tot(r) is None),
                   stuck_ids=[(r['id'], r.get('late'), (r.get('dead') or '')[:80]) for r in rs if not unsafe(r) and tot(r) is None][:10],
                   delivered=len(v), **{k: round(x, 1) for k, x in (stats(v) or {}).items()},
                   held_share=sum(1 for r in rs if (r.get('b') or {}).get('slong', 0) >= 3)/len(rs),
                   held_mean_s=statistics.fmean([(r.get('b') or {}).get('slong', 0) for r in rs]))
        bs = {'mean': [], 'middle': [], 'slow10': []}
        for B in boots:
            a = [tt[i] for i in B if tt[i] is not None]
            if not a: continue
            s = stats(a)
            for k in ('mean', 'middle', 'slow10'): bs[k].append(s[k])
        for k in ('mean', 'middle', 'slow10'): row[k + '_r99'] = [round(x, 1) for x in rng(bs[k])] if bs[k] else None
        # paired differences from each base layout (prefix d = against as drawn, e = against two short links)
        for pre, base in (('d', 'as drawn'), ('e', 'two short links')):
            if lay == base or base not in by[ph]: continue
            bt = [tot(by[ph][base][k]) for k in keys]
            pr = [(x, y) for x, y in zip(tt, bt) if x is not None and y is not None]
            if not pr: continue
            row[pre + 'mean'] = round(statistics.fmean([x - y for x, y in pr]), 1)
            sx, sy = stats([x for x, _ in pr]), stats([y for _, y in pr])
            row[pre + 'middle'] = round(sx['middle'] - sy['middle'], 1); row[pre + 'slow10'] = round(sx['slow10'] - sy['slow10'], 1)
            dm, dd, d9 = [], [], []
            for B in boots:
                p2 = [(tt[i], bt[i]) for i in B if tt[i] is not None and bt[i] is not None]
                if not p2: continue
                dm.append(statistics.fmean([x - y for x, y in p2]))
                sx, sy = stats([x for x, _ in p2]), stats([y for _, y in p2])
                dd.append(sx['middle'] - sy['middle']); d9.append(sx['slow10'] - sy['slow10'])
            row[pre + 'mean_r99'] = [round(x, 1) for x in rng(dm)]; row[pre + 'middle_r99'] = [round(x, 1) for x in rng(dd)]; row[pre + 'slow10_r99'] = [round(x, 1) for x in rng(d9)]
        row['rates'] = rates(rs)
        # ranges on the lap rates: same bootstrap
        lr = {}
        for t in LONG:
            if t not in row['rates']: continue
            fl, sl, st, mh, ss = [], [], [], [], []
            for B in boots[:1000]:
                sub = [rs[i] for i in B]; rr = rates(sub)
                fl.append(rr[t]['full_laps_h']); sl.append(rr[t]['south_laps_h']); st.append(rr[t]['stops_h']); mh.append(rr[t]['m_h']); ss.append(rr[t]['stand_share'])
            lr[t] = dict(full_laps_h_r99=[round(x, 2) for x in rng(fl)], south_laps_h_r99=[round(x, 2) for x in rng(sl)], stops_h_r99=[round(x, 2) for x in rng(st)],
                         m_h_r99=[round(x) for x in rng(mh)], stand_share_r99=[round(x, 3) for x in rng(ss)])
        pa = []
        for B in boots[:1000]:
            pa.append(rates([rs[i] for i in B])['passes_h_all'])
        lr['passes_h_all_r99'] = [round(x, 2) for x in rng(pa)]
        row['rates_r99'] = lr
        summary.setdefault(str(ph), []).append(row)
for ph, rows in summary.items():
    print('\nPHASE', ph)
    for r in rows:
        print('%-32s n %4d unsafe %d stuck %d | mean %6.1f %s mid %6.1f %s slow10 %6.1f %s | held %.2f mean held %.0f s' % (
            r['layout'], r['runs'], r['unsafe'], r['stuck'], r.get('mean', -1), r.get('mean_r99'), r.get('middle', -1), r.get('middle_r99'),
            r.get('slow10', -1), r.get('slow10_r99'), r['held_share'], r['held_mean_s']))
        for pre, nm in (('d', 'vs as drawn'), ('e', 'vs two short links')):
            if pre + 'mean' in r:
                print('     %-19s mean %s %s middle %s %s slow tenth %s %s' % (nm, r[pre+'mean'], r[pre+'mean_r99'], r[pre+'middle'], r[pre+'middle_r99'], r[pre+'slow10'], r[pre+'slow10_r99']))
        rt = r['rates']
        for t in LONG:
            if t in rt:
                x = rt[t]; y = r['rates_r99'][t]
                print('     %s full %.2f %s south %.2f %s m/h %.0f %s stops/h %.1f %s stand %.0f%% %s rev/h %.2f' % (t, x['full_laps_h'], y['full_laps_h_r99'], x['south_laps_h'], y['south_laps_h_r99'], x['m_h'], y['m_h_r99'], x['stops_h'], y['stops_h_r99'], 100*x['stand_share'], y['stand_share_r99'], x['reverse_h']))
        print('     passes/h %s all %.2f %s runs with pass %.0f%% beer rev/h %.2f hours %.1f' % ({k: round(v, 2) for k, v in rt['passes_h'].items()}, rt['passes_h_all'], r['rates_r99']['passes_h_all_r99'], 100*rt['runs_with_pass'], rt['beer_reverse_h'], rt['hours']))
        if r['unsafe_ids']: print('     UNSAFE', r['unsafe_ids'])
        if r['stuck_ids']: print('     STUCK', r['stuck_ids'])
if OUT:
    json.dump(dict(files=args, boot=NB, jobs_per_phase={ph: summary[ph][0]['runs'] for ph in summary}, rows=summary), open(OUT, 'w'), indent=1)
    print('written', OUT)
