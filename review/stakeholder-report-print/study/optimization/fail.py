import sys; f=sys.argv[1]; sys.argv=['x']
from paired import *
from collections import defaultdict
G=load(f); A=defaultdict(lambda:[0,0,0,0,0]); nr=[]
for k,R in G.items():
    d=BY[k]; s=stat(R); r=d['rule']+('TB' if 'TB' in d['add'] else '')
    if not s: nr.append(k); continue
    for key in((r,'C' if 'c' in d['act'] else '-','N' if 'n' in d['act'] else '-','T%d'%d['beers']),(r,'T%d'%d['beers'],'gone '+','.join(d['gone'])),(r,'T%d'%d['beers'],'S2' if 'S2' in d['add'] else 'no S2'),(r,'T%d'%d['beers'],d['load'])):
        a=A[key]; a[0]+=1; a[1]+=s['undel']>0; a[2]+=s['bad']; a[3]+=s['norun']; 
print('cannot run at all',len(nr)); print('designs, with undelivered, bad, runs that cannot start')
for k,v in sorted(A.items(),key=lambda x:(len(x[0]),x[0])): print(k,v[:4])
