"""mkrunlist_dt.py: writes runlist_dt.json, the timing run for the next stage (PREPARED, NOT RUN in the design stage).
Same cell form and warm start as the layout study's sample.json (warm [700, 900], chunk 20). Loading only at A (D-825 (3)).
Plan: Phase 2 A to B; Phase 3 A to B and E (harness place d). Controls without the west siding, because the double track has none.
Run: python run.py runlist_dt.json r_dt.jsonl 4 85 --round plan   (repeat until "left: 0"; only after selftest_dt.py says problems 0)"""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
L = [dict(id='as drawn', gone=[], add=[]),
     dict(id='as drawn, no west siding', gone=['WB'], add=[]),
     dict(id='two short links', gone=[], add=['TB', 'TS']),
     dict(id='two short links, no west siding', gone=['WB'], add=['TB', 'TS']),
     dict(id='double track', gone=['CR', 'NL', 'WB'], add=['TB', 'DT'])]
MIX16 = [''.join('><'[b >> k & 1] for k in range(4)) for b in range(16)]
C = []
for l in L:
    C += [dict(tier=1, layout=l['id'], phase=2, load='A', act='b', to='b', mixes=['>', '<'], seeds=list(range(1, 25)))]
    C += [dict(tier=1, layout=l['id'], phase=3, load='A', act='bd', to=t, mixes=MIX16, seeds=list(range(1, 7))) for t in 'bd']
json.dump(dict(layouts=L, rounds=dict(plan=dict(cells=C)), chunk=20, warm=[700, 900]), open(os.path.join(D, 'runlist_dt.json'), 'w'), indent=0)
print('runlist_dt.json:', len(L), 'layouts,', sum(len(c['mixes']) * len(c['seeds']) for c in C), 'runs')
