import json,collections,sys
d=collections.defaultdict(list)
for l in open('r_%s.jsonl'%sys.argv[1]):
    r=json.loads(l); i=r['id'].split('|'); b=r['b']; d[i[2][:-4] if i[2][0]=='3' else i[2],i[3]].append((b.get('total') or 9999,b['slong'],r['red']+r['touch']+r.get('own',0),r['dead'][:80],r['id']))
for k in sorted(d): v=sorted(d[k]); print(k,len(v),'median',v[len(v)//2][0],'worst',v[-1][0],'not held %.0f%%'%(100*sum(x[1]<3 for x in v)/len(v)),'bad',sum(x[2] for x in v),[x[3:] for x in v if x[3]][:2])
