"""pagecheck.py <variant JSON> [png]: build one variant page with variants.py, open it in headless Edge, report script errors,
the planner graph of standing places (LK) and the turnout stretches of the double track model; optional screenshot of the map.
Example: python pagecheck.py "{\"gone\":[\"CR\",\"NL\",\"WB\"],\"add\":[\"TB\",\"DT\"],\"phase\":3,\"unload\":[\"b\",\"d\"]}" dt.png"""
import io, os, sys, json, re, html, subprocess, tempfile, shutil
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import variants
EDGE = 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'
var = json.loads(sys.argv[1]); png = sys.argv[2] if len(sys.argv) > 2 else ''
h = io.open(os.path.join(D, 'base_today.html'), encoding='utf-8', newline='').read()
q = variants.variant(h, var)
err = "<script>window.ERRS=[];addEventListener('error',e=>ERRS.push(String(e.message)+' @'+e.lineno))</script>"
probe = ("<script>addEventListener('load',()=>setTimeout(()=>{let o={errs:ERRS};try{const K=kittTest,L=K.LK();o.LK=L;o.S2=K.ends.S2;o.E1=K.ends.E1;o.CM=K.ends.CM;o.S1=K.ends.S1;"
         "o.gone=K.GONE;o.turnsN2=K.turns('N2',false).map(m=>m.b+':'+m.g.map(e=>e[0]).join('/'));o.turnsS2=K.turns('S2',false).map(m=>m.b+':'+m.g.map(e=>e[0]).join('/'))}catch(e){o.exc=String(e)}"
         "const p=document.createElement('pre');p.id='R';p.textContent=JSON.stringify(o);document.body.append(p)},800))</script>")
i = q.index('<script>'); q = q[:i] + err + q[i:]; q = q.replace('</body>', probe + '</body>')
tmp = tempfile.mkdtemp(prefix='kitt-dt-'); f = os.path.join(tmp, 'p.html'); io.open(f, 'w', encoding='utf-8').write(q)
o = subprocess.run([EDGE, '--headless=new', '--user-data-dir=' + tmp + '/u', '--no-first-run', '--disable-gpu', '--virtual-time-budget=3000', '--dump-dom', 'file:///' + f.replace('\\', '/')], capture_output=True, timeout=90).stdout.decode('utf-8', 'replace')
m = re.search(r'<pre id="R">(.*?)</pre>', o, re.S); R = json.loads(html.unescape(m.group(1))) if m else {'no result': o[-300:]}
print(json.dumps(R, indent=None)[:4000])
if png:
    subprocess.run([EDGE, '--headless=new', '--user-data-dir=' + tmp + '/v', '--no-first-run', '--disable-gpu', '--virtual-time-budget=3000', '--window-size=1500,1100', '--screenshot=' + os.path.abspath(png), 'file:///' + f.replace('\\', '/')], capture_output=True, timeout=90)
shutil.rmtree(tmp, ignore_errors=True)
