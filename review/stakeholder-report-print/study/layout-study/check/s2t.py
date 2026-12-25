import json,collections,sys
def rd(f): return {r['id']:r for r in map(json.loads,open(f))}
A=rd(sys.argv[1]); N=rd(sys.argv[2]); R=list(N.values())
print(len(R),collections.Counter(r['dead'][:9] for r in R),'late',sum(bool(r.get('late')) for r in R),'red',sum(r['red'] for r in R),'touch',sum(r['touch'] for r in R),'own',sum(r.get('own',0) for r in R),'exc',sum('exc' in r for r in R))
g=collections.defaultdict(lambda:([],[]))
for i in N:
    if i in A:
        k=i.split('|')
        for x,r in ((0,A[i]),(1,N[i])): g[k[0],k[1],k[2],k[5] if k[1]=='2' else ''][x].append((r.get('b') or {}).get('total') or 9999)
for k,(a,b) in g.items(): print('%-34s'%' '.join(k),'before mean %4d max %4d  after mean %4d max %4d  within 200 s: %d of %d -> %d'%(sum(a)/len(a),max(a),sum(b)/len(b),max(b),sum(x<=200 for x in a),len(a),sum(x<=200 for x in b)))
