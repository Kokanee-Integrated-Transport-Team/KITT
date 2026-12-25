import json,collections,sys
G=collections.defaultdict(list)
for l in open(sys.argv[1]):
    r=json.loads(l); k=r['id'].split('|'); G[k[0],'long' if k[7][5:] in('fr','pa') else 'beer',r.get('from')].append(r['turnT'] if 'turnT' in r else None)
    if r.get('red') or r.get('touch') or r.get('own'): print('BAD',r['id'])
for k,v in sorted(G.items(),key=str): w=sorted(x for x in v if x); print(k,'turned %d of %d, median %s s, longest %s s'%(len(w),len(v),w[len(w)//2] if w else '',w[-1] if w else ''))
