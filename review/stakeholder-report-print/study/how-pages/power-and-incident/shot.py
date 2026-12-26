# python -I shot.py 1 2 3 4 : up to four pages in one browser start, page-NN.png, with the report's own CSS (for when the computer is too busy for preview.py; same method as the emergency stop example)
import io, os, re, subprocess, sys, tempfile
D = os.path.dirname(os.path.abspath(__file__)); R = r'C:\Users\Matthew\Ron\out-2026-12-24\report'
css = io.open(os.path.join(R, 'draft', 'ff.css'), encoding='utf-8').read() + re.search(r"CSS = '''(.*?)'''", io.open(os.path.join(R, 'build.py'), encoding='utf-8').read(), re.S)[1]
h = io.open(os.path.join(D, 'power-and-incident.html'), encoding='utf-8').read(); c2 = re.search('<style>.*?</style>', h, re.S)[0]; S = re.findall('<section.*?</section>', h, re.S)
A = [int(a) for a in sys.argv[1:]]; p, big = os.path.join(D, '_s.html'), os.path.join(D, '_s.png')
io.open(p, 'w', encoding='utf-8').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}body{{background:#fff}}section{{break-after:auto!important}}</style>{c2}</head><body>' + ''.join(f'<div style="width:1056px;height:816px;padding:67px 48px 48px;overflow:hidden">{S[a-1].replace(c2, "")}</div>' for a in A) + '</body></html>')
try:
    subprocess.run([r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', '--headless=new', '--hide-scrollbars', '--virtual-time-budget=8000', '--user-data-dir=' + os.path.join(tempfile.gettempdir(), 'kitt-powerpi-shot'), '--force-device-scale-factor=1.4', f'--window-size=1056,{816*len(A)}', '--screenshot=' + big, 'file:///' + p.replace('\\', '/')], timeout=88, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=0x8000)
    H = 816*1.4
    ps = "Add-Type -AssemblyName System.Drawing; $b=[System.Drawing.Bitmap]::FromFile('%s'); " % big + ''.join("$r=New-Object System.Drawing.Rectangle 0,%d,$b.Width,%d; $c=$b.Clone($r,$b.PixelFormat); $c.Save('%s'); $c.Dispose(); " % (round(i*H), int(H), os.path.join(D, f'page-{a:02d}.png')) for i, a in enumerate(A)) + '$b.Dispose()'
    r = subprocess.run(['powershell', '-NoProfile', '-Command', ps], timeout=60, capture_output=True, text=True); print(A, 'ok', r.stderr[-300:])
except subprocess.TimeoutExpired: print(A, 'timeout')
finally:
    for x in (p, big):
        if os.path.exists(x): os.remove(x)
