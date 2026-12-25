"""speed.py: the same 96 single orders of Phase 3 on the page in Edge (4 browsers, 24 runs a page, as run.py does it) and in Node (4 workers), one after the other"""
import json,time,subprocess,sys,os,io,tempfile,shutil; from concurrent.futures import ThreadPoolExecutor
from lists import *; import prooflist as P, proof_page as G
C=[dict(n=900+i,var=dict(gone=[],add=[]),show='',pars={},jobs=[P.job(3,'A','bd','bd'[k%2],M4[(k+i*5)%16],90000+i*24+k) for k in range(24)]) for i in range(4)]
G.js='window.WARM=[700,900];'+G.js; G.OUT=G.D+'runs/speed_page.jsonl'; open(G.OUT,'w').close(); t=time.time()
with ThreadPoolExecutor(4) as ex: list(ex.map(G.go,C))
a=time.time()-t; R=[r for l in open(G.OUT) for r in json.loads(l)['r']]; print('Edge: %d runs in %.0f s, inside the runs %.2f s each'%(len(R),a,sum(r['ms'] for r in R)/1000/max(1,len(R))),flush=True)
L=List()
for c in C:
    for j in c['jobs']: L.add('P3',dict(phase=3,act='bd'),[j['seed']],{'kind':'one','n':1},to=j['to'],mx=[''.join(j['dirs'].values())])
L.save('runs/speed.json')
for f in ('runs/speed_node.jsonl','runs/speed_node.jsonl.code'):
    if os.path.exists(f): os.remove(f)
t=time.time(); subprocess.run(['C:/Users/Matthew/Ron/tools/node/node.exe','sim/run.js','runs/speed.json','runs/speed_node.jsonl','--workers','4','--prio','normal'],stdout=subprocess.DEVNULL); a=time.time()-t
N=[json.loads(l) for l in open('runs/speed_node.jsonl')]; print('Node: %d runs in %.0f s, inside the runs %.2f s each'%(len(N),a,sum(r['ms'] for r in N)/1000/max(1,len(N))))
p={r['id'].split('|')[5]+r['id'].split('|')[4]:r['b'].get('total') for r in R}; n=0;d=[]
for r in N:
    s=r['id'].split('|'); k=s[4]+s[3]; n+=1
    if abs((p.get(k) or -9)-(r['b'][0][1] if r['b'] else -99))>1: d.append((k,p.get(k),r['b'][:1]))
print('same delivery time: %d of %d'%(n-len(d),n),d[:6])
