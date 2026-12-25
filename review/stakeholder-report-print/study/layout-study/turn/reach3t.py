import json
R=json.load(open('C:/Users/Matthew/Ron/out-2026-12-24/layout-study/turn/reach3.json')); A=[[],['S2'],['TB'],['TS'],['TB','TS'],['CO'],['CO','TS'],['S2','TB'],['S2','TS'],['S2','TB','TS'],['S2','CO'],['S2','CO','TS']]
G=[]; [G.append(json.loads(k)[0]) for k in R if json.loads(k)[0] not in G]
print('mixes (of 12, loading A) that cannot run / in which some place cannot be reached from some state [places: worst share]'); 
for g in G:
    print('no '+'+'.join(g) if g else 'base')
    for a in A:
        r=R.get(json.dumps((g,a)))
        if not r: continue
        a4={k:v for k,v in r.items() if k.startswith('A ')}; no=[k[2:] for k,v in a4.items() if not v['n']]; w={}
        for k,v in a4.items():
            for u in v:
                if u!='n': w.setdefault(u,[]).append((v[u],k[2:]))
        print('   %-10s cannot run %2d, limited %s'%('+'.join(a) or '-',len(no),{u:'%d mixes, worst %d %%'%(len(x),min(x)[0]) for u,x in w.items()} or 'none'), no if no else '')
