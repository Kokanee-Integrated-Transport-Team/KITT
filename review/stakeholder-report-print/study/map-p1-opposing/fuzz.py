"""python fuzz.py <seeds a-b> [page] [show]: random buttons with opposing trains; then 40 quiet minutes in which everything must be delivered and the freight train must run"""
import io,json,re,sys,subprocess,tempfile,shutil,concurrent.futures as cf
from test import D,E
JS=r"""<script>addEventListener('load',()=>{const o=document.createElement('pre');o.id='RES';const log=[];try{const S0=SEED,$=i=>document.getElementById(i);let K=window.kittTest;let seed=S0*104729+7;const R=n=>{seed=(seed*16807)%2147483647;return seed%n};const click=i=>{const e=typeof i==='string'?$(i):i;if(e&&!e.disabled&&e.getClientRects().length){e.click();return 1}return 0};
const r={seed:S0,red:0,touch:0,out:0,opp:0,acts:0},pts=t=>{const H=K.headAt(t),a=[];for(let d=1;d<t.L;d+=4)a.push(K.spot(t,H-d));return a};
const near=()=>{const T=K.trains.filter(t=>t.on),P=T.map(pts);for(let a=0;a<P.length;a++)for(let b=0;b<a;b++)for(const u of P[a])for(const v of P[b])if(Math.hypot(u[0]-v[0],u[1]-v[1])<6)return T[a].id+T[b].id;return 0};
const run=n=>{for(let i=0;i<n;i++){for(const t of [...K.trains].sort(K.first1))if(t.on){const e=t.path[t.path.length-1],g=K.sig.find(s=>s.s===e[0]&&s.f===e[1]);let v=9;if(g&&t.h<=g.o&&g.o-t.h<12)v=K.clear(g)[0];const h0=t.h,c=t.crOn;K.go(t,17);if(g&&v===0&&!c&&!t.crOn&&(t.path[t.path.length-1]!==e||t.h>g.o)){if(K.opp())r.red++;else r.red0=(r.red0||0)+1;log.push('RED '+t.id+e+' ph'+K.phase())}}
 if(i%5===0){const q=near();if(q){if(K.opp())r.touch++;else r.touch0=(r.touch0||0)+1;if(r.touch<4)log.push('TOUCH '+q+' ph'+K.phase()+' opp'+K.opp()+' '+K.trains.filter(t=>t.on).map(t=>t.id+t.path.map(e=>e[0]+(e[1]?'>':'<')).join('/')+(t.h|0)))}
  if(K.opp()){r.opp++;const b=K.trains[0];if(b.on&&!b.path.every(e=>/^W[TXE]$/.test(e[0]))){r.out++;if(r.out<3)log.push('OUT '+b.path.map(e=>e[0]))}}}}};
K.setRun(false);if('SHOW'){window.kittShow('SHOW');K=window.kittTest;K.setRun(false)}click('opp');
const names=['or-b','or-b','or-b','or-b','way','opp','opp','m-wait','m-free','m-del','t-b1','t-fr','ph1','ph2','ph3','p-b1','p-fr','[data-r=cr]','[data-r=w]','cancel','dm-a','dm-f'];
for(let k=0;k<45;k++){let a=names[R(names.length)];if(/^ph[23]/.test(a)&&R(3))a='or-b';if(K.phase()!==1&&R(2))a='ph1';if(K.phase()===1&&!K.opp()&&R(3)===0)a='opp';let e=a==='cancel'?document.querySelector('[data-x]'):a[0]==='['?document.querySelector(a):$(a);const d=click(e);K.setRun(false);r.acts+=d;log.push(a+(d?'':'-'));run(20+R(500))}
if(K.phase()!==1)click('ph1');K.setRun(false);for(const t of [K.trains[0],K.trains[2]])for(let k=0;k<20&&!t.on;k++){click('t-'+t.id);run(60)}if(!K.opp())click('opp');K.setRun(false);log.push('END');run(300);click('or-b');K.setRun(false);const f=K.trains[2],run0=f.run||0;let k=0;while(k<40&&(K.state().wait||K.state().jobs.some(x=>x!==null))){run(180);k++}r.min=k;r.left=K.state().wait+K.state().jobs.filter(x=>x!==null).length;const r1=f.run||0;run(3500);r.laps=+(((f.run||0)-r1)/480).toFixed(1);r.on=K.trains.filter(t=>t.on).map(t=>t.id+(t.pkd?'p':'')).join();r.bad=r.red||r.touch||r.out||r.left||r.laps<2||r.on!=='b1p,fr'?1:0;if(r.bad)r.log=log.slice(-60).join(' ; ')}catch(e){o.textContent='ERR '+e.stack+log.join(' ; ')}o.textContent=o.textContent||'';if(!o.textContent)o.textContent=JSON.stringify(window.__r||{});document.body.append(o)})</script>""".replace("const r={seed","const r=window.__r={seed")
def one(a):
    h,s,show=a; i=h.index('<body'); d=tempfile.mkdtemp(); f=d+'/p.html'
    io.open(f,'w',encoding='utf-8').write(h[:i]+'<script>window.requestAnimationFrame=()=>0;Math.random=(a=>()=>{a=a*16807%%2147483647;return a/2147483647})(%d)</script>'%(s*7919+1)+h[i:].replace('</body>',JS.replace('SEED',str(s)).replace('SHOW',show)+'</body>'))
    p=subprocess.Popen([E,'--headless=new','--disable-gpu','--no-first-run','--user-data-dir='+d+'/u','--dump-dom','file:///'+f],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    try: t=p.communicate(timeout=60)[0].decode('utf-8','replace')
    except subprocess.TimeoutExpired: subprocess.run(['taskkill','/F','/T','/PID',str(p.pid)],capture_output=True); t=''
    shutil.rmtree(d,ignore_errors=True); m=re.search(r'id="RES">(.*?)</pre>',t,re.S); return s,m[1] if m else 'none'
if __name__=='__main__':
    x,y=map(int,sys.argv[1].split('-')); pg=sys.argv[2] if len(sys.argv)>2 else D+'index.html'; show=sys.argv[3] if len(sys.argv)>3 else ''; h=io.open(pg,encoding='utf-8').read(); n=b=0
    with cf.ThreadPoolExecutor(5) as X:
        for s,t in X.map(one,[(h,s,show) for s in range(x,y+1)]):
            n+=1
            if '"bad":0' in t: continue
            b+=1; print(s,t.replace('&gt;','>').replace('&lt;','<')[:1500])
    print('runs',n,'not clean',b)
