"""python -I shot.py 1 2 : draws pages 1 and 2 of signals-readers-detectors.html to page-N.png with one browser start; check : measures all pages (overflow, texts on texts)."""
import io, os, re, subprocess, sys, tempfile, time
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, '..', '..', 'report')
css = io.open(os.path.join(R, 'draft', 'ff.css'), encoding='utf-8').read() + re.search(r"CSS = '''(.*?)'''", io.open(os.path.join(R, 'build.py'), encoding='utf-8').read(), re.S)[1]
h = io.open(os.path.join(D, 'signals-readers-detectors.html'), encoding='utf-8').read(); sty = ''.join(re.findall(r'<style>.*?</style>', h, re.S)); S = re.findall('<section.*?</section>', h, re.S)
chk = 'check' in sys.argv; want = [int(a) for a in sys.argv[1:] if a.isdigit()] or list(range(1, len(S) + 1))
E = [r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', '--headless=new', '--no-first-run', '--disable-gpu', '--hide-scrollbars', '--virtual-time-budget=9000']
JS = r"""<script>document.fonts.ready.then(()=>{let o=[];document.querySelectorAll('.sh').forEach(p=>{const N=p.dataset.n,g=p.querySelector('.pg0'),f=p.querySelector('.ft'),G=g.getBoundingClientRect(),F=f.getBoundingClientRect();let b=0;[...g.children].forEach(c=>{if(c!==f)b=Math.max(b,c.getBoundingClientRect().bottom)});
o.push('page '+N+': body ends '+Math.round(b-G.top)+', footer from '+Math.round(F.top-G.top)+(b>F.top-3?'  OVER':''));
p.querySelectorAll('svg').forEach(v=>{const V=v.getBoundingClientRect(),T=[...v.querySelectorAll('text')].map(t=>[t.textContent,t.getBoundingClientRect(),t.getAttribute('transform')]);T.forEach(([a,r],i)=>{if(r.left<V.left-1||r.right>V.right+1||r.top<V.top-3||r.bottom>V.bottom+4)o.push('  out: '+a);for(let j=i+1;j<T.length;j++){const q=T[j][1],x=Math.min(r.right,q.right)-Math.max(r.left,q.left),y=Math.min(r.bottom,q.bottom)-Math.max(r.top,q.top);if(x>1&&y>4)o.push('  on: '+a+' | '+T[j][0])}})});
p.querySelectorAll('td,th').forEach(c=>{if(c.scrollWidth>c.clientWidth+1)o.push('  cell: '+c.textContent.slice(0,40))})});document.body.innerHTML='<pre>'+o.join('\n').replace(/</g,'&lt;')+'</pre>'})</script>"""
def page(ns, js): return f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}body{{background:#fff;margin:0}}</style>{sty}</head><body>' + ''.join(f'<div class="sh" data-n="{n}" style="width:1056px;height:816px;padding:67px 48px 48px;overflow:hidden;box-sizing:border-box">{S[n-1]}</div>' for n in ns) + (JS if js else '') + '</body></html>'
def run(args, done, limit=85):
    """one browser start; ends as soon as the result is there; kills only its own process"""
    out = os.path.join(tempfile.gettempdir(), f'kitt-signals-out-{os.getpid()}.txt'); f = open(out, 'wb'); p = subprocess.Popen(E + ['--user-data-dir=' + os.path.join(tempfile.gettempdir(), 'kitt-signals-profile')] + args, stdout=f, stderr=subprocess.DEVNULL); t0 = time.time()
    while time.time() - t0 < limit and not done(out) and p.poll() is None: time.sleep(.4)
    time.sleep(.6)
    if p.poll() is None: subprocess.run(['taskkill', '/F', '/T', '/PID', str(p.pid)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=20)
    f.close(); d = open(out, 'rb').read().decode('utf-8', 'replace')
    try: os.remove(out)
    except OSError: pass
    return d, round(time.time() - t0)
q = os.path.join(D, '_s.html'); u = 'file:///' + q.replace('\\', '/')
try:
    if chk:
        io.open(q, 'w', encoding='utf-8').write(page(want, 1)); d, t = run(['--window-size=1056,3000', '--dump-dom', u], lambda o: b'</html>' in open(o, 'rb').read()); m = re.search(r'<pre>(.*?)</pre>', d, re.S); print(m[1] if m else 'no answer', t, 's')
    else:
        for n in want:
            io.open(q, 'w', encoding='utf-8').write(page([n], 0)); png = os.path.join(D, f'page-{n:02d}.png')
            if os.path.exists(png): os.remove(png)
            d, t = run(['--force-device-scale-factor=1.5', '--window-size=1056,816', '--screenshot=' + png, u], lambda o: os.path.exists(png) and os.path.getsize(png) > 9999); print('page', n, 'drawn' if os.path.exists(png) else 'NOT DRAWN', t, 's')
finally:
    if os.path.exists(q): os.remove(q)
