"""speed.py <a.jsonl> <b.jsonl>: same runs, same results? and how much faster"""
import json,sys
rd=lambda f:{(r:=json.loads(l))['id']:r for l in open(f,encoding='utf-8')}
a,b=rd(sys.argv[1]),rd(sys.argv[2]); K=[k for k in a if k in b]; st=lambda r:json.dumps({k:v for k,v in r.items() if k not in('ms','pms')},sort_keys=True)
print(len(K),'runs in both, identical',sum(st(a[k])==st(b[k]) for k in K)); 
for p in '23': x=[k for k in K if k.split('|')[1]==p]; print('phase',p,len(x),'ms',*(round(sum(z[k]['ms'] for k in x)/max(1,len(x))) for z in(a,b)),'planning',*(round(sum(z[k].get('pms',0) for k in x)/max(1,len(x))) for z in(a,b)))
