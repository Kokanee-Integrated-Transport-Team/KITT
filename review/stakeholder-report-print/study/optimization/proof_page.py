"""proof_page.py [browsers=6]: runs sim/proof_list.json on the real page in Edge with the layout study's harness (m3_page.js). Resumable."""
import io,json,os,re,html,subprocess,sys,tempfile,time,shutil,threading
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode=True; D=os.path.dirname(os.path.abspath(__file__)).replace('\\','/')+'/'; sys.path.insert(0,D); import build
EDGE='C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'; C=json.load(open(D+'sim/proof_list.json')); OUT=D+'sim/proof_page.jsonl'; js=io.open(D+'m3_page.js',encoding='utf-8').read(); H={s:build.logic(s,opp=False)[0] for s in ('','track')}
done={json.loads(l)['n'] for l in open(OUT)} if os.path.exists(OUT) else set(); tmp=tempfile.mkdtemp(prefix='kitt-proof-'); LK=threading.Lock()
def go(c):
    h=H[c['show']]; k=h.index('<body'); drv='<script>window.KITT_VAR=%s;window.T00=Date.now();window.LIMIT=1e9;window.JOBS=%s;window.PARS=%s;window.requestAnimationFrame=()=>0;</script>'%(json.dumps(c['var']),json.dumps(c['jobs']),json.dumps(c['pars']))
    f=tmp+'/p%d.html'%c['n']; io.open(f,'w',encoding='utf-8').write(h[:k]+drv+h[k:].replace('</body>','<script>'+js+'</script></body>')); t=time.time()
    p=subprocess.Popen([EDGE,'--headless=new','--user-data-dir='+tmp+'/u%d'%c['n'],'--no-first-run','--disable-gpu','--virtual-time-budget=2000','--dump-dom','file:///'+f.replace('\\','/')],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    try: o=p.communicate(timeout=400)[0].decode('utf-8','replace')
    except subprocess.TimeoutExpired: subprocess.run(['taskkill','/F','/T','/PID',str(p.pid)],capture_output=True); print('timed out',c['n'],flush=True); return
    m=re.search(r'<pre id="?R"?>(\[.*?\])</pre>',o,re.S)
    if not m: print('no result',c['n'],o[-200:],flush=True); return
    with LK: open(OUT,'a').write(json.dumps(dict(n=c['n'],sec=round(time.time()-t,1),r=json.loads(html.unescape(m.group(1)))))+'\n')
if __name__=='__main__':
    T=[c for c in C if c['n'] not in done]
    with ThreadPoolExecutor(int(sys.argv[1]) if len(sys.argv)>1 else 6) as ex: list(ex.map(go,T))
    shutil.rmtree(tmp,ignore_errors=True); print('done',sum(1 for _ in open(OUT)),'of',len(C),flush=True)
