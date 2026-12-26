"""trace.py <set> <id> [every s]: runs one job alone and prints where the trains are after the order"""
import sys,io,json,re,html,subprocess,tempfile,shutil,os
sys.dont_write_bytecode=True
import lists
x=next(x for x in lists.jobs(sys.argv[1]) if x['j']['id']==sys.argv[2]); every=float(sys.argv[3]) if len(sys.argv)>3 else 10
h=io.open(x['page'],encoding='utf-8',newline='').read(); js=io.open('h.js',encoding='utf-8').read(); cut=h.index('<body'); t=tempfile.mkdtemp(prefix='kitt-tr-')
drv='<script>window.TRACEP='+('1' if len(sys.argv)>4 else '0')+';window.TRACE=%g;window.KITT_VAR=%s;window.T00=Date.now();window.LIMIT=60000;window.JOBS=%s;window.WARM=%s;window.PARS=%s;window.requestAnimationFrame=()=>0;</script>'%(every,json.dumps(x['var']),json.dumps([x['j']]),json.dumps(x['warm']),json.dumps(x['par']))
f=t+'/p.html'; io.open(f,'w',encoding='utf-8').write(h[:cut]+drv+h[cut:].replace('</body>','<script>'+js+'</script></body>'))
o=subprocess.run(['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe','--headless=new','--user-data-dir='+t+'/u','--no-first-run','--disable-gpu','--virtual-time-budget=2000','--dump-dom','file:///'+f.replace('\\','/')],capture_output=True,timeout=90).stdout.decode('utf-8','replace'); shutil.rmtree(t,ignore_errors=True)
r=json.loads(html.unescape(re.search(r'<pre id="?R"?>(\[.*?\])</pre>',o,re.S).group(1)))[0]
for l in r.pop('tr',[]): print(l)
print(json.dumps(r.get('b') or r.get('bb') or r)[:1500])
