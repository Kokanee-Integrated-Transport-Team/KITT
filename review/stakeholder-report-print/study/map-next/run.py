"""run.py <set> [browsers=6] [seconds=88] [--first n]: runs what is missing of the set (lists.py), appends to r_<set>.jsonl; stop and start as often as you like"""
import io,sys,os,json,re,html,subprocess,time,tempfile,shutil,threading,hashlib
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode=True
D=os.path.dirname(os.path.abspath(__file__)).replace('\\','/')+'/'; sys.path.insert(0,D); import lists
EDGE='C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'
opt={x[2:]:sys.argv[i+1] for i,x in enumerate(sys.argv[:-1]) if x.startswith('--')}; a=[x for i,x in enumerate(sys.argv[1:]) if not x.startswith('--') and not sys.argv[i].startswith('--')]
kind=a[0]; par=int(a[1]) if len(a)>1 else 6; LIM=float(a[2]) if len(a)>2 else 88; T=time.time(); res=D+'r_%s.jsonl'%kind
js=io.open(D+'h.js',encoding='utf-8').read(); PG={}
def page(p):
    if p not in PG: PG[p]=io.open(D+p,encoding='utf-8',newline='').read()
    return PG[p]
LK=threading.Lock(); tmp=tempfile.mkdtemp(prefix='kitt-next-'); cnt=[0]
def one():
    done=set()
    if os.path.exists(res):
        for l in open(res,encoding='utf-8'):
            try: done.add(json.loads(l)['id'])
            except ValueError: pass
    A=lists.jobs(kind); J=[x for x in A if x['j']['id'] not in done and x['s']<int(opt.get('first',999))]; n0=len(J); G={}
    for x in J: G.setdefault((x['s']//4,x['j']['phase'],x['page'],json.dumps(x['var'])+json.dumps(x['par'])),[]).append(x)
    P=[]
    for L in G.values():
        z=max(1,L[0].get('size',16)); L.sort(key=lambda x:x['j']['id'].split('|')[2]); P+=[L[i:i+z] for i in range(0,len(L),z)]
    P.sort(key=lambda L:L[0]['s']//4); c0=cnt[0]
    def go(L):
        left=LIM-(time.time()-T)
        if left<22: return
        with LK: go.k+=1; k=go.k
        x=L[0]; h=page(x['page']); cut=h.index('<body')
        drv='<script>window.KITT_VAR=%s;window.T00=Date.now();window.LIMIT=%d;window.JOBS=%s;window.WARM=%s;window.PARS=%s;window.requestAnimationFrame=()=>0;</script>'%(json.dumps(x['var']),max(3,min(left-20,60))*1000,json.dumps([y['j'] for y in L]),json.dumps(x.get('warm',[1500,1800])),json.dumps(x['par']))
        f=tmp+'/p%d.html'%k; pd=tmp+'/u%d'%k; io.open(f,'w',encoding='utf-8').write(h[:cut]+drv+h[cut:].replace('</body>','<script>'+js+'</script></body>'))
        p=subprocess.Popen([EDGE,'--headless=new','--user-data-dir='+pd,'--no-first-run','--disable-gpu','--virtual-time-budget=2000','--dump-dom','file:///'+f.replace('\\','/')],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
        try: o=p.communicate(timeout=max(4,LIM-2-(time.time()-T)))[0].decode('utf-8','replace')
        except subprocess.TimeoutExpired: subprocess.run(['taskkill','/F','/T','/PID',str(p.pid)],capture_output=True); o=''
        shutil.rmtree(pd,ignore_errors=True); os.remove(f)
        m=re.search(r'<pre id="?R"?>(\[.*?\])</pre>',o,re.S)
        if not m: print('no result:',L[0]['j']['id'],o[-150:] if o else '(time)',flush=True); return
        with LK,open(res,'a',encoding='utf-8') as g:
            for q in json.loads(html.unescape(m.group(1))):
                if 'exc' in q: print('EXC',q['id'],q['exc'][:500],flush=True); continue
                g.write(json.dumps(q)+'\n'); cnt[0]+=1
    go.k=0
    with ThreadPoolExecutor(par) as ex: list(ex.map(go,P))
    print(kind,'ran',cnt[0]-c0,'left',n0-(cnt[0]-c0),'%.0f s'%(time.time()-T),flush=True); return n0-(cnt[0]-c0) if cnt[0]>c0 else 0
while one() and LIM-(time.time()-T)>35: pass
shutil.rmtree(tmp,ignore_errors=True)
