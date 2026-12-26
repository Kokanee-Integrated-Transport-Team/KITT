"""one.py <set> <id> [js to put before h.js]: one run, prints result or error"""
import sys,io,json,re,html,subprocess,tempfile,shutil
sys.dont_write_bytecode=True
import lists
x=next(x for x in lists.jobs(sys.argv[1]) if x['j']['id']==sys.argv[2]); h=io.open(x['page'],encoding='utf-8',newline='').read()
if len(sys.argv)>3:
    for l in open(sys.argv[3],encoding='utf-8').read().split('\n====\n'):
        a,b=l.split('\n=>\n'); assert h.count(a)==1,(h.count(a),a[:80]); h=h.replace(a,b.rstrip('\n'))
js=io.open('h.js',encoding='utf-8').read(); cut=h.index('<body'); t=tempfile.mkdtemp(prefix='kitt-on-')
drv='<script>window.LOGX=[];window.KITT_VAR=%s;window.T00=Date.now();window.LIMIT=70000;window.JOBS=%s;window.WARM=%s;window.PARS=%s;window.requestAnimationFrame=()=>0;</script>'%(json.dumps(x['var']),json.dumps([x['j']]),json.dumps(x['warm']),json.dumps(x['par']))
f=t+'/p.html'; io.open(f,'w',encoding='utf-8').write(h[:cut]+drv+h[cut:].replace('</body>','<script>'+js.replace("JSON.stringify(out)","JSON.stringify([...out,...LOGX])")+'</script></body>'))
o=subprocess.run(['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe','--headless=new','--user-data-dir='+t+'/u','--no-first-run','--disable-gpu','--virtual-time-budget=2000','--dump-dom','file:///'+f.replace('\\','/')],capture_output=True,timeout=92).stdout.decode('utf-8','replace'); shutil.rmtree(t,ignore_errors=True)
for r in json.loads(html.unescape(re.search(r'<pre id="?R"?>(\[.*?\])</pre>',o,re.S).group(1))): print(json.dumps(r)[:3500])
