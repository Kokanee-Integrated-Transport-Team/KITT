"""probe.py <page> <js file>: runs a small script in the page; the script sets window.OUT"""
import sys,io,subprocess,tempfile,shutil,re,html,os
D=os.path.dirname(os.path.abspath(__file__)).replace('\\','/')+'/'
h=io.open(D+sys.argv[1],encoding='utf-8',newline='').read(); js=io.open(sys.argv[2],encoding='utf-8').read(); i=h.index('<body')
t=tempfile.mkdtemp(prefix='kitt-pr-'); f=t+'/p.html'
io.open(f,'w',encoding='utf-8').write(h[:i]+"<script>window.requestAnimationFrame=()=>0;window.OUT=[];window.onerror=(m,u,l,c,e)=>{OUT.push('ERR '+m+' '+(e&&e.stack||'').slice(0,400))}</script>"+h[i:].replace('</body>','<script>try{'+js+"\n}catch(e){OUT.push('EXC '+e.stack.slice(0,600))};document.body.innerHTML='<pre id=R>'+JSON.stringify(OUT).replace(/&/g,'&amp;').replace(/</g,'&lt;')+'</pre>'</script></body>"))
o=subprocess.run(['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe','--headless=new','--user-data-dir='+t+'/u','--no-first-run','--disable-gpu','--virtual-time-budget=2000','--dump-dom','file:///'+f.replace('\\','/')],capture_output=True,timeout=90).stdout.decode('utf-8','replace')
m=re.search(r'<pre id="?R"?>(.*?)</pre>',o,re.S); import json
for x in json.loads(html.unescape(m.group(1))) if m else [o[-500:]]: print(x if isinstance(x,str) else json.dumps(x))
shutil.rmtree(t,ignore_errors=True)
