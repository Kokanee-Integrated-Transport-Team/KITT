from final import *
R=load('runs/c4.jsonl'); print(len(R),'not finished',sum(1 for r in R if r['dead'] or r['undel']),'red',sum(r['red'] for r in R),'touch',sum(r['touch'] for r in R),'own',sum(r['own'] for r in R)); G=groups(R)
for r in R:
    if r['dead'] or r['undel']: print(r['id'],r['undel'],r['dead'][:420])
for n,to,ms in (('burst1','b',['dump']),('burst1','d',['dump']),('burst4','mix',['dump']),('burst9','mix',['dump','real'])):
    print(n,to,'first typical slowest tenth last'); table(R,3,(2,3),n,to,ms)
print('Creston as second loading place, 24 mixed')
for t in (2,3):
    for c in (1,2,4,6):
        for m in ('dump','real'):
            for k,g in G.items():
                if k[0].startswith('P3 T%d C%d %s load'%(t,c,m)): s=summ(g); print(k[0],'runs',s['runs'],s['bad'],'first %.1f typ %.1f p90 %.1f last %.1f±%.1f laps %.1f'%(s['first'],s['med'],s['p90'],s['last'],s['lastse'],s['laps']))
