# python -I prev.py 1 3 : previews the named pages (all if none) through the report's own preview.py, under a zz- name that is removed at once
import io, os, re, shutil, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__)); R = r'C:\Users\Matthew\Ron\out-2026-12-24\report\draft'; f = 'zz-estop.html'; t = os.path.join(R, 'chapters', f)
h = io.open(os.path.join(D, 'emergency-stop.html'), encoding='utf-8').read(); css = re.search('<style>.*?</style>', h, re.S)[0]; secs = re.findall('<section.*?</section>', h, re.S)
for i in ([int(a) for a in sys.argv[1:]] or range(1, len(secs) + 1)):
    q = secs[i-1]; q = q if css in q else q.replace('<div class="es">', css + '<div class="es">', 1); io.open(t, 'w', encoding='utf-8').write(q)
    try: r = subprocess.run([sys.executable, '-I', 'preview.py', f], cwd=R, timeout=70, capture_output=True, text=True); print(i, r.stdout.split('\n')[0], r.stderr[-200:])
    except subprocess.TimeoutExpired: print(i, 'timeout')
    finally:
        for x in (t, os.path.join(R, '_pv_' + f)):
            if os.path.exists(x): os.remove(x)
    p = os.path.join(R, 'previews', 'zz-estop.png')
    if os.path.exists(p): shutil.move(p, os.path.join(D, f'page-{i}.png'))
