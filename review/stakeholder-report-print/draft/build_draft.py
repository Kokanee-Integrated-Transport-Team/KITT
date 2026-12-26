# Full draft of the print version: chapters/*.html in the order of table G, with contents pages, into report-draft.html and report-draft.pdf. Pages the host has not approved are listed by status.py, not on the pages.
import glob, html, io, os, re, subprocess, sys, tempfile
D = os.path.dirname(os.path.abspath(__file__)); css = re.search(r"CSS = '''(.*?)'''", io.open(os.path.join(D, '..', 'build.py'), encoding='utf-8').read(), re.S)[1]
css = io.open(os.path.join(D, 'ff.css'), encoding='utf-8').read() + css
css += '@page cover{margin:0;@bottom-right{content:none}@bottom-left{content:none}}.cover{page:cover;width:8.5in;height:10.98in;overflow:hidden}'
F = sorted(f for f in glob.glob(os.path.join(D, 'chapters', '*.html')) if not os.path.basename(f).startswith(('00-', '01-', 'zz-')))
rd = lambda f: io.open(f, encoding='utf-8').read()
# titles for picture pages come from their alt text
T = {'81-layout-study': 'Layout Study: Which Track to Build', '81b-pending': 'Results Pending: Layouts, Trains and Dispatcher', '51-one-controller': 'One Controller for Two Turnouts', '72d-dispatcher': 'Dispatcher: All Trains Planned Ahead', '68-turning': 'Turning Trains: Two Reversing Sections', '40-communication': 'Communications and Control', '21-test-table': 'Proposed Test Table Expansion', '22-fridge': 'The Fridge', '23-elev-load': 'Loading Lift at A (ELEV-LOAD-01)', '24-elev-unload': 'Unloader and Wall Lift at B (ELEV-UNLOAD-01)', '25-bos': 'Beer Order Station: Tap a Card, Get a Beer', '46-backing': 'Stopping Trains at the Lifts', '47-brewery': 'Central Control Enclosure: Columbia Brewery', '72c-kitt-link-full': 'KITT LINK: Full Layout View', '43-lifts': 'Lift Interlocks, Wall Hatches and Cable Routing', '44-unattended': 'Operator Call-Out and Automatic Checks', '45-arms': 'Barrier Arms at the Lifts', '72b-kitt-link': 'KITT LINK: The Operator Screen', '73-code': 'Software: Status and Size', '35-incident': 'The Great Vacuum Disaster of December 2026', '90-glossary': 'Terms and Abbreviations', '15-overview': 'System Overview and Outstanding Design Items', '11-loading': 'Loading and Unloading Cycle Times', '32-power24': '24 V Distribution to the Beer-Handling Equipment', '64-readers': 'Train Identification (RFID)', '67-wye': 'Reversing Sections: Wye and Triangle', '80-cost': 'Cost Status', '91-parts-list': 'Parts List by Phase'}
# order of the chapters, grouped by subject; a chapter that stands in no group stops the build
G = [('Overview', '05-summary 10-beer-chain 15-overview 12-basis'),
     ('Layout and Beer Delivery Times', '20-layout 81-layout-study 81b-pending 67-wye 68-turning 21-test-table'),
     ('Beer-Handling Equipment', '22-fridge 23-elev-load 24-elev-unload 11-loading 25-bos'),
     ('Safety', '38-failsafes 43-lifts 45-arms 46-backing 44-unattended 35-incident 70-before-power'),
     ('Power and Control', '30-power 32-power24 40-communication 47-brewery'),
     ('Turnouts, Signals and Train Identification', '50-turnout 51-one-controller 60-turnout-signals 64-readers'),
     ('Software', '72-software 72d-dispatcher 72b-kitt-link 72c-kitt-link-full 73-code'),
     ('Construction', '41-fit 74-labels 76-prefab'),
     ('Cost, Purchases, Decisions and Schedule', '80-cost 82-buying 78-open-questions 86-next-steps'),
     ('Reference', '91-parts-list 90-glossary')]
K = [k for _, ks in G for k in ks.split()]; have = {os.path.basename(f)[:-5]: f for f in F}
assert sorted(K) == sorted(have), ('chapter without a group, or missing', set(K) ^ set(have)); F = [have[k] for k in K]
clean = lambda x: html.unescape(re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', x))).strip()
Q = {'50-turnout/2': 'What stands at one turnout?', '60-turnout-signals/5': 'What is printed for the signals?', '45-arms/1': 'What does a barrier arm look like?', '45-arms/2': 'Where do the barrier arms stand, and what do they do?'}  # pages that are pictures without a title of their own
def question(k, i, s):
    q = Q.get(f'{k}/{i}')
    if not q:
        m = re.search(r'<title>(.*?)</title>', s, re.S) or re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
        q = clean(m[1]) if m else next(x for x in map(clean, re.split('<[^>]+>', re.sub(r'<style.*?</style>', '', s, flags=re.S))) if x)
    q = re.sub(r'^(KITT LINK|Software|Dispatcher|Columbia Brewery|Communication|24 V supply|Power): ', '', q)
    if q.isupper() or k[:2] in ('72', '73') and len(re.findall(r' [A-Z][a-z]', q)) > 2:
        q = q.capitalize()
        for x, y in ((r'\bat ([abc])(?=\?| worth| kept| is in|$|:| \()', lambda m: 'at ' + m[1].upper()), (r'\((?:cold|elev-load|elev-unload)-01\)', lambda m: m[0].upper()), (r'phase (\d)', r'Phase \1'), (r'full layout', 'full layout'), (r'\bkitt\b', 'KITT'), (r'\bphase (\d): is', r'Phase \1: Is')): q = re.sub(x, y, q, flags=re.I)
    return q
n0 = 1 + 1; NT = 7  # contents: one page of chapters, then NT - 1 pages with the question of every page
n = n0 + NT; parts = []; pagecss = {}; H = {}
for g, ks in G:
    P = []
    for k in ks.split():
        h = rd(have[k]); secs = re.findall(r'<section.*?</section>', h, re.S); m = re.search(r'<h1>(.*?)</h1>', h, re.S); t = T.get(k) or (clean(m[1]) if m else k); c = 'k' + re.sub(r'\W', '', k)
        qs = [(question(k, i, s), n + i - 1) for i, s in enumerate(secs, 1)]
        if k == '91-parts-list': qs = [(f'What does Phase {p} need?', next(x for q, x in qs if f'Phase {p} ' in q)) for p in (1, 2, 3)]
        if len(qs) > 1 and clean(qs[0][0]).lower() == clean(t).lower(): qs = qs[1:]
        P.append((t, n, qs, c, len(secs))); n += len(secs)
        foot = lambda x: '@bottom-left{content:"KITT stakeholder report, sample of 25 December 2026  |  %s";font:9pt D-DIN,Bahnschrift,"Segoe UI",sans-serif;color:#6c6d6f}@bottom-right{content:"%d";font:10pt D-DIN,Bahnschrift,"Segoe UI",sans-serif;color:#6c6d6f}' % (html.unescape(t).replace('"', "'"), x)
        for x in range(P[-1][1], n): pagecss[x] = f'@page p{x}{{{foot(x)}}}@page p{x}w{{size:11in 8.5in;margin:.7in .5in .5in .5in;{foot(x)}}}.kpg{x}{{page:p{x}}}.wide.kpg{x}{{page:p{x}w}}'
        i = iter(range(P[-1][1], n)); H[k] = re.sub(r'<section class="', lambda m: (lambda x: f'<section id="page-{x}" class="kpg{x} ')(next(i)), h); assert next(i, None) is None, k
    parts.append((g, P))
css += '@page{@bottom-left{content:"KITT stakeholder report, sample of 25 December 2026"}}'
row = lambda t, p, st='': f'<tr><td style="{st}"><a href="#page-{p}">{t}</a></td><td style="text-align:right;width:.6in;{st}">{p}</td></tr>'
css += '.toc td{padding:.018in .08in!important;border-top:0!important}.toc a{color:inherit;text-decoration:none}.toc .g td{color:#0000dd;font-weight:600;border-top:1px solid #d9dade!important;padding-top:.05in!important}'
toc = '<section class="page tight"><h1>Contents</h1><p class="note" style="margin:0 0 .05in">The next pages list the question answered on every page.</p><div style="columns:2;column-gap:.35in">' + ''.join('<table class="toc" style="line-height:1.12;font-size:10.4pt;break-inside:avoid;margin:0 0 .13in">' + f'<tr class="g"><td colspan="2">{g}</td></tr>' + ''.join(row(t, p) for t, p, *_ in P) + '</table>' for g, P in parts) + '</div></section>'
blocks = []  # (lines, html): a chapter stays together with its questions
for g, P in parts:
    for j, (t, p, qs, c, cnt) in enumerate(P):
        x = (f'<tr class="g"><td colspan="2">{g}</td></tr>' if j == 0 else ''); L = 1.35 if j == 0 else 0
        x += row(t, p, 'font-weight:600;padding-top:.045in!important'); L += 1.2
        if cnt > 1: x += ''.join(row(q, a, 'padding-left:.3in!important') for q, a in qs); L += len(qs)
        blocks.append((L, x))
cap = 48; pg = [[]]; u = 0
for L, x in blocks:
    if u + L > cap and pg[-1]: pg.append([]); u = 0
    pg[-1].append(x); u += L
print('contents: lines per page up to', round(cap), 'pages', len(pg) + 1); assert len(pg) == NT - 1, 'set NT to ' + str(len(pg) + 1)
toc += ''.join('<section class="page tight"><h1>' + ('Contents by Question' if i == 0 else 'Contents by Question, Continued') + '</h1><table class="toc" style="line-height:1.08;font-size:9.4pt">' + ''.join(x) + '</table></section>' for i, x in enumerate(pg))
import runpy; INV = {v: k for k, v in runpy.run_path(os.path.join(D, 'flatten.py'))['MAP'].items()}
def sharp(m):
    k = INV[m[1]]; assert os.path.exists(os.path.join(D, 'flat', k + '.html')), k
    return f'<div style="width:888px;height:686px;overflow:hidden;position:relative"><iframe src="flat/{k}.html" scrolling="no" style="border:0;width:1100px;height:850px;transform:scale(.8073);transform-origin:0 0;position:absolute;left:0;top:0"></iframe></div>'
cover = rd(os.path.join(D, 'chapters', '00-cover.html'))
def finish(body):
    # drawings go in as code, not as pictures, so that they get the D-DIN font too
    body = re.sub(r'<img src="(fig/[\w-]+\.svg)"[^>]*>', lambda m: re.sub(r'<svg ', '<svg style="max-width:10in;max-height:7.15in;width:10in" ', re.sub(r'^.*?(?=<svg)', '', rd(os.path.join(D, m[1])), flags=re.S), count=1), body)
    # picture pages: real text and lines from flat/ (made by flatten.py), so that they stay sharp at any zoom
    body = re.sub(r'<img src="fig/([\w-]+)\.png"[^>]*>', sharp, body)
    return body
head = '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>KITT stakeholder report, sample</title><style>' + css + '%s</style></head><body>'
full = head.replace('%s', ''.join(pagecss.values())) + finish(cover + toc + ''.join(H[k] for k in K)) + '</body></html>'
io.open(os.path.join(D, 'report-draft.html'), 'w', encoding='utf-8', newline='\n').write(full)
for b in re.findall(r'src="([^"]+)"', full): assert b.startswith('data:') or os.path.exists(os.path.join(D, b)), b
# The PDF is printed in parts of at most 20 pages, two at a time, and joined by join_pdf.py: a busy computer does not finish 200 pages in one go.
# A part whose content has not changed is not printed again. Run the script again until it says that all parts are there.
import hashlib, shutil, time, runpy as rp
from concurrent.futures import ThreadPoolExecutor
W = os.path.join(D, 'parts'); os.makedirs(W, exist_ok=True)
secs = re.findall(r'<section.*?</section>', cover + toc + ''.join(H[k] for k in K), re.S); assert len(secs) == n - 1, (len(secs), n - 1)
# nothing may stand outside a section: it would be lost in the parts
for k in K: assert not re.sub(r'<section.*?</section>|<!--.*?-->', '', H[k], flags=re.S).strip(), ('content outside a section', k)
runs = []; cur = []; size = 0
for i, x in enumerate(secs):
    if cur and (len(cur) >= 12 or size + len(x) > 900000): runs.append(cur); cur = []; size = 0
    cur.append(i); size += len(x)
runs.append(cur); T0 = time.time(); LIM = int(sys.argv[1]) if len(sys.argv) > 1 else 85
def part(r):
    h = head.replace('%s', ''.join(pagecss.get(i + 1, '') for i in r)) + finish(''.join(secs[i] for i in r)).replace('href="#page-', 'href="https://page.invalid/') + '</body></html>'
    for m in set(re.findall(r'src="(flat/[^"]+)"', h)): h += '<!--' + hashlib.md5(rd(os.path.join(D, m)).encode()).hexdigest() + '-->'
    key = hashlib.md5(h.encode()).hexdigest()[:12]; name = f'{r[0] + 1:03d}-{r[-1] + 1:03d}-{key}'; pdf = os.path.join(W, name + '.pdf')
    if not os.path.exists(pdf):
        left = LIM - (time.time() - T0)
        if left < 15: return None
        prof = tempfile.mkdtemp(prefix='kitt-edge-part-'); src = os.path.join(D, '_part_' + name + '.html'); io.open(src, 'w', encoding='utf-8', newline='\n').write(h); tmp = pdf + '.tmp'
        pr = subprocess.Popen([r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', '--headless=new', '--no-pdf-header-footer', '--virtual-time-budget=20000', '--user-data-dir=' + prof, '--print-to-pdf=' + tmp, 'file:///' + src.replace('\\', '/')], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        # Edge often stays open after the file is complete: wait for the end of the file, then stop this Edge only
        whole = lambda: os.path.exists(tmp) and open(tmp, 'rb').read()[-32:].rstrip().endswith(b'%%EOF')
        while time.time() - T0 < LIM and pr.poll() is None and not whole(): time.sleep(.5)
        ok = whole(); time.sleep(.3); pr.kill(); os.remove(src); time.sleep(1); shutil.rmtree(prof, ignore_errors=True)
        if not ok: print('not finished:', name[:7], 'exit', pr.poll()); return None
        for _ in range(20):
            try: os.replace(tmp, pdf); break
            except PermissionError: time.sleep(.5)
    c = len(re.findall(rb'/Type\s*/Page[^s]', open(pdf, 'rb').read()))
    if c != len(r): print(f'SPILL: report pages {r[0] + 1} to {r[-1] + 1} print on {c} pages, planned {len(r)}')
    return pdf
with ThreadPoolExecutor(2) as x: P2 = list(x.map(part, runs))
print('parts ready', sum(p is not None for p in P2), 'of', len(runs))
for f in glob.glob(os.path.join(W, '*.pdf')):
    if f not in P2 and None not in P2: os.remove(f)
if None in P2: sys.exit('run again for the other parts')
marks = [(0, 'Contents', 2)] + [y for g, P in parts for y in [(0, g, P[0][1])] + [(1, html.unescape(t), p) for t, p, *_ in P]]
pdf = os.path.join(D, 'report-draft.pdf'); k = rp.run_path(os.path.join(D, 'join_pdf.py'))['join'](P2, pdf, marks)
print('report-draft.pdf', os.path.getsize(pdf) // 1024, 'KB', k, 'pages, planned', n - 1); assert k == n - 1, 'a page spills over'
