# joins the PDF parts printed by Edge into one file, turns https://page.invalid/<n> links into links to page n, and adds bookmarks
import re
def objects(b):
    x = int(re.findall(rb'startxref\s+(\d+)', b)[-1]); assert b[x:x + 4] == b'xref', 'not a plain Edge PDF'; pos = {}
    m = re.compile(rb'xref\s+').match(b, x); p = m.end()
    while True:
        m = re.compile(rb'(\d+) (\d+)\s*\n').match(b, p)
        if not m: break
        p = m.end(); a, c = int(m[1]), int(m[2])
        for i in range(c):
            e = b[p + 20 * i:p + 20 * i + 20]
            if e[17:18] == b'n': pos[a + i] = int(e[:10])
        p += 20 * c
    tr = b[p:]; root = int(re.search(rb'/Root (\d+) 0 R', tr)[1]); ends = sorted(pos.values()) + [x]; out = {}
    for n, q in pos.items():
        e = ends[ends.index(q) + 1]; raw = b[q:e]; raw = raw[raw.index(b'obj') + 3:raw.rindex(b'endobj')]; i = raw.find(b'stream\n') if b'stream' in raw else -1
        out[n] = (raw, b'') if i < 0 else (raw[:i], raw[i:])
    return out, root
def join(files, dest, marks=()):
    objs = [None, None, None]; kids = []; pages = []  # object 1 catalog, 2 page tree
    for f in files:
        o, root = objects(open(f, 'rb').read()); base = len(objs); new = {n: base + i for i, n in enumerate(sorted(o))}
        ren = lambda d: re.sub(rb'(\d+) 0 R\b', lambda m: b'%d 0 R' % new[int(m[1])], d)
        tree = int(re.search(rb'/Pages (\d+) 0 R', o[root][0])[1])
        def walk(n):
            d = o[n][0]
            if re.search(rb'/Type\s*/Pages\b', d):
                for k in re.findall(rb'(\d+) 0 R', re.search(rb'/Kids\s*\[(.*?)\]', d, re.S)[1]): walk(int(k))
            else: pages.append(new[n])
        walk(tree); kids.append((new[tree], int(re.search(rb'/Count (\d+)', o[tree][0])[1])))
        for n in sorted(o):
            d, st = o[n]; d = ren(d)
            if n == tree: d = re.sub(rb'>>\s*$', b'/Parent 2 0 R>>', d)
            objs.append((d, st))
    objs[2] = (b'<</Type /Pages /Count %d /Kids [%s]>>' % (sum(c for _, c in kids), b' '.join(b'%d 0 R' % k for k, _ in kids)), b'')
    return write(objs, pages, dest, marks)
def write(objs, pages, dest, marks):
    link = lambda m: b'/Dest [%d 0 R /Fit]' % pages[int(m[1]) - 1]
    for i, x in enumerate(objs):
        if x: objs[i] = (re.sub(rb'/A\s*<<[^<>]*\(https://page\.invalid/(\d+)\)[^<>]*>>', link, x[0]), x[1])
    if marks:
        r = len(objs); objs.append(None); ids = [r + 1 + i for i in range(len(marks))]; top = [i for i, m in enumerate(marks) if m[0] == 0]
        txt = lambda t: b'<FEFF' + t.encode('utf-16-be').hex().upper().encode() + b'>'
        for i, (lv, t, p) in enumerate(marks):
            sib = top if lv == 0 else [j for j in range(len(marks)) if marks[j][0] == 1 and max(q for q in top if q < j) == max(q for q in top if q < i)]; s = sib.index(i); d = b'<</Title %s /Dest [%d 0 R /Fit]' % (txt(t), pages[p - 1])
            d += b' /Parent %d 0 R' % (r if lv == 0 else ids[max(q for q in top if q < i)])
            if s: d += b' /Prev %d 0 R' % ids[sib[s - 1]]
            if s + 1 < len(sib): d += b' /Next %d 0 R' % ids[sib[s + 1]]
            if lv == 0:
                ch = [j for j in range(i + 1, len(marks)) if marks[j][0] == 1 and max(q for q in top if q < j) == i]
                if ch: d += b' /First %d 0 R /Last %d 0 R /Count -%d' % (ids[ch[0]], ids[ch[-1]], len(ch))
            objs.append((d + b'>>', b''))
        objs[r] = (b'<</Type /Outlines /First %d 0 R /Last %d 0 R /Count %d>>' % (ids[top[0]], ids[top[-1]], len(top)), b'')
    objs[1] = (b'<</Type /Catalog /Pages 2 0 R /Lang (en-CA)' + (b' /Outlines %d 0 R /PageMode /UseOutlines' % r if marks else b'') + b'>>', b'')
    out = bytearray(b'%PDF-1.4\n%\xe2\xe3\xcf\xd3\n'); pos = []
    for i, x in enumerate(objs):
        if i == 0: continue
        pos.append(len(out)); out += b'%d 0 obj\n' % i + x[0].strip() + b'\n' + x[1] + (b'' if x[1].endswith(b'\n') or not x[1] else b'\n') + b'endobj\n'
    q = len(out); out += b'xref\n0 %d\n0000000000 65535 f \n' % len(objs) + b''.join(b'%010d 00000 n \n' % p for p in pos) + b'trailer\n<</Size %d /Root 1 0 R>>\nstartxref\n%d\n%%%%EOF\n' % (len(objs), q)
    open(dest, 'wb').write(out); return len(pages)
