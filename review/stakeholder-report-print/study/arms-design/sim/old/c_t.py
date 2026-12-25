import json
L=json.load(open('c_one.json')); json.dump([dict(c,seeds=[91001,91002,91004,91007]) for c in L if c['id'].endswith('2') or c['id'].endswith('0')],open('c_t.json','w'))
