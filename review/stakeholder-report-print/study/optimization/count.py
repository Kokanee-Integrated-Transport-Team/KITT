"""count.py: how many simulations were run (every results file in runs/): runs, beers delivered, hours simulated"""
import json,glob
T=[0,0,0]
for f in sorted(glob.glob('runs/*.jsonl')):
    if 'speed_page' in f: continue
    n=b=0; h=0
    for l in open(f,encoding='utf-8'):
        try: r=json.loads(l)
        except ValueError: continue
        n+=1; b+=len(r.get('b',[])); h+=r.get('T',0)/3600
    T=[T[0]+n,T[1]+b,T[2]+h]; print('%-28s %7d runs %8d beers %8.0f h'%(f[5:],n,b,h))
print('%-28s %7d runs %8d beers %8.0f h (without the warm-up of each run)'%('all',*T))
