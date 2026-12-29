"""sim/selftest_final.py (SIMULATE stage): selftest_dt.py unchanged in its cells and pass rule, run on the layout study's frozen final
dispatcher page (study/layout-study/final_page.html, copied here as final_page.html, md5 4ec62fff) with the sim copy of the harness.
selftest_dt.py: the layout study's safety self-test (study/layout-study/selftest.py), run on the three layouts of the
double track study. Same harness (run.py, variants.py with the DT model, m3.js, base_today.html), same pass rule:
a run is a problem if it threw an exception, passed a red signal, two trains touched, two trains held the same track,
an order was late, or all trains stopped for good ('dead' all... or turn...). Call again until "left: 0".
Loading only at A (host, D-825 (3)). Unloading: B (Phases 1 and 2), B and E (harness place d, Phase 3); the kitchen
east wall option C is run on the harness place n (Nelson), the nearest place the harness has on the kitchen east side.
Usage: python selftest_dt.py   (results: st_dt_<tag>.jsonl beside this file)"""
import sys, json, os, subprocess, hashlib
D = os.path.dirname(os.path.abspath(__file__)) + '/'
page = D + 'final_page.html'; RES = D + '../results/'
tag = hashlib.md5(b''.join(open(D + f, 'rb').read() for f in ('final_page.html', 'variants.py', 'm3.js', 'selftest_final.py'))).hexdigest()[:8]
L = [dict(id='as drawn', gone=[], add=[]),
     dict(id='two short links', gone=[], add=['TB', 'TS']),
     dict(id='double track', gone=['CR', 'NL', 'WB'], add=['TB', 'DT'])]
C = []; SEEDS = [7, 11, 23, 42]; MIX16 = [''.join('><'[b >> k & 1] for k in range(4)) for b in range(16)]
for l in L:
    i = l['id']
    C += [dict(layout=i, phase=1, load='A', act='b', to='b', mixes=['>', '<'], seeds=SEEDS)]
    C += [dict(layout=i, phase=2, load='A', act='b', to='b', mixes=['>', '<'], seeds=SEEDS)]
    C += [dict(layout=i, phase=2, load='A', act='bn', to=t, mixes=['>', '<'], seeds=SEEDS) for t in 'bn']
    C += [dict(layout=i, phase=3, load='A', act='bd', to=t, mixes=MIX16, seeds=SEEDS[:2]) for t in 'bd']
    C += [dict(layout=i, phase=3, load='A', act='bdn', to=t, mixes=['>>>>', '<<<<', '><>>', '<><<'], seeds=SEEDS[:2]) for t in 'bdn']
for base in ('two short links', 'double track'):
    b = next(l for l in L if l['id'] == base)
    L.append(dict(id=base + ' lt', gone=b['gone'], add=b['add'], var=dict(lt=1)))
    C += [dict(layout=L[-1]['id'], phase=3, load='A', act='bd', to='b', mixes=['>>>>', '<<<<', '><><', '<><>'], seeds=SEEDS[:2], turn=t) for t in ('b1', 'fr', 'pa')]
f = RES + 'st_final_%s.json' % tag; r = RES + 'st_final_%s.jsonl' % tag
json.dump(dict(layouts=L, rounds=dict(sample=dict(cells=C)), chunk=24, page=page, par=None), open(f, 'w'), indent=0)
subprocess.run([sys.executable, D + 'run.py', f, r, '3', '1500', '--long', '--round', 'sample'])
R = [json.loads(x) for x in open(r, encoding='utf-8')] if os.path.exists(r) else []
bad = [x for x in R if x.get('exc') or x.get('red') or x.get('touch') or x.get('own') or x.get('late') or x.get('dead', '').startswith(('all', 'turn'))]
n_all = sum(len(c['mixes']) * len(c['seeds']) for c in C)
print('results file', os.path.basename(r), '|', len(R), 'of', n_all, 'runs done, problems', len(bad))
for x in bad[:20]: print('  ', x['id'], (x.get('exc') or x.get('dead') or 'late')[:200], 'red', x.get('red'), 'touch', x.get('touch'), 'shared track', x.get('own'))
by = {}
for x in R: by.setdefault(x['id'].split('|')[0], []).append(x)
for k, v in by.items(): print('  layout %-22s runs %3d  problems %d' % (k, len(v), sum(1 for x in v if x in bad)))
print('turned round:', sum(x.get('turnT') is not None for x in R if '|turn=' in x['id']), 'of', sum('|turn=' in x['id'] for x in R), '| longest', max([x['turnT'] for x in R if x.get('turnT')], default=None), 's')
print('no train can reach it:', [x['id'] for x in R if x.get('dead') == 'no way'][:8], '| no safe places:', [x['id'] for x in R if x.get('dead') == 'no safe places'][:8])
