"""tab.py <files...>: one line per result file: the beer numbers, by place, and the long trains."""
import json,sys,collections as C
def pct(a,p):
    a=sorted(a); k=(len(a)-1)*p; i=int(k); return a[i]+(a[min(i+1,len(a)-1)]-a[i])*(k-i) if a else 0
def z(B): return '%3.0f%%'%(100*sum(b['slong']<3 for b in B)/len(B)) if B else ' - '
print('%-16s beers | min typ/90/worst | 0 s all  B    D  (by name) |<=60 max s | stand s | laps/h fr pa | m/h fr pa | two+two both moving | und dead red touch | maxstand min'%'')
for f in sys.argv[1:]:
    R=[]; 
    for g in f.split('+'): R+=[json.loads(l) for l in open(g,encoding='utf-8')]
    B=[b for r in R for b in r['beers']]; T=[b['total']/60 for b in B if b.get('done')]; h=sum(r['T'] for r in R)/3600; s=lambda k,i:sum(r[k].get(i,0) for r in R)/h
    nm=100*sum(b['by'].get('fr',0)+b['by'].get('pa',0)<3 for b in B)/max(1,len(B)); print('%-16s %4d | %4.1f/%4.1f/%4.1f | %s %s %s (%3.0f%%) | %3.0f%% %4d | %3.0f | %.1f %.1f | %3.0f %3.0f | %2.0f%% %2.0f%% | %d %d %d %d | %2.0f %2.0f'%(f.replace('.jsonl','').split('+')[0][-16:],len(B),pct(T,.5),pct(T,.9),max(T or[0]),z(B),z([b for b in B if b['to']=='b']),z([b for b in B if b['to']=='d']),nm,100*sum(b['slong']<=60 for b in B)/max(1,len(B)),max([b['slong'] for b in B] or[0]),sum(b['stand'] for b in B)/max(1,len(B)),s('laps','fr'),s('laps','pa'),s('dist','fr'),s('dist','pa'),100*sum(r['two'] for r in R)/3600/h,100*sum(r['oppm'] for r in R)/3600/h,sum(not b.get('done') for b in B),sum(bool(r['dead']) for r in R),sum(r['red'] for r in R),sum(r['touch'] for r in R),max(r['maxst'].get('fr',0) for r in R)/60,max(r['maxst'].get('pa',0) for r in R)/60))
