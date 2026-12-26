"""python -I prev.py 1a 2b : one png per page. python -I prev.py fit : the report's preview.py on a zz- copy, removed at once."""
import io, os, re, shutil, subprocess, sys, tempfile, time, importlib
D = os.path.dirname(os.path.abspath(__file__)); DR = os.path.join(D, '..', '..', 'report', 'draft'); sys.path.insert(0, D); sys.dont_write_bytecode = True
if 'fit' in sys.argv:
    N = 'zz-unloader-wall-lift.html'; c = os.path.join(DR, 'chapters', N)
    try: shutil.copy(os.path.join(D, '24-unloader-wall-lift.html'), c); r = subprocess.run([sys.executable, '-I', 'preview.py', N], cwd=DR, capture_output=True, text=True, timeout=98); print(r.stdout, r.stderr[-300:])
    finally:
        for f in (c, os.path.join(DR, 'previews', N.replace('.html', '.png')), os.path.join(DR, '_pv_' + N)):
            if os.path.exists(f): os.remove(f)
    sys.exit()
import kit
css = io.open(os.path.join(DR, 'ff.css'), encoding='utf-8').read() + re.search(r"CSS = '''(.*?)'''", io.open(os.path.join(DR, '..', 'build.py'), encoding='utf-8').read(), re.S)[1]
for a in sys.argv[1:]:
    h = os.path.join(D, f'_{a}.html'); png = os.path.join(D, f'page-{a}.png'); t0 = time.time()
    # a pink line under the lowest content if it touches the footer
    js = "<script>document.fonts.ready.then(()=>{const f=document.querySelector('.ft').getBoundingClientRect().top;let m=0;document.querySelectorAll('.pg0>*:not(.ft),.pg0>*:not(.ft) *').forEach(e=>{m=Math.max(m,e.getBoundingClientRect().bottom)});const d=document.createElement('div');d.textContent='room '+Math.round(f-m);d.style.cssText='position:absolute;left:4px;top:4px;font:14px sans-serif;color:'+(f-m<2?'red':'#bbb');document.body.appendChild(d)})</script>"
    s = getattr(importlib.import_module('p' + a[0]), 'page' + a)()
    io.open(h, 'w', encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><style>{css}</style>{kit.CSS}<body style="margin:0"><div style="width:1056px;height:816px;padding:67px 48px 48px;background:#fff;box-sizing:border-box">{s}</div>{js}')
    p = subprocess.Popen([r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', '--headless=new', '--no-first-run', '--disable-gpu', '--hide-scrollbars', '--virtual-time-budget=6000', '--force-device-scale-factor=1.6', '--window-size=1056,816', '--user-data-dir=' + os.path.join(tempfile.gettempdir(), 'kitt-uw-shot'), '--screenshot=' + png, 'file:///' + h.replace('\\', '/')], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=0x8000)
    ok = lambda: os.path.exists(png) and os.path.getmtime(png) > t0 and os.path.getsize(png) > 9999
    while time.time() - t0 < 90 and p.poll() is None and not ok(): time.sleep(.4)
    time.sleep(.8)
    if p.poll() is None: subprocess.run(['taskkill', '/F', '/T', '/PID', str(p.pid)], capture_output=True)
    os.remove(h); print(a, 'drawn' if ok() else 'NOT DRAWN', round(time.time() - t0, 1), 's')
