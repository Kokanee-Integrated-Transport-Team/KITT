"""eqsim.py <a.jsonl> <b.jsonl>: the same jobs must give the same result in both files, computing time (ms) and the
observation key mz (only in the sim copy) left out. Prints the count of identical and differing jobs."""
import json, sys
def load(f):
    o = {}
    for l in open(f, encoding='utf-8'):
        r = json.loads(l); r.pop('ms', None); r.pop('mz', None); r.pop('pms', None); o[r['id']] = r
    return o
A, B = load(sys.argv[1]), load(sys.argv[2])
same = [k for k in A if k in B and A[k] == B[k]]
diff = [k for k in A if k in B and A[k] != B[k]]
print('jobs in both', len(set(A) & set(B)), '| identical', len(same), '| differ', len(diff))
for k in diff[:5]:
    print(' ', k, {x: (A[k].get(x), B[k].get(x)) for x in set(A[k]) | set(B[k]) if A[k].get(x) != B[k].get(x)})
