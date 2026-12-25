import json,sys
for l in open(sys.argv[1]):
    r=json.loads(l)
    if r['v']!='free' and (r['min'] is None or r['min']>18 or r['still']>100 or r['unsafe']): print(r['v'],r['mix'],r['to'],r['seed'],r['min'],r['unsafe'],r['still'],r['refused'],r['fail'],[round(x) for x in r['longest']])
