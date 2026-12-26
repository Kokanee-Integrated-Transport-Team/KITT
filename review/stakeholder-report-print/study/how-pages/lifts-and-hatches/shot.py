"""python -I shot.py p1a p1b ... : one browser start for all named pages, cut into one png per page. python -I shot.py fit : report preview.py on a zz- copy, removed at once."""
import io, os, re, shutil, subprocess, sys, tempfile, time
D = os.path.dirname(os.path.abspath(__file__)); DR = os.path.join(D, '..', '..', 'report', 'draft'); sys.path.insert(0, D); sys.dont_write_bytecode = True
if 'fit' in sys.argv:
    N = 'zz-lifts-and-hatches.html'; c = os.path.join(DR, 'chapters', N)
    try: shutil.copy(os.path.join(D, '43-lifts-and-hatches.html'), c); r = subprocess.run([sys.executable, '-I', 'preview.py', N], cwd=DR, capture_output=True, text=True, timeout=130); print(r.stdout, r.stderr[-300:])
    finally:
        for f in (c, os.path.join(DR, 'previews', N.replace('.html', '.png')), os.path.join(DR, '_pv_' + N)):
            if os.path.exists(f): os.remove(f)
    sys.exit()
import importlib, kit
Z = 1.5
css = io.open(os.path.join(DR, 'ff.css'), encoding='utf-8').read() + re.search(r"CSS = '''(.*?)'''", io.open(os.path.join(DR, '..', 'build.py'), encoding='utf-8').read(), re.S)[1]
M = sys.argv[1:]; h = os.path.join(D, '_shot.html'); png = os.path.join(D, '_shot.png'); t0 = time.time()
js = "<script>document.fonts.ready.then(()=>{document.querySelectorAll('.pg0').forEach(g=>{const q=g.querySelector('.ft').getBoundingClientRect().top,B=[...g.querySelectorAll('.bx')];B.forEach(b=>{const r=b.getBoundingClientRect();if(r.bottom>q-2||B.some(a=>{const u=a.getBoundingClientRect();return a!==b&&u.left<r.right-1&&r.left<u.right-1&&u.top<r.bottom-2&&r.top<u.bottom-2}))b.style.outline='2px solid magenta'})})})</script>"
if '--mark' not in M: pass
else: M.remove('--mark')
io.open(h, 'w', encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><style>{css}body{{margin:0!important}}section{{break-after:auto!important}}</style>{kit.CSS}' + ''.join(f'<div style="width:1056px;height:816px;padding:67px 48px 48px;background:#fff;box-sizing:border-box;overflow:hidden">{importlib.import_module(m).make()}</div>' for m in M) + (js if '--mark' in sys.argv else ''))
if os.path.exists(png): os.remove(png)
p = subprocess.Popen([r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', '--headless=new', '--no-first-run', '--disable-gpu', '--hide-scrollbars', '--virtual-time-budget=6000', f'--force-device-scale-factor={Z}', f'--window-size=1056,{816*len(M)}', '--user-data-dir=' + os.path.join(tempfile.gettempdir(), 'kitt-lh-shot'), '--screenshot=' + png, 'file:///' + h.replace('\\', '/')], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=0x8000)
while time.time() - t0 < 240 and p.poll() is None and not (os.path.exists(png) and os.path.getsize(png) > 9999): time.sleep(.4)
time.sleep(1)
if p.poll() is None: subprocess.run(['taskkill', '/F', '/T', '/PID', str(p.pid)], capture_output=True)
os.remove(h)
if os.path.exists(png):
    subprocess.run(['powershell', '-NoProfile', '-File', os.path.join(D, 'cut.ps1'), png, str(round(816*Z)), ','.join(os.path.join(D, f'page-{m[1:]}.png') for m in M)], timeout=90)
    os.remove(png); print(M, 'drawn', round(time.time() - t0, 1), 's')
else: print('NOT DRAWN', round(time.time() - t0, 1), 's')
