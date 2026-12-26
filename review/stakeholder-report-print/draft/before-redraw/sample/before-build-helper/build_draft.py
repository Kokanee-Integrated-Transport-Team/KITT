# Full draft of the print version: chapters/*.html in name order, with a contents page, into report-draft.html and report-draft.pdf. Pages the host has not approved are listed by status.py, not on the pages.
import glob, io, os, re, subprocess, tempfile
D = os.path.dirname(os.path.abspath(__file__)); css = re.search(r"CSS = '''(.*?)'''", io.open(os.path.join(D, '..', 'build.py'), encoding='utf-8').read(), re.S)[1]
css = io.open(os.path.join(D, 'ff.css'), encoding='utf-8').read() + css
css += '@page cover{margin:0;@bottom-right{content:none}@bottom-left{content:none}}.cover{page:cover;width:8.5in;height:10.98in;overflow:hidden}'
F = sorted(f for f in glob.glob(os.path.join(D, 'chapters', '*.html')) if not os.path.basename(f).startswith(('00-', '01-')))
rd = lambda f: io.open(f, encoding='utf-8').read()
# titles for picture pages come from their alt text
T = {'81-layout-study': 'Layout Study: Which Track to Build', '81b-pending': 'Results Pending: Layouts, Trains and Dispatcher', '51-one-controller': 'One Controller for Two Turnouts', '72d-dispatcher': 'Dispatcher: All Trains Planned Ahead', '68-turning': 'Turning Trains: Two Reversing Sections', '40-communication': 'Communications and Control', '21-test-table': 'Proposed Test Table Expansion', '22-fridge': 'The Fridge', '23-elev-load': 'Loading Lift at A (ELEV-LOAD-01)', '24-elev-unload': 'Unloader and Wall Lift at B (ELEV-UNLOAD-01)', '25-bos': 'Beer Order Station: Tap a Card, Get a Beer', '46-backing': 'Stopping Trains at the Lifts', '47-brewery': 'Central Control Enclosure: Columbia Brewery', '72c-kitt-link-full': 'KITT LINK: Full Layout View', '43-lifts': 'Lift Interlocks, Wall Hatches and Cable Routing', '44-unattended': 'Operator Call-Out and Automatic Checks', '45-arms': 'Barrier Arms at the Lifts', '72b-kitt-link': 'KITT LINK: The Operator Screen', '73-code': 'Software: Status and Size', '35-incident': 'The Great Vacuum Disaster of December 2026', '90-glossary': 'Terms and Abbreviations', '15-overview': 'System Overview and Outstanding Design Items', '11-loading': 'Loading and Unloading Cycle Times', '32-power24': '24 V Distribution to the Beer-Handling Equipment', '64-readers': 'Train Identification (RFID)', '67-wye': 'Reversing Sections: Wye and Triangle', '80-cost': 'Cost Status', '91-parts-list': 'Parts List by Phase'}
n = 3; rows = []
for f in F:
    k = os.path.basename(f)[:-5]; h = rd(f); m = re.search(r'<h1>(.*?)</h1>', h, re.S); t = T.get(k) or (re.sub('<.*?>', '', m[1]) if m else k); rows.append((t, n)); n += len(re.findall('<section', h))
toc = '<section class="page tight"><h1>Contents</h1><table style="line-height:1.1;font-size:9.8pt">' + ''.join(f'<tr><td style="padding:.027in .08in">{t}</td><td style="text-align:right;width:.6in;padding:.027in .08in">{p}</td></tr>' for t, p in rows) + '</table></section>'
body = rd(os.path.join(D, 'chapters', '00-cover.html')) + toc + ''.join(map(rd, F))
# drawings go in as code, not as pictures, so that they get the D-DIN font too
body = re.sub(r'<img src="(fig/[\w-]+\.svg)"[^>]*>', lambda m: re.sub(r'<svg ', '<svg style="max-width:10in;max-height:7.15in;width:10in" ', re.sub(r'^.*?(?=<svg)', '', rd(os.path.join(D, m[1])), flags=re.S), count=1), body)
# picture pages: real text and lines from flat/ (made by flatten.py), so that they stay sharp at any zoom
import runpy; INV = {v: k for k, v in runpy.run_path(os.path.join(D, 'flatten.py'))['MAP'].items()}
def sharp(m):
    k = INV[m[1]]; assert os.path.exists(os.path.join(D, 'flat', k + '.html')), k
    return f'<div style="width:888px;height:686px;overflow:hidden;position:relative"><iframe src="flat/{k}.html" scrolling="no" style="border:0;width:1100px;height:850px;transform:scale(.8073);transform-origin:0 0;position:absolute;left:0;top:0"></iframe></div>'
body = re.sub(r'<img src="fig/([\w-]+)\.png"[^>]*>', sharp, body)
io.open(os.path.join(D, 'report-draft.html'), 'w', encoding='utf-8', newline='\n').write('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>KITT stakeholder report, full draft</title><style>' + css + '</style></head><body>' + body + '</body></html>')
for b in re.findall(r'src="([^"]+)"', body): assert os.path.exists(os.path.join(D, b)), b
pdf = os.path.join(D, 'report-draft.pdf')
if os.path.exists(pdf): os.remove(pdf)
subprocess.run([r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', '--headless=new', '--no-pdf-header-footer', '--virtual-time-budget=40000', '--user-data-dir=' + os.path.join(tempfile.gettempdir(), 'kitt-edge-draft'), '--print-to-pdf=' + pdf, 'file:///' + os.path.join(D, 'report-draft.html').replace('\\', '/')], timeout=90, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
b = open(pdf, 'rb').read(); k = len(re.findall(rb'/Type\s*/Page[^s]', b)); print('report-draft.pdf', len(b) // 1024, 'KB', k, 'pages, planned', n - 1); assert k == n - 1, 'a page spills over'
