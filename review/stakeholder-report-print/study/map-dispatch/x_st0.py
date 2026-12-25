import json,collections as C,sys
g=C.defaultdict(list)
for l in open(sys.argv[1]):
    r=json.loads(l); g[r['case'].split('#')[-1] if '#' in r['case'] else 'all'].append(r)
for k,R in sorted(g.items()):
    n=len(R); f=lambda key,t:sum(r[key].get(t,0) for r in R)/n
    low=sum(r['dist'].get('b2',0)+0<60 and r['dist'].get('b1',0)<60 for r in R)
    st=lambda t:sorted(r['maxst'].get(t,0) for r in R)
    print(k,n,'m/h',[round(f('dist',t)) for t in('b1','b2','fr','pa')],'laps',[round(f('laps',t),1) for t in('b1','b2','fr','pa')],'both beers <60 m:',low,'maxst b2',st('b2')[int(n*.9)],st('b2')[-1],'fr p90/max',st('fr')[int(n*.9)],st('fr')[-1],'pa',st('pa')[int(n*.9)],st('pa')[-1],'red',sum(r['red'] for r in R),'dead',sum(bool(r['dead']) for r in R),'ms %.1f'%(sum(r['ps']['ms'] for r in R)/sum(r['ps']['n'] for r in R)) if 'ps' in R[0] else '')
