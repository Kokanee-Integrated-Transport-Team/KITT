"""python -I prev.py 22-fridge 1 2 : png of the named pages (all if none), one browser start per page.  python -I prev.py 22-fridge fit : report's own preview.py on a zz- copy, removed at once"""
import io, os, re, subprocess, sys, tempfile, time, shutil
D = os.path.dirname(os.path.abspath(__file__)); DR = os.path.join(D, '..', '..', 'report', 'draft'); B = sys.argv[1]; N = f'zz-{B}.html'; src = os.path.join(D, B + '.html'); c = os.path.join(DR, 'chapters', N)
if 'fit' in sys.argv:
    try: shutil.copy(src, c); print(subprocess.run([sys.executable, '-I', os.path.join(DR, 'preview.py'), N], capture_output=True, text=True, timeout=95).stdout)
    finally:
        for f in (c, os.path.join(DR, 'previews', N.replace('.html', '.png')), os.path.join(DR, '_pv_' + N)):
            if os.path.exists(f): os.remove(f)
    sys.exit()
css = io.open(os.path.join(DR, 'ff.css'), encoding='utf-8').read() + re.search(r"CSS = '''(.*?)'''", io.open(os.path.join(DR, '..', 'build.py'), encoding='utf-8').read(), re.S)[1]
secs = re.findall(r'<section.*?</section>', io.open(src, encoding='utf-8').read(), re.S); sty = re.search(r'<style>.*?</style>', secs[0], re.S)[0]
for i, s in enumerate(secs, 1):
    if len(sys.argv) > 2 and str(i) not in sys.argv[2:]: continue
    h = os.path.join(D, f'_p{i}.html'); base = os.path.abspath(DR).replace('\\', '/')
    io.open(h, 'w', encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><base href="file:///{base}/"><style>{css}</style>{sty}<div style="width:1056px;height:816px;padding:67px 48px 48px;background:#fff">{s}</div>')
    png = os.path.join(D, f'{B}-page-{i}.png'); t0 = time.time(); p = subprocess.Popen([r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', '--headless=new', '--no-first-run', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--virtual-time-budget=9000', '--force-device-scale-factor=1.6', '--window-size=1056,816', '--user-data-dir=' + os.path.join(tempfile.gettempdir(), f'kitt-fo-{os.getpid()}'), '--screenshot=' + png, 'file:///' + h.replace('\\', '/')], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    while time.time() - t0 < 80 and p.poll() is None and not (os.path.exists(png) and os.path.getmtime(png) > t0 and os.path.getsize(png) > 9999): time.sleep(.5)
    time.sleep(1)
    if p.poll() is None: subprocess.run(['taskkill', '/F', '/T', '/PID', str(p.pid)], capture_output=True)
    os.remove(h); print('page', i, 'drawn' if os.path.exists(png) and os.path.getmtime(png) > t0 else 'NOT DRAWN')
