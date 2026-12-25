# makes flat/<page>.html: the picture page with real text and lines; only the 3D drawings are images, at 8 pixels per screen pixel (about 950 dpi on paper)
import base64, io, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
D = os.path.dirname(os.path.abspath(__file__)); S = os.path.abspath(os.path.join(D, '..', '..', 'signal-parts')); K = 8
MAP = {'rfid': 'rfid', 'rfid2': 'rfid2', 'power24': 'power24', 'loading': 'loading', 'wye': 'wye', 'cost': 'cost', 'hut': 'turnout-hut', 'hut2': 'turnout-hut-wires', 'overview': 'turnout-overview', 'servo_top_page': 'turnout-moved', 'block': 'block-lights', 'wiring': 'signal-wiring', 'index': 'signal-parts', 'arms': 'barrier-arms', 'arms2': 'barrier-arms-2'}
def one(n):
    h = io.open(os.path.join(S, n + '.html'), encoding='utf-8').read(); c = len(re.findall('<canvas', h))
    if c: assert ',k=4,' in h, n
    h = h.replace(',k=4,', f',k={K},')
    js = """<script>(()=>{let n=0;const f=()=>{if(document.title!=='ok'&&++n<400)return setTimeout(f,50);document.querySelectorAll('canvas').forEach(c=>{const i=new Image;i.src=c.toDataURL('image/jpeg',.94);i.style.cssText='position:absolute;left:0;top:0;width:'+c.style.width+';height:'+c.style.height;i.dataset.px=c.width+'x'+c.height;c.replaceWith(i)});document.querySelectorAll('script').forEach(s=>s.remove());document.body.dataset.flat=1};setTimeout(f,300)})()</script>"""
    p = os.path.join(S, f'_flat_{n}.html'); i = h.rfind('</body>'); io.open(p, 'w', encoding='utf-8').write(h[:i] + js + h[i:])
    d = subprocess.run([r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', '--headless=new', '--hide-scrollbars', '--window-size=1100,850', f'--user-data-dir={tempfile.gettempdir()}\\kitt-flat-{n}', '--virtual-time-budget=60000', '--dump-dom', 'file:///' + p.replace('\\', '/')], timeout=100, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL).stdout.decode('utf-8', 'replace'); os.remove(p)
    ok = 'data-flat="1"' in d and '<canvas' not in d; t = re.search(r'<title>(.*?)</title>', d); px = re.findall(r'data-px="([^"]+)"', d)
    if ok: io.open(os.path.join(D, 'flat', n + '.html'), 'w', encoding='utf-8', newline='\n').write(d)
    return f"{n}: {'ok' if ok and len(px) == c else 'FAILED ' + (t[1] if t else '')} {px} {len(d) // 1024} KB"
if __name__ == '__main__':
    with ThreadPoolExecutor(4) as x: print('\n'.join(x.map(one, sys.argv[1:] or MAP)))
