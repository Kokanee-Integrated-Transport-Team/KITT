# 3D pictures for the pages on turnout signals and tag readers: same models and drawing code as signal-parts/, on white, without any words.
# Writes fig/sr-<name>.jpg and signals_readers_points.json (where each part lies in its picture). python -I signals_readers_render.py [cutaway cable cover mast]
import base64, io, json, os, re, subprocess, sys, tempfile
D = os.path.dirname(os.path.abspath(__file__)); S = os.path.abspath(os.path.join(D, '..', '..', 'signal-parts')); K = 4
R = lambda n: io.open(os.path.join(S, n), encoding='utf-8').read()
def lib(n):
    h = R(n); s = h[h.index('<script>') + 8:]; s = s[:s.index('const T2=')]
    s = re.sub(r"V\.push\(p\[0\],p\[1\],(GZ|0|-26),", 'V.push(p[0],p[1],-9000,', s).replace('g.clearColor(.893,.893,.912,1)', 'g.clearColor(1,1,1,1)').replace(',k=4,', f',k={K},')
    assert '-9000' in s and 'clearColor(1,1,1,1)' in s, n
    return s
cov = R('rfid2.html'); cov = cov[cov.index("const C=[];{const Z=0;"):cov.index("GZ=-1;const c=view(")]
JOBS = {
 'cutaway': ('rfid.html', [('cutaway', 620, 430, "view('cutaway',620,430,2.5,-246,24,[-2,-4,13],A,null)")],
   "Q.cutaway={tag:a([-9,-6,14.7]),reader:a([-17,-17,-8]),can:a([61,-4,66]),cable:a([13,-23.5,-26]),cork:a([-60,-26,-2.6]),rail:a([88,-8.25,4]),t0:a([0,-4,14.7]),r0:a([0,-4,-8]),shelf:a([-80,-26,-14]),car:a([-90,0,17])};Q.canName=canName(a,-61,7,51.5);"),
 'cable': ('rfid2.html', [('above', 480, 250, "view('above',480,250,.86,-246,30,[-48,20,38],scene(true),null)"), ('below', 480, 250, "view('below',480,250,.86,-246,30,[-48,20,38],scene(false),null)")],
   "Q.above={reader:a([X0-6,-10,-5]),cable:a([X0-40,41,-1]),hut:a([-120,30,60])};Q.below={reader:b([X0+12,-10,-5]),hole:b([X0+10,-32,-18]),cable:b([-40,-32,-29]),up:b([-150,-20,-29]),hut:b([-120,30,60])};"),
 'cover': ('rfid2.html', [('cover', 460, 420, "view('cover',460,420,5.6,-238,26,[0,0,17],C,null)")],
   "Q.cover={lid:a([22,6,35]),board:a([21.3,-19,17]),tray:a([23.5,-10,3]),slot:a([8,-22,3]),ant:a([18,10,18.7])};"),
 'mast': ('wiring.html', [('mast', 250, 540, "view('mast',250,540,3.75,68,9,[2,0,49],A,null)"), ('foot', 560, 400, "view('foot',560,400,9.2,66,20,[1,0,-1.6],A,null)")],
   "Q.mast={led:a([.6,-3,110.5]),wire:a([1.9,-2.5,76]),mast:a([-1.65,0,44]),foot:a([-8,0,10]),shelf:a([-18,0,-5]),cable:a([20,-5.7,-18])};Q.foot={res:b([3,-6.4,8.6]),plus:b([-3.5,0,8.6]),wires:b([.4,0,15.6]),tie:b([.5,-6.6,3.1]),shelf:b([14,0,-6.5]),cable:b([30,-6,-17.6]),foot:b([-9,0,10])};"),
}
P = os.path.join(D, 'signals_readers_points.json'); pts = json.load(io.open(P)) if os.path.exists(P) else {}
for j in sys.argv[1:] or JOBS:
    n, views, q = JOBS[j]
    s = lib(n) + (cov if j == 'cover' else '') + ';\nconst Q={};try{' + ''.join(f'const {v}={c};' for v, (_, _, _, c) in zip('ab', views)) + q + "document.querySelectorAll('canvas').forEach(c=>{const p=document.createElement('p');p.id='j_'+c.id;p.textContent=c.toDataURL('image/jpeg',.93);c.after(p)});const p=document.createElement('p');p.id='pts';p.textContent=JSON.stringify(Q);document.body.append(p);document.title='ok'}catch(e){document.title='ERR '+e.stack}"
    f = os.path.join(S, f'_sr_{j}.html'); io.open(f, 'w', encoding='utf-8').write('<!DOCTYPE html><meta charset="utf-8"><title>x</title><body>' + ''.join(f'<canvas id="{v[0]}"></canvas>' for v in views) + '<script>' + s + '</script></body>')
    d = subprocess.run([r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', '--headless=new', f'--user-data-dir={tempfile.gettempdir()}\\kitt-sr-{j}', '--virtual-time-budget=60000', '--dump-dom', 'file:///' + f.replace('\\', '/')], timeout=95, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL).stdout.decode('utf-8', 'replace'); os.remove(f)
    t = re.search('<title>(.*?)</title>', d, re.S)[1]; print(j, t[:600])
    if t != 'ok': continue
    import html
    for v in views:
        b = base64.b64decode(re.search(rf'id="j_{v[0]}">data:image/jpeg;base64,([^<]+)<', d)[1]); open(os.path.join(D, 'fig', f'sr-{v[0]}.jpg'), 'wb').write(b); print(' ', v[0], len(b) // 1024, 'KB')
    pts.update(json.loads(html.unescape(re.search(r'id="pts">(.*?)</p>', d, re.S)[1])))
    io.open(P, 'w').write(json.dumps(pts))
