# python -I shot.py 5 : one page to page-5.png with the report's own CSS, one browser start (for when the computer is too busy for preview.py)
import io, os, re, subprocess, sys, tempfile
D = os.path.dirname(os.path.abspath(__file__)); R = r'C:\Users\Matthew\Ron\out-2026-12-24\report'
css = io.open(os.path.join(R, 'draft', 'ff.css'), encoding='utf-8').read() + re.search(r"CSS = '''(.*?)'''", io.open(os.path.join(R, 'build.py'), encoding='utf-8').read(), re.S)[1]
h = io.open(os.path.join(D, 'power-and-incident.html'), encoding='utf-8').read(); c2 = re.search('<style>.*?</style>', h, re.S)[0]; S = re.findall('<section.*?</section>', h, re.S)
for a in sys.argv[1:]:  # one browser start per page
    p = os.path.join(D, f'_s{a}.html'); io.open(p, 'w', encoding='utf-8').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}body{{background:#fff}}</style>{c2}</head><body><div style="width:1056px;height:816px;padding:67px 48px 48px;overflow:hidden">{S[int(a)-1].replace(c2, "")}</div></body></html>')
    try: subprocess.run([r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', '--headless=new', '--hide-scrollbars', '--virtual-time-budget=8000', '--user-data-dir=' + os.path.join(tempfile.gettempdir(), 'kitt-powerpi-shot'), '--force-device-scale-factor=1.4', '--window-size=1056,816', '--screenshot=' + os.path.join(D, f'page-{int(a):02d}.png'), 'file:///' + p.replace('\\', '/')], timeout=88, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=0x8000); print(a, 'ok')
    except subprocess.TimeoutExpired: print(a, 'timeout')
    finally: os.remove(p)
