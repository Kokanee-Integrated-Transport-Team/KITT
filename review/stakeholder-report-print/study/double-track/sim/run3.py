# run3.py (SIMULATE stage): run.py with the page's third beer train BEER-03 switched on (window.KITT_BEER3=1, Phase 3 only). Nothing else changed.
"""run.py <runlist.json> <results.jsonl> [processes=4] [seconds=85] [--page index.html] [--round coarse|fine|sample] [--par '{"flip":1,...}' planner settings, on top of those of the page] [--show blocks|track: a proposal of the final page built in] [--full]
Runs the jobs that have no result yet in headless Edge and appends them; stop and start it as often as you like, until it says "left: 0".
One call lasts at most 90 s; with --long it may last as long as [seconds] says and goes on until nothing is left.
The page is patched once by variants.py; every browser page runs jobs of one layout."""
import io,sys,os,json,re,html,subprocess,time,tempfile,shutil,threading,hashlib,random
from concurrent.futures import ThreadPoolExecutor
D=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,D)
import variants
EDGE='C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'

def expand(rl,rnd):
    """all jobs of a round, most useful first (all seeds 1, then seeds 2, ...)"""
    L={l['id']:l for l in rl['layouts']}; o=[]
    for c in rl['rounds'][rnd]['cells']:
        l=L[c['layout']]
        for m in c['mixes']:
            for s in c['seeds']:
                j={'id':'|'.join([c['layout'],str(c['phase']),c['load'],c['act'],c['to'],m,str(s)]),'phase':c['phase'],'load':c['load'],'act':c['act'],'to':c['to'],'seed':s}
                for k in ('cr','turn','burst','home'):
                    if c.get(k): j[k]=c[k]; j['id']+='|'+k+('='+str(c[k]) if k!='cr' else '')
                if c['phase']<3: j['way']=1 if m=='>' else -1
                else: j['dirs']=dict(zip(('b1','b2','fr','pa'),m))
                o.append((s,l,j,c.get('tier',1)))
    o.sort(key=lambda x:(x[0] if x[2]['phase']==3 else 0,x[3])); return [x[:3] for x in o]
c0=lambda s:s
def main():
    a=[x for x in sys.argv[1:] if not x.startswith('--')]; opt={x[2:]:sys.argv[i+1] for i,x in enumerate(sys.argv[:-1]) if x in('--page','--round','--limit','--par','--show')}
    for v in opt.values():
        if v in a: a.remove(v)
    T=time.time(); rl=json.load(open(a[0])); rl['par']=json.loads(opt['par']) if opt.get('par') else rl.get('par'); res=a[1]; par=int(a[2]) if len(a)>2 else 4; LIM=(float(a[3]) if '--long' in sys.argv else min(90,float(a[3]))) if len(a)>3 else 85; full='--full' in sys.argv
    page=opt.get('page',rl.get('page',D+'base_today.html')); src=io.open(page,encoding='utf-8',newline='').read(); md5=hashlib.md5((src+''.join(io.open(D+f,encoding='utf-8').read() for f in('variants.py','m3.js'))+(json.dumps(rl['par'],sort_keys=True) if rl['par'] else '')+(json.dumps([opt.get('show',rl.get('show') or ''),rl.get('warm')]) if opt.get('show') or rl.get('show') or rl.get('warm') else '')).encode()).hexdigest()[:8]; show=opt.get('show',rl.get('show') or ''); h=variants.patched(src,show); js=io.open(D+'m3.js',encoding='utf-8').read()
    m5=res+'.page'
    if os.path.exists(m5): assert open(m5).read()==md5,'these results belong to another version of the page, variants.py or m3.js: use a new results file'
    else: open(m5,'w').write(md5)
    while one_pass(rl,opt,res,par,LIM,T,h,js,full) and '--long' in sys.argv and time.time()-T<LIM-40: pass
def one_pass(rl,opt,res,par,LIM,T,h,js,full):
    done=set()
    if os.path.exists(res):
        for l in open(res,encoding='utf-8'):
            try: done.add(json.loads(l)['id'])
            except ValueError: pass
    todo=[x for x in expand(rl,opt.get('round','coarse')) if x[2]['id'] not in done]; n0=len(todo)
    # one page = jobs of one layout and one round of seeds; about 25 s of work
    size=int(rl.get('chunk',24)); G={}; pages=[]
    for s,l,j in todo: G.setdefault((s if j['phase']==3 and len(todo)>1500 else 0,l['id']),(l,[]))[1].append(j)
    for l,J in G.values():
        w=0; p=[]
        for j in sorted(J,key=lambda j:(j['phase'],j['load'],'n' in j['act'],'c' in j['act'],str(j.get('dirs')))):   # runs with the same proof of safe places together: it is worked out once per page
            p.append(j); w+=(4 if j.get('burst') or j.get('turn') else 1) if j['phase']==3 else 1/6
            if w>=size: pages.append((l,p)); p=[]; w=0
        if p: pages.append((l,p))
    tmp=tempfile.mkdtemp(prefix='kitt-ls-'); cut=h.index('<body'); LK=threading.Lock(); cnt=[0,0]; stop=[0]
    def go(x):
        l,J=x; left=LIM-(time.time()-T)
        if left<30 or stop[0]: return
        with LK: cnt[1]+=1; k=cnt[1]
        drv='<script>window.KITT_BEER3=1;window.KITT_VAR=%s;window.T00=Date.now();window.LIMIT=%d;window.JOBS=%s;%s%swindow.requestAnimationFrame=()=>0;</script>'%(json.dumps({'gone':l['gone'],'add':l['add'],**l.get('var',{})}),max(3,min(left-24,90 if '--long' in sys.argv else 45))*1000,json.dumps(J),'window.FULL=1;window.CTLOG=[];' if full else '','window.WARM=%s;'%json.dumps(rl['warm']) if rl.get('warm') else '')
        if rl.get('par'): drv=drv.replace('</script>','window.PARS=%s;</script>'%json.dumps(rl['par']))
        f=tmp+'/p%d.html'%k; pd=tmp+'/u%d'%k; io.open(f,'w',encoding='utf-8').write(h[:cut]+drv+h[cut:].replace('</body>','<script>'+js+'</script></body>'))
        p=subprocess.Popen([EDGE,'--headless=new','--user-data-dir='+pd,'--no-first-run','--disable-gpu','--virtual-time-budget=2000','--dump-dom','file:///'+f.replace('\\','/')],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
        try: o=p.communicate(timeout=max(4,LIM-6-(time.time()-T)))[0].decode('utf-8','replace')
        except subprocess.TimeoutExpired: subprocess.run(['taskkill','/F','/T','/PID',str(p.pid)],capture_output=True); o=''
        shutil.rmtree(pd,ignore_errors=True)
        try: os.remove(f)
        except OSError: pass
        m=re.search(r'<pre id="?R"?>(\[.*?\])</pre>',o,re.S)
        if not m: print('no result:',l['id'],J[0]['id'],o[-200:] if o else '(time)'); return
        with LK,open(res,'a',encoding='utf-8') as g:
            for q in json.loads(html.unescape(m.group(1))):
                if 'exc' in q: print('EXC',q['id'],q['exc'][:500])
                g.write(json.dumps(q)+'\n'); cnt[0]+=1
    with ThreadPoolExecutor(par) as ex: list(ex.map(go,pages))
    shutil.rmtree(tmp,ignore_errors=True); print('ran %d, left: %d, %.0f s'%(cnt[0],n0-cnt[0],time.time()-T),flush=True); return n0-cnt[0] if cnt[0] else 0
if __name__=='__main__': main()
