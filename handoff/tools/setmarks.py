"""Set PR card review marks in a saved meta/prs file (D-631).

Usage: python setmarks.py <saved meta/prs file> <marks.json> <KITT repo path> <out file>
marks.json = [[n, review, short_sha_reviewed, note], ...]; note_sha is the head that was reviewed.
Read meta/prs with the board db_get as_file, run this, then db_write_files op set with ifVersion.
"""
import json, sys, subprocess
src, mk, repo, out = sys.argv[1:5]
t = open(src, encoding='utf-8').read()
d = json.loads(t[t.find('{'):])['data']
for n, review, short, note in json.load(open(mk, encoding='utf-8')):
    full = subprocess.check_output(['git', '-C', repo, 'rev-parse', short]).decode().strip()
    hit = [p for p in d['items'] if str(p['n']) == str(n)]
    assert hit, n
    for p in hit:
        p['review'], p['note'], p['note_sha'] = review, note, full
    print(n, review, full[:7])
json.dump(d, open(out, 'w', encoding='utf-8'), ensure_ascii=False)
