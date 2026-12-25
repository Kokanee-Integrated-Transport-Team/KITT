import json,sys
for l in open(sys.argv[1]):
    r=json.loads(l)
    for b in r['beers']:
        if b['slong']>float(sys.argv[2]) or b['stand']>float(sys.argv[2])*1.5 or not b.get('done'): print(r['case'],r['seed'],b.get('total'),b['to'],'got',b['got'],'stand',b['stand'],b['by'],b.get('hist'),r['ps'].get('left'),r.get('cut'),'\n   ',(b.get('at') or b.get('end') or '')[:400])
