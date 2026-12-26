"""python -I shot.py 46 1 2 : those pages to png (scale 1.8), one browser at a time.  python -I shot.py check : space left, text outside the drawing, texts on each other."""
import io, os, re, subprocess, sys, tempfile, time
D = os.path.dirname(os.path.abspath(__file__)); DR = os.path.join(D, '..', '..', 'report', 'draft'); E = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
css = io.open(os.path.join(DR, 'ff.css'), encoding='utf-8').read() + re.search(r"CSS = '''(.*?)'''", io.open(os.path.join(DR, '..', 'build.py'), encoding='utf-8').read(), re.S)[1]
F = {'46': '46-stopping', '45': '45-arms'}; B = [E, '--headless=new', '--no-first-run', '--disable-gpu', '--hide-scrollbars', '--virtual-time-budget=9000', '--user-data-dir=' + os.path.join(tempfile.gettempdir(), 'kitt-sa')]
def secs(k): h = io.open(os.path.join(D, F[k] + '.html'), encoding='utf-8').read(); return re.search(r'<style>.*?</style>', h, re.S)[0], re.findall(r'<section.*?</section>', h, re.S)
def doc(sty, body, js=''): return f'<!DOCTYPE html><meta charset="utf-8"><style>{css}</style>{sty}{body}{js}'
wrap = lambda s: f'<div class="pp" style="width:1056px;height:816px;padding:67px 48px 48px;background:#fff">{s}</div>'
if sys.argv[1] == 'check':
    js = '''<script>document.fonts.ready.then(()=>{const o=[];document.querySelectorAll('.pg0').forEach((p,i)=>{const f=p.querySelector('.ft').getBoundingClientRect();let b=0;[...p.children].forEach(c=>{if(!c.classList.contains('ft'))b=Math.max(b,c.getBoundingClientRect().bottom)});let m='p'+(i+1)+' free '+Math.round(f.top-b)+' px, footer '+Math.round(f.height);if(p.scrollWidth>962)m+=' TOO WIDE '+p.scrollWidth;
p.querySelectorAll('svg').forEach(v=>{const V=v.getBoundingClientRect(),T=[...v.querySelectorAll('text')].map(t=>[t.textContent,t.getBoundingClientRect(),t.getAttribute('transform')]);T.forEach(([t,r],a)=>{if(r.left<V.left-1||r.right>V.right+1||r.top<V.top-3||r.bottom>V.bottom+3)m+=' | OUT: '+t;for(let q=a+1;q<T.length;q++){const s=T[q][1],w=Math.min(r.right,s.right)-Math.max(r.left,s.left),h=Math.min(r.bottom,s.bottom)-Math.max(r.top,s.top);if(w>2&&h>5&&!T[a][2]&&!T[q][2])m+=' | ON: '+t+' / '+T[q][0]}})});o.push(m)});document.title=o.join(' ## ')})</script>'''
    for k in F:
        sty, S = secs(k); p = os.path.join(D, f'_c{k}.html'); io.open(p, 'w', encoding='utf-8').write(doc(sty, ''.join(map(wrap, S)), js))
        d = subprocess.run(B + ['--dump-dom', 'file:///' + p.replace('\\', '/')], timeout=45, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL).stdout.decode('utf-8', 'replace'); os.remove(p); print(k + '\n' + re.search(r'<title>(.*?)</title>', d, re.S)[1].replace(' ## ', '\n'))
    sys.exit()
k = sys.argv[1]; sty, S = secs(k)
for a in sys.argv[2:]:
    p = os.path.join(D, f'_p{a}.html'); io.open(p, 'w', encoding='utf-8').write(doc(sty, wrap(S[int(a) - 1]))); png = os.path.join(D, f'{F[k]}-page-{a}.png')
    t0 = time.time(); q = subprocess.Popen(B + ['--force-device-scale-factor=1.8', '--window-size=1056,816', '--screenshot=' + png, 'file:///' + p.replace('\\', '/')], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    while time.time() - t0 < 80 and q.poll() is None and not (os.path.exists(png) and os.path.getmtime(png) > t0 and os.path.getsize(png) > 9999): time.sleep(.3)
    time.sleep(.7)
    if q.poll() is None: subprocess.run(['taskkill', '/F', '/T', '/PID', str(q.pid)], capture_output=True)
    os.remove(p); print(k, a, 'drawn' if os.path.exists(png) and os.path.getmtime(png) > t0 else 'NOT DRAWN', round(time.time() - t0), 's')
