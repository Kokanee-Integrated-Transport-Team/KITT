# shot.py sheet.html out.png : Edge renders a 1100 x 850 sheet at 2x, after printing the page title ('ok' or 'error') and any error text
import os, re, subprocess, sys, tempfile, time
d = os.path.dirname(os.path.abspath(__file__)); src, out = os.path.join(d, sys.argv[1]), os.path.join(d, sys.argv[2])
E = [r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', '--headless=new', '--hide-scrollbars', '--no-first-run', '--force-device-scale-factor=2',
     '--window-size=1100,850', '--virtual-time-budget=20000', '--user-data-dir=' + os.path.join(tempfile.gettempdir(), 'kitt-sheet-%d' % os.getpid())]
url = 'file:///' + src.replace('\\', '/')
r = subprocess.run(E + ['--dump-dom', url], capture_output=True, timeout=120).stdout.decode('utf-8', 'replace')
m = re.search(r'<title>(.*?)</title>', r); print('title:', m and m[1]); e = re.search(r'(Error|TypeError|ReferenceError|SyntaxError)[^<]{0,400}', r); print(e[0] if e else 'no error text')
t0 = time.time(); subprocess.run(E + ['--screenshot=' + out, url], capture_output=True, timeout=150)
print('png', os.path.getsize(out) if os.path.exists(out) and os.path.getmtime(out) > t0 - 1 else 'NOT WRITTEN')
