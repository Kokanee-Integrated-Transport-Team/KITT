import json
rl=json.load(open('runlist.json')); L={l['id']:l for l in rl['layouts']}; o=[]; i=0
for c in rl['rounds']['coarse']['cells']+rl['rounds']['extra']['cells']:
    if not set(L[c['layout']]['add'])&{'TB','TS','CO'} or c.get('turn'): continue
    i+=1; o.append({**c,'mixes':[c['mixes'][(i*5)%len(c['mixes'])]],'seeds':[99]})
json.dump(dict(layouts=rl['layouts'],study=rl['study'],rounds=dict(a=dict(cells=o),coarse=dict(cells=o)),chunk=24),open('turn/sn.json','w')); print(len(o),{p:sum(c['phase']==p for c in o) for p in(2,3)})
