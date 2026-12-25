"""x_run.py <script.js> <seed from> <seed to> [page] [json options]: run a test script in headless Edge, one page per seed, in parallel"""
import io,sys,os,json,re,html,subprocess,time,shutil
from concurrent.futures import ThreadPoolExecutor
D='C:/Users/Matthew/Ron/out-2026-12-24/map-next/check/';EDGE='C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe';T=time.time()
js=io.open(D+sys.argv[1],encoding='utf-8').read();a,b=int(sys.argv[2]),int(sys.argv[3]);pg=sys.argv[4] if len(sys.argv)>4 else '../index.html';opt=sys.argv[5] if len(sys.argv)>5 else '{}';lim=int(os.environ.get('LIM','60'));out=os.environ.get('OUT')
h=io.open(D+pg,encoding='utf-8').read()
if 'phase:()=>phase' not in h: h=h.replace('window.kittTest={','window.kittTest={nxt,ahead,free,room:t=>room(t),want:()=>want,clear,mark,first1,goalOf,halt,idle,phase:()=>phase,')
h=h.replace('window.kittTest={','window.kittTest={value,setup,safeSet,',1) if 'const canFlip' in h else h
i=h.index('<body');tmp=os.environ['TEMP']+'/kitt-nxx';os.makedirs(tmp,exist_ok=True)
def one(s):
    n='%d_%d'%(os.getpid(),s);f=tmp+'/'+n+'.html';pd=tmp+'/p'+n
    drv=("<script>window.requestAnimationFrame=f=>{window._raf=f};</script>" if json.loads(opt).get('raf') else '')+'<script>window.KITT_SHOW="'+json.loads(opt).get('show','')+'";window.KITT_BLK='+json.dumps(json.loads(opt).get('blk'))+';window.T00=Date.now();window.LIMIT=%d;Math.random=(a=>()=>{a=a*16807%%2147483647;return a/2147483647})(%d);</script>'%(lim*1000,s*7919+1)
    io.open(f,'w',encoding='utf-8').write(h[:i]+drv+h[i:].replace('</body>','<script>(()=>{const K=window.kittTest,SEED=%d,OPT=%s;let o;try{o=(()=>{%s\n})()}catch(e){o={seed:SEED,exc:e.stack}}document.body.innerHTML="<pre id=R>"+JSON.stringify(o).replace(/&/g,"&amp;").replace(/</g,"&lt;")+"</pre>"})()</script></body>'%(s,opt,js)))
    p=subprocess.Popen([EDGE,'--headless=new','--user-data-dir='+pd,'--no-first-run','--disable-gpu','--virtual-time-budget=2000','--dump-dom','file:///'+f.replace('\\','/')],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    try: o=p.communicate(timeout=lim+25)[0].decode('utf-8','replace')
    except subprocess.TimeoutExpired: subprocess.run(['taskkill','/F','/T','/PID',str(p.pid)],capture_output=True);o=''
    shutil.rmtree(pd,ignore_errors=True);m=re.search(r'<pre id="?R"?>(.*?)</pre>',o,re.S)
    try: os.remove(f)
    except OSError: pass
    return s,json.loads(html.unescape(m.group(1))) if m else None
if __name__=='__main__':
    R=[]
    with ThreadPoolExecutor(5) as ex:
        for s,r in ex.map(one,range(a,b+1)):
            if r is None: print(s,'NO RESULT');continue
            R.append(r)
            if out: io.open(D+out,'a',encoding='utf-8').write(json.dumps(r)+'\n')
            if 'red' in r:
                bad=r['red'] or r['touch'] or r['thrown'] or r['own'] or r['dead'] or r['starve'] or r['stuckBeer'] or r.get('err') or r['late']
                print(s,'sim',r['sim'],'acts',r['acts'],'beers',r['beers'],'red',r['red'],'touch',r['touch'],'thrown',r['thrown'],'own',r['own'],'time',r['time'],'maxms',round(r['maxms']),'late',len(r['late']),'starve',r['starve'],'dead',bool(r['dead']),'und',bool(r['stuckBeer']),r.get('err',''),'SAID '+str(r['said'][:2]) if r.get('said') else '')
                if bad and '-v' in sys.argv:
                    for l in r['log'][:3]: print('    ',l[:900])
            else: print(s,json.dumps(r)[:int(os.environ.get('CUT','1500'))])
    print('%.0f s'%(time.time()-T))
