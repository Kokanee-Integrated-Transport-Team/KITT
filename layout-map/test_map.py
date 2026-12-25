"""Safety test for the layout map. Usage:  python test_map.py [index.html]
Runs the page's own train logic without drawing, in all three phases, with random beer orders: Phases 1 and 2 both ways round, Phase 3 twice with different orders (there each train has its own direction).
Must say for every line: red 0 (no train passed a red signal), touch 0 (no trains touched), left 0 (every beer delivered).
Needs Python 3.9 or newer and Microsoft Edge, Chrome or Chromium. Another browser: set the variable BROWSER to its program file."""
import concurrent.futures as cf, io, json, os, pathlib, re, shutil, subprocess, sys, tempfile
page = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).with_name('index.html')); h = page.read_text(encoding='utf-8'); cut = h.index('<body')
C = [os.environ.get('BROWSER'), r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', r'C:\Program Files\Microsoft\Edge\Application\msedge.exe', r'C:\Program Files\Google\Chrome\Application\chrome.exe',
     '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge', shutil.which('microsoft-edge'), shutil.which('google-chrome'), shutil.which('chromium')]
B = next((c for c in C if c and os.path.exists(c)), None) or sys.exit('No browser found: set the variable BROWSER to the program file of Edge or Chrome.')
JS = """<script>addEventListener('load',()=>{const o=document.createElement('pre');o.id='RES';try{const K=window.kittTest,$=i=>document.getElementById(i),r={red:0,touch:0,signals:0,ordered:0};K.setRun(false);if(PH>1)$('ph'+PH).click();if(WAY&&$('way')&&!$('way').hidden)$('way').click();K.setRun(false);
let seed=SD;const R=n=>{seed=(seed*1103515245+12345)%2147483648;return(seed>>8)%n},on=()=>K.trains.filter(t=>t.on);
const near=()=>{const p=on().map(t=>{const H=K.headAt(t),a=[];for(let d=1;d<t.L;d+=4)a.push(K.spot(t,H-d));return a});for(let a=0;a<p.length;a++)for(let b=0;b<a;b++)for(const u of p[a])for(const v of p[b])if(Math.hypot(u[0]-v[0],u[1]-v[1])<6)return 1;return 0};
const step=()=>{for(const t of on()){const e=t.path[t.path.length-1],g=K.sig.find(s=>s.s===e[0]&&s.f===e[1]),h0=t.h;K.step(t,34);if(g&&h0<=g.o&&(t.path[t.path.length-1][0]!==e[0]||t.h>g.o)){r.signals++;if(!g.v)r.red++}}};
const m0=K.state().made,open=()=>K.state().wait+K.state().jobs.filter(j=>j!==null).length;let i=0;for(;i<6000&&performance.now()<35000;i++){if(R(500)===0){$(PH===3&&R(2)?'or-d':'or-b').click();r.ordered++;K.setRun(false)}K.draw();step();if(i%40===0)r.touch+=near()}
let k=0;while(k<9000&&open()&&performance.now()<55000){K.draw();step();k++}r.delivered=K.state().made-m0;r.left=open();r.hours=+((i+k)*.68/3600).toFixed(2);o.textContent=JSON.stringify(r)}catch(e){o.textContent='ERROR '+e.stack}document.body.append(o)})</script>"""
def one(a):
    ph, way, sd = a; d = tempfile.mkdtemp(prefix='kitt-map-'); f = pathlib.Path(d, 'p.html')
    rnd = f'<script>Math.random=(a=>()=>{{a=a*16807%2147483647;return a/2147483647}})({sd * 7919 + 1})</script>'
    f.write_text(h[:cut] + rnd + h[cut:].replace('</body>', JS.replace('PH', str(ph)).replace('WAY', way).replace('SD', str(sd)) + '</body>'), encoding='utf-8')
    try: t = subprocess.run([B, '--headless=new', '--disable-gpu', '--no-first-run', '--user-data-dir=' + os.path.join(d, 'u'), '--dump-dom', f.as_uri()], timeout=110, capture_output=True).stdout.decode('utf-8', 'replace')
    except subprocess.TimeoutExpired: return a, 'TIMEOUT, run it again'
    finally: shutil.rmtree(d, ignore_errors=True)
    m = re.search(r'id="RES">(.*?)</pre>', t, re.S); return a, m[1] if m else 'NO RESULT: the page does not start'
bad = 0
with cf.ThreadPoolExecutor(3) as x:
    for (ph, way, sd), t in x.map(one, [(1, 'false', 1), (1, 'true', 1), (2, 'false', 1), (2, 'true', 1), (3, 'false', 1), (3, 'false', 2)]):
        ok = t.startswith('{') and (lambda r: not r['red'] and not r['touch'] and not r['left'])(json.loads(t)); bad += not ok
        print('ok ' if ok else 'BAD', f'Phase {ph}', 'other way round' if way == 'true' else f'orders {sd}       ', t, flush=True)
print('ALL GOOD' if not bad else f'{bad} BAD: do not put this version live'); sys.exit(bool(bad))
