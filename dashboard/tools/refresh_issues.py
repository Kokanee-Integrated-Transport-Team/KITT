"""Build the meta/issues record for the KITT Coordination Board (GitHub issues panel, D-571 page round).

Usage:
  python -I dashboard/tools/refresh_issues.py --out issues.json [--repo OWNER/NAME] [--limit 100]

Reads open issues with the GitHub CLI (`gh`, signed in) and writes one JSON document for meta/issues:
  {updated, repo, items: [{n, title, author, labels, created, updated, url, comments, for_ron, for_ron_count,
   last: {author, at}, for_ron_comments: [{author, at, url, text, urgent}]}]}
for_ron is true when the title starts with 'for-ron' or any comment starts with 'for-ron' (case ignored); the
newest three for-ron comments are kept, text cut to 280 characters. Items are sorted: for-ron first, newest
activity first. The script prints the size and refuses to write over 30 KB (start-here rule 6). It only reads
GitHub; writing the record to the board is a separate ArtifactData set with ifVersion.
"""
import argparse
import datetime
import json
import re
import subprocess
import sys

FOR_RON = re.compile(r'^\s*for-ron\b', re.I)
URGENT = re.compile(r'^\s*for-ron\s+urgent\b', re.I)


def trim(s, n):
    s = re.sub(r'\s+', ' ', str(s or '')).strip()
    return s if len(s) <= n else s[:n - 1].rstrip() + '\u2026'


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--repo', default='Kokanee-Integrated-Transport-Team/KITT')
    ap.add_argument('--limit', type=int, default=100)
    a = ap.parse_args(argv)
    raw = subprocess.run(['gh', 'issue', 'list', '-R', a.repo, '--state', 'open', '--limit', str(a.limit), '--json',
                          'number,title,author,labels,createdAt,updatedAt,url,comments'],
                         capture_output=True, text=True, encoding='utf-8', check=True).stdout
    items = []
    for i in json.loads(raw):
        cs = i.get('comments') or []
        fr = [c for c in cs if FOR_RON.match(c.get('body') or '')]
        last = cs[-1] if cs else None
        items.append({
            'n': i['number'], 'title': trim(i['title'], 160), 'author': (i.get('author') or {}).get('login', ''),
            'labels': [l.get('name', '') for l in i.get('labels') or []], 'created': i.get('createdAt', ''),
            'updated': i.get('updatedAt', ''), 'url': i.get('url', ''), 'comments': len(cs),
            'for_ron': bool(FOR_RON.match(i['title']) or fr), 'for_ron_count': len(fr),
            'last': {'author': (last.get('author') or {}).get('login', ''), 'at': last.get('createdAt', '')} if last else None,
            'for_ron_comments': [{'author': (c.get('author') or {}).get('login', ''), 'at': c.get('createdAt', ''),
                                  'url': c.get('url', ''), 'text': trim(c.get('body'), 280),
                                  'urgent': bool(URGENT.match(c.get('body') or ''))} for c in fr[-3:]][::-1],
        })
    items.sort(key=lambda x: (not x['for_ron'], ''.join(chr(255 - ord(ch)) for ch in x['updated'])))
    doc = {'updated': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), 'repo': a.repo, 'items': items}
    s = json.dumps(doc, ensure_ascii=False)
    size = len(s.encode('utf-8'))
    print('issues', len(items), 'for-ron', sum(1 for x in items if x['for_ron']), 'bytes', size)
    if size > 30000:
        print('over 30 KB: lower --limit or shorten the kept text')
        return 1
    open(a.out, 'w', encoding='utf-8').write(s)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
