"""mkrunlist_sim.py: writes sim/runlist_sim.json, the timing runs of the SIMULATE stage.
Same orders, cell form, warm start (warm [700, 900]) and chunk as ../runlist_dt.json (made by ../mkrunlist_dt.py in the design stage):
  Phase 2: loading at A, unloading at B, both running directions (mix '>' clockwise, '<' counter-clockwise).
  Phase 3: loading at A, unloading at B and E (harness place d), order to B or to E, all 16 direction mixes of BEER-01, BEER-02,
           FREIGHT-01, PASS-01.
One order per run after its own warm start (m3.js). The same job (phase, order, mix, seed) is run on every layout: paired.
Rounds add seeds, so a later round extends an earlier one in the same results file:
  r1: Phase 2 seeds 1 to 24, Phase 3 seeds 1 to 6 (= runlist_dt.json)     r2: Phase 2 seeds 25 to 72, Phase 3 seeds 7 to 12
  r3: Phase 2 seeds 73 to 120, Phase 3 seeds 13 to 18                      eq: a small set for the equality check
  r4: Phase 2 only, seeds 121 to 360 (Phase 2 runs are short; narrows the Phase 2 ranges)
  b3: Phase 3 only, the three layouts of the study, seeds 1 to 12, for run3.py (third beer train BEER-03 on)
Layouts: the three of the study, plus the two controls without the west siding (the double track has none).
Run: python mkrunlist_sim.py, then python run.py runlist_sim.json ../results/sim.jsonl 3 2400 --long --round r1"""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
L = [dict(id='as drawn', gone=[], add=[]),
     dict(id='two short links', gone=[], add=['TB', 'TS']),
     dict(id='double track', gone=['CR', 'NL', 'WB'], add=['TB', 'DT']),
     dict(id='as drawn, no west siding', gone=['WB'], add=[]),
     dict(id='two short links, no west siding', gone=['WB'], add=['TB', 'TS'])]
MIX16 = [''.join('><'[b >> k & 1] for k in range(4)) for b in range(16)]
SEEDS = dict(r1=(range(1, 25), range(1, 7)), r2=(range(25, 73), range(7, 13)), r3=(range(73, 121), range(13, 19)))
R = {}
for rn, (s2, s3) in SEEDS.items():
    C = []
    for l in L:
        C += [dict(tier=1, layout=l['id'], phase=2, load='A', act='b', to='b', mixes=['>', '<'], seeds=list(s2))]
        C += [dict(tier=1, layout=l['id'], phase=3, load='A', act='bd', to=t, mixes=MIX16, seeds=list(s3)) for t in 'bd']
    R[rn] = dict(cells=C)
R['r4'] = dict(cells=[dict(tier=1, layout=l['id'], phase=2, load='A', act='b', to='b', mixes=['>', '<'], seeds=list(range(121, 361))) for l in L])
R['b3'] = dict(cells=[dict(tier=1, layout=l['id'], phase=3, load='A', act='bd', to=t, mixes=MIX16, seeds=list(range(1, 13))) for l in L[:3] for t in 'bd'])
C = []
for l in L[:3]:
    C += [dict(tier=1, layout=l['id'], phase=2, load='A', act='b', to='b', mixes=['>', '<'], seeds=[1, 2])]
    C += [dict(tier=1, layout=l['id'], phase=3, load='A', act='bd', to='b', mixes=['>>>>', '<><>'], seeds=[1])]
R['eq'] = dict(cells=C)
json.dump(dict(layouts=L, rounds=R, chunk=20, warm=[700, 900]), open(os.path.join(D, 'runlist_sim.json'), 'w'), indent=0)
for rn, r in R.items():
    print(rn, sum(len(c['mixes']) * len(c['seeds']) for c in r['cells']), 'runs')
