"""Second check of the delivery times: first runs and new starts together, today and moved against A900. Paired by start; range = 2 x standard error. python check_times.py"""
import json,statistics as S,os
def g(*fs):
    o={}
    for f in fs:
        if os.path.exists(f): o.update({x['id']:x for x in map(json.loads,open(f,encoding='utf-8'))})
    return o
def cmp(a,t,f,key,label):
    K={}
    for i in a:
        if i in t and not a[i]['undel'] and not t[i]['undel']: K.setdefault(key(i),[]).append((f(a[i]),f(t[i])))
    for k,v in sorted(K.items()):
        d=[x-y for x,y in v]; print(f"{label:26s} {k:14s} runs {len(v):3d}  before {S.mean(y for x,y in v):7.1f}  A {S.mean(x for x,y in v):7.1f}  change {S.mean(d):+5.1f} +- {2*S.stdev(d)/len(d)**.5:.1f}")
mean=lambda x:S.mean(b[1] for b in x['b']); last=lambda x:max(b[1] for b in x['b'])/60
k2=lambda i:' '.join(i.split('|')[:2]); k1=lambda i:i.split('|')[0][:8]
for suf,lab in (('_check12','new starts only'),('','first runs only'),('*','all together')):
    fs=lambda n:g(f'runs/{n}.jsonl',f'runs/{n}_check12.jsonl') if suf=='*' else g(f'runs/{n}{suf}.jsonl')
    for b in ('today','moved'): cmp(fs('A900'),fs(b),mean,k2,f'{lab}, s, vs {b}')
fs=lambda n:g(f'runs/{n}_cars.jsonl',f'runs/{n}_cars2.jsonl',f'runs/{n}_checkc1.jsonl')
cmp(fs('A900'),fs('today'),last,k1,'24 at once, last, min')
for n in ('today','moved','A900'):
    r=g(f'runs/{n}_check12.jsonl',f'runs/{n}_checkc1.jsonl').values(); print(n,'new runs',len(r),'red',sum(x['red'] for x in r),'touch',sum(x['touch'] for x in r),'stuck',sum(bool(x['dead']) for x in r),'not delivered',sum(x['undel'] for x in r))
