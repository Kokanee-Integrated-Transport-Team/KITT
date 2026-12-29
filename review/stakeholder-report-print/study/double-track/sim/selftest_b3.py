"""sim/selftest_b3.py (SIMULATE stage): the Phase 3 cells of ../selftest_dt.py, same pass rule, with the third beer train
BEER-03 switched on (run3.py). BEER-03 always starts clockwise: m3.js places trains by the direction mix of BEER-01, BEER-02,
FREIGHT-01 and PASS-01 only. A run is a problem if it threw an exception, passed a red signal, two trains touched, two trains
held the same track, an order was late, or all trains stopped for good.
Usage: python selftest_b3.py   (results: ../results/st_b3_<tag>.jsonl)"""
import sys, json, os, subprocess, hashlib
D = os.path.dirname(os.path.abspath(__file__)) + '/'; RES = D + '../results/'
page = D + 'base_today.html'
tag = hashlib.md5(b''.join(open(D + f, 'rb').read() for f in ('base_today.html', 'variants.py', 'm3.js', 'run3.py', 'selftest_b3.py'))).hexdigest()[:8]
L = [dict(id='as drawn', gone=[], add=[]),
     dict(id='two short links', gone=[], add=['TB', 'TS']),
     dict(id='double track', gone=['CR', 'NL', 'WB'], add=['TB', 'DT'])]
C = []; SEEDS = [7, 11, 23, 42]; MIX16 = [''.join('><'[b >> k & 1] for k in range(4)) for b in range(16)]
for l in L:
    i = l['id']
    C += [dict(layout=i, phase=3, load='A', act='bd', to=t, mixes=MIX16, seeds=SEEDS[:2]) for t in 'bd']
    C += [dict(layout=i, phase=3, load='A', act='bdn', to=t, mixes=['>>>>', '<<<<', '><>>', '<><<'], seeds=SEEDS[:2]) for t in 'bdn']
f = RES + 'st_b3_%s.json' % tag; r = RES + 'st_b3_%s.jsonl' % tag
json.dump(dict(layouts=L, rounds=dict(sample=dict(cells=C)), chunk=24, page=page, par=None, warm=[700, 900]), open(f, 'w'), indent=0)
subprocess.run([sys.executable, D + 'run3.py', f, r, '3', '1500', '--long', '--round', 'sample'])
R = [json.loads(x) for x in open(r, encoding='utf-8')] if os.path.exists(r) else []
bad = [x for x in R if x.get('exc') or x.get('red') or x.get('touch') or x.get('own') or x.get('late') or x.get('dead', '').startswith(('all', 'turn'))]
n_all = sum(len(c['mixes']) * len(c['seeds']) for c in C)
print('results file', os.path.basename(r), '|', len(R), 'of', n_all, 'runs done, problems', len(bad))
for x in bad[:20]: print('  ', x['id'], (x.get('exc') or x.get('dead') or 'late')[:200], 'red', x.get('red'), 'touch', x.get('touch'), 'shared track', x.get('own'))
by = {}
for x in R: by.setdefault(x['id'].split('|')[0], []).append(x)
for k, v in by.items(): print('  layout %-22s runs %3d  problems %d  b3 present %d' % (k, len(v), sum(1 for x in v if x in bad), sum(1 for x in v if 'b3' in (x.get('dist') or {}))))
print('no train can reach it:', [x['id'] for x in R if x.get('dead') == 'no way'][:8], '| no safe places:', [x['id'] for x in R if x.get('dead') in ('no safe places', 'no free placing')][:8])
