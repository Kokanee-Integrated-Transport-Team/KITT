# python -I preview.py 10-beer-chain.html : draws every page of one draft chapter as it will print, one under the other, to previews/<name>.png,
# and says for each page how full it is. Over 100 % means it does not fit on one page and must be shortened.
import io, os, re, subprocess, sys, tempfile
D = os.path.dirname(os.path.abspath(__file__)); n = sys.argv[1]; src = io.open(os.path.join(D, 'chapters', n), encoding='utf-8').read()
css = re.search(r"CSS = '''(.*?)'''", io.open(os.path.join(D, '..', 'build.py'), encoding='utf-8').read(), re.S)[1]
css = io.open(os.path.join(D, 'ff.css'), encoding='utf-8').read() + css
src = re.sub(r'<img src="(fig/[\w-]+\.svg)"[^>]*>', lambda m: re.sub(r'<svg ', '<svg style="max-width:10in;max-height:7.15in;width:10in" ', re.sub(r'^.*?(?=<svg)', '', io.open(os.path.join(D, m[1]), encoding='utf-8').read(), flags=re.S), count=1), src)
secs = re.findall(r'<section.*?</section>', src, re.S); assert secs, 'no <section>'
out, H = [], 0
for s in secs:
    w = 'class="wide' in s[:60]; W, h, pad = (1056, 816, '67px 48px 48px 48px') if w else (816, 1056, '77px 72px 77px 101px'); H += h + 12
    out.append(f'<div class="pg" style="width:{W}px;height:{h}px;padding:{pad}">{s}</div>')
extra = '.pg{background:#fff;margin:0 0 12px;overflow:hidden;position:relative}body{background:#888!important}section{break-after:auto!important}'
js = "<script>document.fonts.load('600 12px D-DIN');document.fonts.load('400 12px D-DIN').then(()=>document.fonts.ready).then(()=>{document.title=[...document.querySelectorAll('.pg')].map((p,i)=>{const s=p.firstElementChild,c=getComputedStyle(p),h=p.clientHeight-parseFloat(c.paddingTop)-parseFloat(c.paddingBottom),w=p.clientWidth-parseFloat(c.paddingLeft)-parseFloat(c.paddingRight);return 'page '+(i+1)+': '+Math.round(Math.max(s.scrollHeight,s.getBoundingClientRect().height)/h*100)+' % full'+(s.scrollWidth>w+2?' TOO WIDE':'')}).join(' | ')+(document.fonts.check('12px D-DIN')?'':' FONT MISSING')})</script>"
os.makedirs(os.path.join(D, 'previews'), exist_ok=True); p = os.path.join(D, '_pv_' + n)
io.open(p, 'w', encoding='utf-8').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}{extra}</style></head><body>{"".join(out)}{js}</body></html>')
edge = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'; u = 'file:///' + p.replace('\\', '/'); png = os.path.join(D, 'previews', n.replace('.html', '.png'))
base = [edge, '--headless=new', '--hide-scrollbars', '--virtual-time-budget=15000', '--user-data-dir=' + os.path.join(tempfile.gettempdir(), 'kitt-pv-' + n)]
subprocess.run(base + [f'--force-device-scale-factor={min(1.4, 15000 / H):.3f}', f'--window-size=1056,{H}', '--screenshot=' + png, u], timeout=60, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
d = subprocess.run(base + ['--dump-dom', u], timeout=60, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL).stdout.decode('utf-8', 'replace')
print(re.search(r'<title>(.*?)</title>', d)[1]); print('picture:', png); os.remove(p)
