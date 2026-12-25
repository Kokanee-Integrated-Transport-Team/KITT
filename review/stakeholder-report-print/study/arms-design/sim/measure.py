"""measure.py <cases.json> <results.jsonl> [parallel] [seconds]: runs pending cases in headless Edge, resumes where it stopped.
A case: {"id", "beers":2|3, "dirs":{"b1":">",...}, "act":["b","d"], "orders":1|4, "to":["b","d"], "seeds":[...]}"""
import io,sys,os,json,re,html,subprocess,time,tempfile,shutil
from concurrent.futures import ThreadPoolExecutor
D='C:/Users/Matthew/Ron/out-2026-12-24/arms-design/sim/'; PAGE=os.environ.get('PAGE',D+'index.html')
EDGE='C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'
cases=json.load(open(sys.argv[1])); res=sys.argv[2]; par=int(sys.argv[3]) if len(sys.argv)>3 else 14; T=time.time(); LIM=float(sys.argv[4]) if len(sys.argv)>4 else 88
done={}
if os.path.exists(res):
    for l in open(res,encoding='utf-8'):
        r=json.loads(l); done.setdefault(r['case'],set()).add(r['seed'])
h=io.open(PAGE,encoding='utf-8').read(); js=io.open(D+os.environ.get('M','m4.js'),encoding='utf-8').read()
if 'goalOf,halt' not in h: h=h.replace('window.kittTest={','window.kittTest={ahead,free,room:t=>room(t),want:()=>want,clear,mark,first1,goalOf,halt,idle,')
h=h.replace('window.kittTest={','window.kittTest={value,setup,',1) if 'const canFlip' in h else h
i=h.index('<body')
tmp=os.path.join(os.environ['TEMP'],'kitt-arms'); os.makedirs(tmp,exist_ok=True)
def one(c,seeds,budget):
    n=c['id'].replace('<','c').replace('>','w'); n=re.sub(r'\W','_',n)+'_%d_%d'%(seeds[0],os.getpid())
    drv="<script>window.KITT_BEER3=%s;window.KITT_SHOW='%s';window.KITT_DW=%s;window.T00=Date.now();window.LIMIT=%d;window.CASE=%s;window.SEEDS=%s;window.VARS=%s;Math.random=(a=>()=>{a=a*16807%%2147483647;return a/2147483647})(7919);</script>"%('true' if c['beers']==3 else 'false',c.get('show',''),json.dumps(c.get('dw')),budget*1000,json.dumps({k:v for k,v in c.items() if k!='vars'}),json.dumps(seeds),json.dumps(c['vars']))
    f=os.path.join(tmp,n+'.html'); io.open(f,'w',encoding='utf-8').write(h[:i]+drv+h[i:].replace('</body>','<script>'+js+'</script></body>'))
    pd=os.path.join(tmp,'p_'+n)
    p=subprocess.Popen([EDGE,'--headless=new','--user-data-dir='+pd,'--no-first-run','--disable-gpu','--virtual-time-budget=2000','--dump-dom','file:///'+f.replace('\\','/')],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    try: o=p.communicate(timeout=max(5,LIM+4-(time.time()-T)))[0].decode('utf-8','replace')
    except subprocess.TimeoutExpired:
        subprocess.run(['taskkill','/F','/T','/PID',str(p.pid)],capture_output=True); o=''
    shutil.rmtree(pd,ignore_errors=True)
    m=re.search(r'<pre id="?R"?>(\[.*?\])</pre>',o,re.S)
    if os.environ.get("KEEP"): print(f); return None
    try: os.remove(f)
    except OSError: pass
    return json.loads(html.unescape(m.group(1))) if m else None
import threading; LK=threading.Lock()
grp={}
for c in cases:
    m=[s for s in c['seeds'] if s not in done.get(c['id'],())]
    if m: grp.setdefault(json.dumps({k:v for k,v in c.items() if k not in('id','par','seeds')},sort_keys=True),[]).append((c,m))
todo=[]
for g in grp.values():
    al=sorted({s for _,m in g for s in m})
    k=max(1,int(os.environ.get('CHUNK','24'))//len(g))
    for z in range(0,len(al),k):
        b=al[z:z+k]; todo.append((dict(g[0][0],vars=[{'id':c['id'],'par':c.get('par') or {},'seeds':[s for s in m if s in b]} for c,m in g]),b))
todo.sort(key=lambda x:x[1][0])
def go(x):
    c,s=x; left=LIM-(time.time()-T)-8
    if left<12: return
    r=one(c,s,left-6)
    if r is None: print('NO RESULT',c['id'],s); return
    with LK, open(res,'a',encoding='utf-8') as f:
        for q in r:
            if q.get('cut'): continue
            if 'exc' in q: print('EXC',c['id'],q['exc'][:400]); continue
            f.write(json.dumps(q)+'\n')
with ThreadPoolExecutor(par) as ex: list(ex.map(go,todo))
have={}
for l in open(res,encoding='utf-8') if os.path.exists(res) else []:
    r=json.loads(l); have.setdefault(r['case'],set()).add(r['seed'])
print('left:',sum(len([s for s in c['seeds'] if s not in have.get(c['id'],())]) for c in cases),'runs of',sum(len(c['seeds']) for c in cases),'in %.0f s'%(time.time()-T))
