"""python -I all.py 46|45 : one tall picture of all pages with one browser start, then cut to one png per page; the check is written below the last page."""
import io, os, re, subprocess, sys, tempfile, time
D = os.path.dirname(os.path.abspath(__file__)); src = io.open(os.path.join(D, 'shot.py'), encoding='utf-8').read(); g = {'__file__': os.path.join(D, 'shot.py')}
exec(src[:src.index("if sys.argv[1] == 'check'")], g); js = re.search(r"js = '''(.*?)'''", src, re.S)[1].replace("document.title=o.join(' ## ')", "document.getElementById('ck').textContent=o.join('\\n')")
k = sys.argv[1]; sty, S = g['secs'](k); n = len(S); H = n*816 + 700; z = 1.6; p = os.path.join(D, f'_a{k}.html'); png = os.path.join(D, f'_a{k}.png')
io.open(p, 'w', encoding='utf-8').write(g['doc'](sty + '<style>section{break-after:auto!important}</style>', ''.join(g['wrap'](s).replace('padding:', 'overflow:hidden;padding:') for s in S) + '<pre id="ck" style="font:15px/1.3 Consolas;white-space:pre-wrap;width:1040px;padding:8px"></pre>', js))
t0 = time.time(); q = subprocess.Popen(g['B'] + [f'--force-device-scale-factor={z}', f'--window-size=1056,{H}', '--screenshot=' + png, 'file:///' + p.replace('\\', '/')], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
while time.time() - t0 < 400 and q.poll() is None and not (os.path.exists(png) and os.path.getmtime(png) > t0 and os.path.getsize(png) > 9999): time.sleep(.5)
time.sleep(1.5)
if q.poll() is None: subprocess.run(['taskkill', '/F', '/T', '/PID', str(q.pid)], capture_output=True)
os.remove(p); ok = os.path.exists(png) and os.path.getmtime(png) > t0; print('drawn' if ok else 'NOT DRAWN', round(time.time() - t0), 's')
if ok:
    ps = f"Add-Type -AssemblyName System.Drawing; $b=[Drawing.Bitmap]::FromFile('{png}'); for($i=1;$i -le {n+1};$i++){{ $y=[int](($i-1)*816*{z}); $h=[int][Math]::Min(816*{z},$b.Height-$y); $c=$b.Clone((New-Object Drawing.Rectangle 0,$y,$b.Width,$h),$b.PixelFormat); $f=if($i -le {n}){{'{D}\\{g['F'][k]}-page-'+$i+'.png'}}else{{'{D}\\_check{k}.png'}}; $c.Save($f); $c.Dispose() }}; $b.Dispose()"
    print(subprocess.run(['powershell', '-NoProfile', '-Command', ps], capture_output=True, text=True).stderr[:500]); os.remove(png)
