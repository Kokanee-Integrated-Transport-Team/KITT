"""eqcheck.py: the DT change in variants.py must leave the other layouts untouched. Runs the self-test cells of 'as drawn'
and 'two short links' (and their lt versions) with the ORIGINAL harness (study/layout-study/run.py and variants.py) on the same
page and compares every run with the result of this folder's harness (computing times ms and pms left out). Call again until it prints the comparison."""
import json, os, subprocess, sys, glob
D = os.path.dirname(os.path.abspath(__file__)) + '/'
st = sorted(glob.glob(D + 'st_dt_*.json'), key=os.path.getmtime)[-1]; rl = json.load(open(st))
keep = {l['id'] for l in rl['layouts'] if 'double' not in l['id']}
rl['layouts'] = [l for l in rl['layouts'] if l['id'] in keep]; rl['rounds']['sample']['cells'] = [c for c in rl['rounds']['sample']['cells'] if c['layout'] in keep]
f = D + 'eq_orig.json'; r = D + 'eq_orig.jsonl'; json.dump(rl, open(f, 'w'))
subprocess.run([sys.executable, os.path.join(D, '..', 'layout-study', 'run.py'), f, r, '4', '80', '--round', 'sample'])
A = {json.loads(x)['id']: json.loads(x) for x in open(st[:-5] + '.jsonl')}; B = {json.loads(x)['id']: json.loads(x) for x in open(r)}
n = len([c for c in rl['rounds']['sample']['cells'] for m in c['mixes'] for s in c['seeds']])
same = [k for k in B if k in A and {x: v for x, v in A[k].items() if x not in ('ms', 'pms')} == {x: v for x, v in B[k].items() if x not in ('ms', 'pms')}]
diff = [k for k in B if k in A and k not in same]
print(f'original harness runs done {len(B)} of {n}; identical to this harness {len(same)}; different {len(diff)}: {diff[:10]}')
