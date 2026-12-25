"""pool.py: final one-order table, orders to B and to D counted half and half"""
import json,collections as C
from st2 import pct
g=C.defaultdict(lambda:{'b':[],'d':[]});L=C.defaultdict(list);mix=C.defaultdict(lambda:C.defaultdict(list))
for f in('r_g1b.jsonl','r_g1d.jsonl','r_gf.jsonl'):
    for l in open(f):
        r=json.loads(l);v=r['case'].split('#')[1];L[v].append(r)
        for b in r['beers']: g[v][b['to']].append(b);mix[v][r['case'][3:8]].append(b['slong'])
print('variant  beers B+D | 0 s: B D mean | <=60 | max s | min B med/90/max | D med/90/max | laps fr pa | m/h fr pa | two+two | longest stand of a long train')
for v,x in g.items():
    z=lambda B:100*sum(b['slong']<3 for b in B)/len(B);T=lambda k:'%.1f/%.1f/%.1f'%tuple(pct([b['total']/60 for b in x[k]],p) for p in(.5,.9,1));R=L[v];h=sum(r['T'] for r in R)/3600;A=x['b']+x['d']
    a=[b['total']/60 for b in x['b']];d=[b['total']/60 for b in x['d']]
    print('%-7s %3d+%3d | %.0f %.0f %.1f | %.0f | %d | %s | %s | %.1f %.1f | %.0f %.0f | %.0f%% | %d | worst mix %s'%(v,len(a),len(d),z(x['b']),z(x['d']),(z(x['b'])+z(x['d']))/2,100*sum(b['slong']<=60 for b in A)/len(A),max(b['slong'] for b in A),T('b'),T('d'),*[sum(r['laps'].get(t,0) for r in R)/h for t in('fr','pa')],*[sum(r['dist'].get(t,0) for r in R)/h for t in('fr','pa')],100*sum(r['two'] for r in R)/3600/h,max(max(r['maxst'].get('fr',0),r['maxst'].get('pa',0)) for r in R),sorted((round(100*sum(s<3 for s in q)/len(q)),k) for k,q in mix[v].items())[:3]),'red',sum(r['red'] for r in R),'touch',sum(r['touch'] for r in R),'dead',sum(bool(r['dead']) for r in R))
