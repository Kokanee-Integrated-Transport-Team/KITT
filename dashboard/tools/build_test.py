"""Build a local test copy of the KITT Coordination Board with a stubbed database.

Usage:
  python -I build_test.py PAGE.html DB.json OUT.html

DB.json comes from snapshot.py. The stub replaces claude.use(): 'db' serves the snapshot
(collections, coordinator/heartbeat, the viewer's saved layout) and records every write in
window.__WRITES without sending anything; 'user' answers isOwner/me/profiles; other
capabilities (room, assets, sample, desktop) are refused, as for a viewer without them.
Errors land in window.__ERRS.

Query string of OUT.html:
  me=<uid>        viewer uid (default: meta/people owner_uid)
  owner=0         viewer is not the page owner (default 1)
  signedout=1     no database (signed-out view)
  hb=stale|live   heartbeat 90 min old, or the snapshot's own times (default: 5 min old)
  assets=1        photo upload available (records the upload in __WRITES, returns a fake /_blob/ url)
  layout=saved    a saved per-viewer layout (pinned prs, folded git and usage, custom order,
                  theme light, newest-first sort) in localStorage and data/users/<me>/layout;
                  default 'fresh' clears localStorage first
"""
import json
import sys

STUB = r"""<script>
window.__DB = __DATA__;
(function(){
  const q = new URLSearchParams(location.search);
  window.__ERRS = []; window.__WRITES = [];
  addEventListener('error', e => window.__ERRS.push(String(e.message || e)));
  addEventListener('unhandledrejection', e => window.__ERRS.push('rejection: ' + String(e.reason)));
  const D = window.__DB, docs = D.__docs || {};
  const meta = D.meta || {}; const ownerUid = (meta.people && meta.people.owner_uid) || 'u_test';
  const me = q.get('me') || ownerUid;
  const now = Date.now(); const hbm = q.get('hb') || 'fresh';
  const hb0 = docs['coordinator/heartbeat'] || {};
  const HB = hbm === 'live' ? hb0 : Object.assign({}, hb0, {last_check: new Date(now - (hbm === 'stale' ? 90 : 5) * 60000).toISOString(), next_check: new Date(now + (hbm === 'stale' ? -70 : 15) * 60000).toISOString()});
  const SAVED = {pinned: ['prs'], folded: ['git', 'usage'], order: ['usage', 'prs', 'inbox', 'dlog', 'phases', 'fin', 'family', 'requests', 'votes', 'photos', 'shopping', 'mom'], theme: 'light', at: now, front20: true, fin31: true, ph57: true, qsort: 'num-desc'};
  try { localStorage.removeItem('kitt-ron-layout'); if (q.get('layout') === 'saved') localStorage.setItem('kitt-ron-layout', JSON.stringify(Object.assign({}, SAVED, {at: now - 1000}))); } catch (e) {}
  if (q.get('layout') === 'saved') docs['data/users/' + me + '/layout'] = SAVED;
  const L = {};
  const snap = p => ({docs: Object.entries(D[p] || {}).map(([id, v]) => ({id, data: () => v}))});
  const fire = p => (L[p] || []).forEach(fn => fn(snap(p)));
  const split = p => { const i = p.lastIndexOf('/'); return [p.slice(0, i), p.slice(i + 1)]; };
  const docSnap = p => p === 'coordinator/heartbeat' ? {exists: true, data: () => HB} : docs[p] ? {exists: true, data: () => docs[p]} : {exists: false, data: () => null};
  const db = {
    collection: p => ({onSnapshot: ok => { (L[p] = L[p] || []).push(ok); setTimeout(() => ok(snap(p)), 10); return () => {}; }}),
    doc: p => ({
      onSnapshot: ok => { setTimeout(() => ok(docSnap(p)), 10); return () => {}; },
      get: async () => docSnap(p),
      set: async v => { window.__WRITES.push(['set', p, v]); const [c, id] = split(p); if (c.split('/').length % 2) { (D[c] = D[c] || {})[id] = v; fire(c); } else docs[p] = v; },
      delete: async () => { window.__WRITES.push(['delete', p]); const [c, id] = split(p); if (D[c]) delete D[c][id]; fire(c); }
    })
  };
  window.claude = {use: async name => {
    if (name === 'db') { if (q.get('signedout') === '1') throw new Error('signed out'); return db; }
    if (name === 'user') return {isOwner: async () => q.get('owner') !== '0', me: async () => ({id: me}), profiles: async ids => Object.fromEntries(ids.map(i => [i, {name: 'Name ' + String(i).slice(2, 6)}]))};
    if (name === 'assets' && q.get('assets') === '1') return {upload: async f => { window.__WRITES.push(['upload', String(f && f.name)]); return {id: 'a' + Date.now(), url: '/_blob/test' + Date.now()}; }};
    throw new Error('no ' + name);
  }};
})();
</script>
"""


def main(argv):
    if len(argv) != 3:
        print(__doc__)
        return 2
    page = open(argv[0], encoding='utf-8').read()
    data = json.load(open(argv[1], encoding='utf-8'))
    stub = STUB.replace('__DATA__', json.dumps(data, ensure_ascii=False).replace('</', '<\\/'))
    i = page.find('<body>')
    if i < 0:
        print('no <body> in the page')
        return 1
    i += len('<body>')
    open(argv[2], 'w', encoding='utf-8').write(page[:i] + '\n' + stub + page[i:])
    print('ok', argv[2])
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
