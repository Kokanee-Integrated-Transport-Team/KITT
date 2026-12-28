"""Revised stakeholder report (D-824): the pages listed in order.py, each a page.html with one <section> made by a
page.py with lib/rk.py. Portrait written pages (class "port") print on US letter portrait, diagram pages on
US letter landscape, in one PDF. Needs Microsoft Edge and internet for the D-DIN font.
Run: python -I build_rev.py            (pages whose page.html is missing are left out and listed)
     python -I build_rev.py --redraw   (runs every page.py first)"""
import html, io, os, re, subprocess, sys, tempfile, time
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(D); P = os.path.join(D, 'pages')
sys.path.insert(0, D); sys.path.insert(0, os.path.join(D, 'lib')); sys.dont_write_bytecode = True
import rk, kit
from order import ORDER, STAMP
rd = lambda f: io.open(f, encoding='utf-8').read()
hf = lambda d: os.path.join(P, d, 'page.html')
if '--redraw' in sys.argv:
    for g, d, t in ORDER:
        f = os.path.join(P, d, 'page.py')
        if d != 'CONTENTS' and os.path.exists(f): print(d, subprocess.run([sys.executable, '-I', f], capture_output=True, text=True, encoding='utf-8').stdout.strip().replace('\n', ' | '))
missing = [d for g, d, t in ORDER if d != 'CONTENTS' and not os.path.exists(hf(d))]
order = [o for o in ORDER if o[1] == 'CONTENTS' or o[1] not in missing]
def contents():
    rows, last = [], None
    for n, (g, d, t) in enumerate(order, 1):
        if not g: continue
        if g != last: rows.append(g); last = g
        rows.append((t, str(n)))
    half = (len(rows) + 1) // 2
    while isinstance(rows[half - 1], str): half -= 1
    right = rows[half:]
    if right and not isinstance(right[0], str): right = [next(x for x in reversed(rows[:half]) if isinstance(x, str)) + ', continued'] + right
    tab = lambda r: kit.table(None, r, (300, 34), num=(1,))
    body = '<style>.cto table{font-size:11px!important;line-height:1.15!important}.cto td{padding:1px 6px 1px 0!important}.cto tr.g td{padding-top:5px!important}</style>' + f'<div class="row cto" style="gap:36px;font-size:11px"><div style="width:342px">{tab(rows[:half])}</div><div style="width:342px">{tab(right)}</div></div>'
    return rk.port('Contents', body)
css = rd(os.path.join(R, 'draft', 'ff.css')) + re.search(r"CSS = '''(.*?)'''", rd(os.path.join(R, 'build.py')), re.S)[1]
foot = lambda t, n: (f'@bottom-left{{content:"{STAMP}  |  {t}";font:9pt D-DIN,Bahnschrift,"Segoe UI",sans-serif;color:#6c6d6f}}'
                     f'@bottom-right{{content:"{n}";font:10pt D-DIN,Bahnschrift,"Segoe UI",sans-serif;color:#6c6d6f}}')
pcss, body, kinds = [], [], []
for n, (g, d, t) in enumerate(order, 1):
    h = contents() if d == 'CONTENTS' else rd(hf(d)).strip()
    secs = re.findall(r'<section.*?</section>', h, re.S); assert len(secs) == 1, (d, len(secs))
    port = 'class="port' in h; kinds.append('P' if port else 'L')
    f = foot(html.unescape(t).replace('"', "'"), n) if n > 1 else '@bottom-left{content:none}@bottom-right{content:none}'
    size = '8.5in 11in' if port else '11in 8.5in'
    pcss.append(f'@page q{n}{{size:{size};margin:.32in .5in .45in .5in;{f}}}.q{n}{{page:q{n}}}')
    hdr = '<div class="fhdr"><img src="lib/flow_logo.png" alt="Flow Engineering"><span>KITT stakeholder report</span></div>'
    h = re.sub(r'(<section[^>]*>)', lambda m: m.group(1) + hdr, h, count=1)
    body.append(h.replace('<section class="', f'<section id="page-{n}" class="q{n} ', 1))
full = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>KITT stakeholder report</title><style>'
        + css + ''.join(pcss) + '.ll,.pp{break-after:page;display:flex!important;flex-direction:column!important;align-items:flex-start!important;justify-content:flex-start!important;page-break-inside:avoid}body section.ll{height:7.6in!important}body section.pp{height:10.1in!important}body .pg0{flex:none!important}.fhdr{flex:none;width:100%;height:.38in;border-top:4px solid #0000DD;display:flex;justify-content:space-between;align-items:center;margin:0 0 .04in;box-sizing:border-box}.fhdr img{height:19px;display:block}.fhdr span{font:9.5pt D-DIN,Bahnschrift,sans-serif;color:#6c6d6f}</style></head><body>' + ''.join(body) + '</body></html>')
src = os.path.join(D, 'rev-report.html'); io.open(src, 'w', encoding='utf-8', newline='\n').write(full)
pdf = os.path.join(D, 'rev-report.pdf'); tmp = pdf + '.tmp'; prof = tempfile.mkdtemp(prefix='kitt-rev-')
if os.path.exists(tmp): os.remove(tmp)
pr = subprocess.Popen([r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', '--headless=new', '--no-pdf-header-footer',
                       '--virtual-time-budget=30000', '--user-data-dir=' + prof, '--print-to-pdf=' + tmp, 'file:///' + src.replace('\\', '/')],
                      stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
whole = lambda: os.path.exists(tmp) and open(tmp, 'rb').read()[-32:].rstrip().endswith(b'%%EOF')
t0 = time.time()
while time.time() - t0 < 180 and pr.poll() is None and not whole(): time.sleep(.5)
ok = whole(); time.sleep(.5); pr.kill(); time.sleep(1)
if not ok: sys.exit('PDF not finished')
os.replace(tmp, pdf)
import fitz
doc = fitz.open(pdf); got = ''.join('P' if p.rect.height > p.rect.width else 'L' for p in doc)
print('rev-report.pdf', os.path.getsize(pdf) // 1024, 'KB,', len(doc), 'pages, planned', len(order), '| portrait', got.count('P'), 'landscape', got.count('L'))
if missing: print('left out (no page.html yet):', len(missing), ', '.join(missing))
assert len(doc) == len(order), 'a page spills over or a page break is missing'
assert got == ''.join(kinds), 'a page printed in the wrong orientation'
