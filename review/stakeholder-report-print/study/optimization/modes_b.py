"""modes_b.py: second part of modes.py: Phase 3 dispatcher as on the page and with the cure (fix:1), same orders and seeds; then what was left of Phase 2"""
import json; from lists import *; from modes import W,L as A
done={json.loads(l)['id'] for l in open('runs/modes.jsonl')}; L=List()
for i in range(4):
    for _,d in W: L.add('P3 dispatcher, fault cured',dict(phase=3,act='bd',mode='',fix=1),[80001+i*3],d)
    if i<2:
        for _,d in W: L.add('P3 dispatcher',dict(phase=3,act='bd',mode=''),[80001+i*3],d)
L.jobs=[j for j in L.jobs if j['id'] not in done]; L.setups.update(A.setups); L.jobs+=[j for j in A.jobs if j['id'] not in done and j['s'][:2]=='P2']
L.save('runs/modes_b.json')
