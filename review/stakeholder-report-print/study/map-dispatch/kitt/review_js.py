import json,sys,subprocess,os,re,html,itertools,shutil
sys.path.insert(0,'C:/Users/Matthew/Ron/KITT-dispatcher')
from services.pi_services import traffic_planner as tp
R=json.load(open('review_raw.json')); r=R['turn']; c=r['cases'][0]; t=r['track'][c['stand']]
raw=dict(t); raw['short_only']={'N2':30}; mv=tp.Movements(tp.Track.from_dict(raw)); I=tp.SearchInput.from_dict(c['input'])
L=[x.length for x in I.runners]; d0=tuple(x.fixed[-1][1] for x in I.runners); d1=(d0[0],not d0[1])+d0[2:]
J=lambda d:','.join('true' if x else 'false' for x in d)
S={J(d):[','.join(p) for p in mv.states(L,d)] for d in (d0,d1)}
F={','.join(k):v for k,v in mv.to_go(L,d0,*I.first).items()}
js=open('../core.js',encoding='utf-8').read()
drv="""<pre id=R></pre><script>const t=%s,c=%s,S=%s,F=%s,g=%d,D0=%s;const C=KittDispatch.core(t);const Q=C.plan({...c,safe:D=>new Set(S[D.join()]||[]),far:(i,P,D)=>i===g&&D.join()===D0?Math.min(30,F[P.join()]===undefined?30:F[P.join()]):0});document.getElementById('R').textContent=JSON.stringify([Q.cost,Q.seq.map(m=>[m.i,m.to,m.d])])</script>"""%(json.dumps(t),json.dumps(c['input']),json.dumps(S),json.dumps(F),I.first[0],json.dumps(J(d0)))
p=os.path.join(os.environ['TEMP'],'kitt-rj'); os.makedirs(p,exist_ok=True); f=p+'/a.html'; open(f,'w',encoding='utf-8').write('<body><script>'+js+'</script>'+drv)
o=subprocess.run(['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe','--headless=new','--user-data-dir='+p+'/pd','--no-first-run','--disable-gpu','--virtual-time-budget=2000','--dump-dom','file:///'+f.replace('\\','/')],capture_output=True,timeout=60).stdout.decode('utf-8','replace')
m=re.search(r'<pre id="?R"?>(.*?)</pre>',o,re.S); print(html.unescape(m.group(1)) if m else o[-400:]); print('page said',c['plan']['cost'], 'dirs',d0, 'states',{k:len(v) for k,v in S.items()})
end=[]; q=tp.Search(mv).plan(I); print('python',q.cost)
