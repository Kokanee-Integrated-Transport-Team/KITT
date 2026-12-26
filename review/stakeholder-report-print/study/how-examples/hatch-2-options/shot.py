# python shot.py : all pages in one browser start, cut into page-1.png ... ; waits long, for when the computer is busy
import io, os, re, subprocess, sys, tempfile, time
D = os.path.dirname(os.path.abspath(__file__)); DR = os.path.join(D, '..', '..', 'report', 'draft')
css = io.open(os.path.join(DR, 'ff.css'), encoding='utf-8').read() + re.search(r"CSS = '''(.*?)'''", io.open(os.path.join(DR, '..', 'build.py'), encoding='utf-8').read(), re.S)[1]
secs = re.findall(r'<section.*?</section>', io.open(os.path.join(D, 'hatch-2-options.html'), encoding='utf-8').read(), re.S); n = len(secs); Z = 1.8
js = "<script>document.fonts.ready.then(()=>{})</script>"
h = os.path.join(D, '_all.html'); png = os.path.join(D, '_all.png'); io.open(h, 'w', encoding='utf-8').write(f'<!DOCTYPE html><meta charset="utf-8"><style>{css}body{{margin:0;background:#fff}}section{{break-after:auto!important}}</style>' + ''.join(f'<div style="width:1056px;height:816px;padding:67px 48px 48px;box-sizing:border-box;background:#fff;overflow:hidden">{s}</div>' for s in secs) + js)
t = time.time(); p = subprocess.Popen([r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', '--headless=new', '--no-first-run', '--disable-gpu', '--hide-scrollbars', '--timeout=60000', f'--force-device-scale-factor={Z}', f'--window-size=1056,{816*n}', '--user-data-dir=' + os.path.join(tempfile.gettempdir(), 'kitt-h2-shot'), '--screenshot=' + png, 'file:///' + h.replace('\\', '/')], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=0x8000)
while time.time() - t < 560 and not (os.path.exists(png) and os.path.getsize(png) > 9999): time.sleep(1)
time.sleep(3)
if p.poll() is None: subprocess.run(['taskkill', '/F', '/T', '/PID', str(p.pid)], capture_output=True)
if os.path.exists(png):
    ps = f"Add-Type -AssemblyName System.Drawing; $b=New-Object System.Drawing.Bitmap '{png}'; $h=[int][math]::Floor($b.Height/{n}); for($i=0;$i -lt {n};$i++){{$r=New-Object System.Drawing.Rectangle 0,($i*$h),$b.Width,$h; $c=$b.Clone($r,$b.PixelFormat); $c.Save('{D}\\page-'+($i+1)+'.png'); $c.Dispose()}}; $b.Dispose()"
    subprocess.run(['powershell', '-NoProfile', '-Command', ps], timeout=200); os.remove(png); print(n, 'pages', round(time.time() - t), 's')
else: print('NOT DRAWN')
os.remove(h)
