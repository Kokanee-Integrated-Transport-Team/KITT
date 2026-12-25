"""pair.py <results.jsonl ...> [-d]: arms (new, first timing) against no arms, same start, same order, same seed"""
import json,sys,collections as C
def pct(a,p):
    a=sorted(a)
    if not a: return 0
    k=(len(a)-1)*p;i=int(k);return a[i]+(a[min(i+1,len(a)-1)]-a[i])*(k-i)
R=C.defaultdict(dict)
for f in sys.argv[1:]:
    if f[0]=='-': continue
    for l in open(f): r=json.loads(l);b,v=r['case'].split('#');R[(b,r['seed'],f)][v]=r
V=sorted({v for g in R.values() for v in g}); base=[v for v in V if v.endswith('0')][0]
full=[g for g in R.values() if len(g)==len(V)]; print('paired runs',len(full))
def visits(r,t0): return [v for v in r['vis'] if v[5]>=t0-46]
for v in V:
    B=[(b,c) for g in full for b,c in zip(g[v]['beers'],g[base]['beers'])]
    T=[b['total']/60 for b,_ in B if b.get('done')]; d=[b['total']-c['total'] for b,c in B if b.get('done') and c.get('done')]
    h=sum(g[v]['T'] for g in full)/3600; J=[x for g in full for x in g[v].get('alog',[]) if x[2] in('in','out') and x[3]>=0]; J1=[x for g in full for x in g[v].get('alog',[]) if x[2] in('in','out') and x[3]<0]
    E=[x for g in full for x in g[v].get('alog',[]) if len(x)>2 and x[2]=='train did not come']
    W=[x for g in full for x in g[v]['vis'] if x[2]]; dw=[x[7]-x[6] for x in W if x[7] and x[6]]; st=[x[8]-x[5] for x in W if not x[3]]; ar=[x[5]-x[4] for x in W if x[4]]
    print('%-7s beers %d done %d | min %.2f/%.2f/%.1f mean %.3f | against none: mean %+.2f s, same to the second %d%%, later %d, earlier %d, worst %+d | beer trains held by arms %d times, %.0f s; others %d, %.0f s | lift stops %d: after the machine %.2f s (worst %.1f), mark to section empty %.1f, 1.4 m before the cut to mark %.1f | laps/h %.2f %.2f | 0s-wait %.1f%% | bad red %d touch %d dead %d arm rule broken %d | no-shows %d | live A max %s'%(v,len(B),len(T),pct(T,.5),pct(T,.9),max(T or [0]),sum(T)/max(1,len(T)),sum(d)/max(1,len(d)),100*sum(abs(x)<1 for x in d)/max(1,len(d)),sum(x>0 for x in d),sum(x<0 for x in d),max(d or [0]),len(J),sum(x[5] or 0 for x in J),len(J1),sum(x[5] or 0 for x in J1),len(W),sum(dw)/max(1,len(dw)),max(dw or [0]),sum(st)/max(1,len(st)),sum(ar)/max(1,len(ar)),*[sum(g[v]['laps'].get(k,0) for g in full)/h for k in('fr','pa')],100*sum(b['slong']<3 for b,_ in B)/max(1,len(B)),sum(g[v]['red'] for g in full),sum(g[v]['touch'] for g in full),sum(bool(g[v]['dead']) for g in full),sum(g[v].get('armBad',0) for g in full),len(E),max(g[v]['liveMax']['a'] for g in full)))
    if '-d' in sys.argv: print('   beer:',C.Counter((x[2],x[3],x[4],round(x[5] or 0)) for x in J).most_common(12),'\n   other:',C.Counter((x[1],x[2],x[4],round(x[5] or 0)) for x in J1).most_common(14))
