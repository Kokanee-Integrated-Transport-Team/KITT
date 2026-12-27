"""Page kit for the 100-page revision (D-824). Two page kinds:
- landscape diagram page: 960 x 686 px (as study/mechanisms/lib/kit.py), made with kit.page() or mk.ladder_page();
- portrait written page: 720 x 930 px (7.5 x 9.7 in on US letter portrait), made with port().
finish(file, html) writes page.html beside the page.py, prints WORD / OUT / OVERLAP / EDGE / WIDE / OVERFLOW checks, and draws page-1.png.
Usage in a page.py:
    import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
    from rk import *
"""
import io, os, re, subprocess, sys, tempfile, time
L = os.path.dirname(os.path.abspath(__file__))
MK = os.path.normpath(os.path.join(L, '..', '..', 'study', 'mechanisms', 'lib'))
sys.path.insert(0, MK); sys.dont_write_bytecode = True
import kit, mk
from kit import *
from mk import Lad, bx, chain, ladder_page, GNF, GYF, RDF, BLF, BAD, DR

PCSS = '''<style>
.pp .pg0{width:720px;height:930px;position:relative;font:13px/1.34 D-DIN,Bahnschrift,"Segoe UI",sans-serif;color:#2f3034;display:flex;flex-direction:column}
.pp h1{font-size:22px;line-height:1.05;margin:0 0 6px;font-weight:400;color:#6c6d6f;text-transform:uppercase}.pp .ld{font-size:14px;line-height:1.3;font-weight:600;margin:0 0 8px}
.pp h2{font-size:14px;font-weight:600;margin:12px 0 3px;line-height:1.15}.pp h2 span{font-weight:400;color:#6c6d6f}.pp p{margin:0 0 6px}
.pp table{border-collapse:collapse;width:100%;margin:2px 0 6px;font-size:12.4px;line-height:1.22}.pp td,.pp th{padding:2px 7px 2px 0;border-top:1px solid #d9dade;vertical-align:top;text-align:left}.pp th{color:#6c6d6f;font-weight:600;border-top:0;border-bottom:1.2px solid #6c6d6f;vertical-align:bottom}
.pp .n{text-align:right;white-space:nowrap;padding-right:12px}.pp td.k{font-weight:600}.pp tr.g td{font-weight:600;color:#6c6d6f;border-top:1.2px solid #6c6d6f;padding-top:4px}
.pp ul{margin:0 0 6px;padding:0 0 0 15px}.pp li{margin:0 0 3px}.pp .row{display:flex;gap:20px}.pp .ft{position:absolute;left:0;right:0;bottom:0;font-size:12px;color:#6c6d6f;line-height:1.25}
.pp b{font-weight:600}.pp .bl{color:#0000dd}.pp .rd{color:#c8102e}.pp .gn{color:#1a7f37}.pp svg{display:block;flex:none}
.st{display:inline-block;font-size:11px;font-weight:600;letter-spacing:.02em;padding:0 4px;border:1px solid;border-radius:2px;line-height:1.35;white-space:nowrap}
.st.b{color:#1a7f37;border-color:#1a7f37}.st.o{color:#9a6206;border-color:#9a6206}.st.d{color:#0000dd;border-color:#0000dd}.st.p{color:#6c6d6f;border-color:#6c6d6f}.st.x{color:#c8102e;border-color:#c8102e}
</style>'''

# status marks, used in tables and text: built and tested, bought, designed (on paper), proposed, not known
ST = {'built': ('b', 'BUILT, TESTED'), 'bought': ('o', 'BOUGHT'), 'designed': ('d', 'DESIGNED'), 'proposed': ('p', 'PROPOSED'), 'unknown': ('x', 'NOT KNOWN')}
def st(k): c, t = ST[k]; return f'<span class="st {c}">{t}</span>'

def port(title, body, lead='', foot=''):
    """portrait written page"""
    ld = f'<p class="ld">{lead}</p>' if lead else ''
    return f'<section class="port pp">{kit.CSS}{PCSS}<div class="pg0"><h1>{title}</h1>{ld}{body}<div class="ft">{foot}</div></div></section>\n'

def land(title, body, lead='', foot=''):
    """landscape diagram page"""
    h = kit.page(title, lead, body, foot)
    if not lead: h = h.replace('<p class="ld"></p>', '')
    return h.replace('<section class="wide ll">', '<section class="wide ll">' + kit.CSS.replace('</style>', '.ll svg{overflow:visible}.ll svg svg{overflow:hidden}</style>') + PCSS, 1)

JS = mk.JS.replace("let d=document.createElement('pre')",
    "document.querySelectorAll('.pg0').forEach(p=>{if(p.scrollHeight>p.clientHeight+1)o.push('OVERFLOW page content '+(p.scrollHeight-p.clientHeight)+' px too tall');let f=p.querySelector('.ft'),k=[...p.children].filter(c=>c!==f),last=k[k.length-1];if(f&&f.textContent.trim()&&last&&R(last).bottom>R(f).top+1)o.push('OVERFLOW body runs into the foot by '+Math.round(R(last).bottom-R(f).top)+' px')});let d=document.createElement('pre')")

def finish(file, h, shot=1):
    h = re.sub(r'(\d) (s|ms|min|mm|m|V|A|mA|N|Nm|W|kg|%|ohm|kohm|mph|in|ft)(?=[\s,.;:)<])', '\\1\u00a0\\2', h)
    d = os.path.dirname(os.path.abspath(file)); out = os.path.join(d, 'page.html'); io.open(out, 'w', encoding='utf-8', newline='\n').write(h)
    plain = re.sub(r'<[^>]+>', ' ', re.sub(r'<style>.*?</style>', '', h, flags=re.S)); sys.stdout.reconfigure(encoding='utf-8')
    for m in re.finditer(BAD + r"|\b(carry|carries|carrying|carried|delivery time)\b", plain, re.I):
        w = m.group(0).lower()
        if w == 'delivery time' and plain[max(0, m.start()-5):m.start()].lower().strip().endswith('beer'): continue
        print('WORD', plain[max(0, m.start()-30):m.end()+20].replace('\n', ' '))
    n = len(re.findall(r'<section', h)); assert n == 1, f'{n} sections; one page per folder'
    if not shot: return
    portrait = 'class="port' in h
    W, H = (816, 1056) if portrait else (1056, 816)
    css = io.open(os.path.join(DR, 'ff.css'), encoding='utf-8').read() + re.search(r"CSS = '''(.*?)'''", io.open(os.path.join(DR, '..', 'build.py'), encoding='utf-8').read(), re.S)[1]
    t = os.path.join(d, '_p.html'); io.open(t, 'w', encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><style>{css}</style><body style="margin:0"><div style="width:{W}px;height:{H}px;padding:67px 48px 48px;background:#fff;box-sizing:border-box">{h}</div>{JS}')
    E = [r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', '--headless=new', '--no-first-run', '--disable-gpu', '--hide-scrollbars', '--virtual-time-budget=9000', '--force-device-scale-factor=1.5', f'--window-size={W},{H}', '--user-data-dir=' + os.path.join(tempfile.gettempdir(), f'kitt-rev-{os.getpid()}')]
    url = 'file:///' + t.replace('\\', '/'); png = os.path.join(d, 'page-1.png')
    try:
        r = subprocess.run(E + ['--dump-dom', url], capture_output=True, timeout=40).stdout.decode('utf-8', 'replace'); m = re.search(r'<pre id="rep"[^>]*>(.*?)</pre>', r, re.S); print(m[1] if m else 'no report')
    except subprocess.TimeoutExpired: print('report timed out')
    t0 = time.time(); p = subprocess.Popen(E + ['--screenshot=' + png, url], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    while time.time()-t0 < 45 and p.poll() is None and not (os.path.exists(png) and os.path.getmtime(png) > t0 and os.path.getsize(png) > 9999): time.sleep(.5)
    time.sleep(1)
    if p.poll() is None: subprocess.run(['taskkill', '/F', '/T', '/PID', str(p.pid)], capture_output=True)
    os.remove(t); print('drawn' if os.path.exists(png) and os.path.getmtime(png) > t0-1 else 'NOT DRAWN', 'portrait' if portrait else 'landscape')
