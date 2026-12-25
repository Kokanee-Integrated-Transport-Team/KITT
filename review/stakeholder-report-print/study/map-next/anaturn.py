import json,collections,sys
d=collections.defaultdict(list)
for l in open('r_%s.jsonl'%sys.argv[1]):
    r=json.loads(l); i=r['id'].split('|'); d[i[2],i[3]].append((r.get('turnT'),r.get('now'),r['dead'][:110],'/'.join(r.get('over') or []),r['red'],r['touch']))
for k in sorted(d): print(k,sorted((x[0] or 99999) for x in d[k]),{x[3] for x in d[k]},[x[2] for x in d[k] if x[2]][:2],sum(x[4]+x[5] for x in d[k]))
