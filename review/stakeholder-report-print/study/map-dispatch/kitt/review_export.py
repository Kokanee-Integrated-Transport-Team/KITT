"""Records inputs of the page's planner in headless Edge, plans them again with a fresh core on the rounded track, writes the test data of KITT."""
import io,json,os,re,html,subprocess,shutil,sys
from concurrent.futures import ThreadPoolExecutor
D='C:/Users/Matthew/Ron/out-2026-12-24/map-dispatch/'; OUT=sys.argv[1]
EDGE='C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'
h=io.open(D+'index.html',encoding='utf-8').read(); js=io.open(D+'m2.js',encoding='utf-8').read()
h=h.replace('window.kittTest={','window.kittTest={toGo,UX,LX,SA,AV,NV,PL,',1)
if 'goalOf,halt' not in h: h=h.replace('window.kittTest={','window.kittTest={ahead,free,room:t=>room(t),want:()=>want,clear,mark,first1,goalOf,halt,idle,',1)
assert h.count('I.far=(i,P,D)=>')==1
h=h.replace('I.far=(i,P,D)=>','I.farOf={i:g,s:z};I.far=(i,P,D)=>')
hook="""<script>{const o=KittDispatch.core,r6=(k,v)=>typeof v==='number'&&!Number.isInteger(v)?+v.toFixed(4):v;window.REC=[];window.TRK={};window.EVERY=%d;window.CNT=0;window.LASTK='';
KittDispatch.core=K=>{const t=JSON.parse(JSON.stringify(K,r6)),key=K.stand.join();window.TRK[key]=t;const C=o(K);return{...C,plan:I=>{const R=C.plan(I);if(window.EVERY&&++window.CNT%%window.EVERY===0){const J=JSON.parse(JSON.stringify(I,r6));const Q=o(t).plan({...J,safe:I.safe,...(I.far?{far:I.far}:{})});window.REC.push({stand:key,input:J,plan:Q&&JSON.parse(JSON.stringify({seq:Q.seq.map(m=>({train:m.i,to:m.to,forward:m.d,way:m.g,start:m.start,end:m.end,wait:m.wait,by:m.by})),cost:Q.cost,arrive:Q.arrive,done:Q.done.map(x=>x===undefined?null:x),left:Q.left},r6))})}return R}}}}</script><script>"""
i=h.index('<script>\n{') if '<script>\n{' in h else h.index('<script>\r\n{')
tmp=os.path.join(os.environ['TEMP'],'kitt-exp9'); os.makedirs(tmp,exist_ok=True)
js=js.replace("JSON.stringify(out)","JSON.stringify({track:window.TRK,cases:window.REC,extra:{lines:{avoid:K.AV,never:K.NV},SA:K.SA,UX:{b:K.UX('b'),c:K.UX('c'),n:K.UX('n'),d:K.UX('d')},CR:K.len.CR/2,trains:K.trains.map(t=>[t.id,t.nm,t.L,t.loop])},out:out.map(o=>o.exc||o.dead||'ok')})")
CASES=[('all><',dict(act=['b','c','d','n','a2'],dirs=dict(b1='>',b2='<',fr='>',pa='<'),orders=4,to=['b','c','d','n'],every=200)),
('bd>>',dict(act=['b','d'],dirs=dict(b1='>',b2='>',fr='>',pa='>'),orders=3,to=['b','d'],every=300)),
('bd<<',dict(act=['b','d'],dirs=dict(b1='<',b2='<',fr='<',pa='<'),orders=3,to=['b','d'],every=300)),
('bcdn-mix',dict(act=['b','c','d','n'],dirs=dict(b1='<',b2='>',fr='<',pa='>'),orders=3,to=['b','c','d','n'],every=250)),
('turn',dict(act=['b','d'],dirs=dict(b1='>',b2='>',fr='>',pa='<'),orders=2,to=['d'],every=500,turn=['b2'],during=1)),
('fixed',dict(act=['b','d'],dirs=dict(b1='>',b2='<',fr='>',pa='<'),orders=2,to=['b','d'],every=500,mode='fixed'))]
def one(c):
    n,C=c; C=dict(C,id=n,beers=2,seeds=[9],warm=[60,60],cap=1500)
    k=re.sub(r'\W','_',n)+str(CASES.index(c))
    drv="<script>window.KITT_BEER3=false;window.T00=Date.now();window.LIMIT=70000;window.CASE=%s;window.SEEDS=[9];Math.random=(a=>()=>{a=a*16807%%2147483647;return a/2147483647})(7919);</script>"%json.dumps(C)
    p=h[:i]+hook%17+h[i+8:]; b=p.index('<body'); f=os.path.join(tmp,k+'.html'); io.open(f,'w',encoding='utf-8').write(p[:b]+drv+p[b:].replace('</body>','<script>'+js+'</script></body>'))
    pd=os.path.join(tmp,'p_'+k); q=subprocess.Popen([EDGE,'--headless=new','--user-data-dir='+pd,'--no-first-run','--disable-gpu','--virtual-time-budget=2000','--dump-dom','file:///'+f.replace('\\','/')],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    try:o=q.communicate(timeout=90)[0].decode('utf-8','replace')
    except subprocess.TimeoutExpired: subprocess.run(['taskkill','/F','/T','/PID',str(q.pid)],capture_output=True); o=''
    shutil.rmtree(pd,ignore_errors=True); m=re.search(r'<pre id="?R"?>(.*?)</pre>',o,re.S)
    if not m: print(n,'NO RESULT',o[-300:]); return n,None
    r=json.loads(html.unescape(m.group(1))); print(n,len(r['cases']),r['out'],sum(1 for x in r['cases'] if x['plan'] is None)); return n,r
with ThreadPoolExecutor(6) as ex: R=dict(ex.map(one,CASES))
json.dump(R,open(OUT,'w'))
