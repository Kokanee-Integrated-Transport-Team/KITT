"""python test.py <case,...|all> <seeds a-b> [beers=32] [page]: one order at a time, random moments. Appends to r.jsonl. mode 'one' | 'none' (no orders) | 'many' (orders pile up)"""
import io,subprocess,tempfile,re,json,sys,shutil,concurrent.futures as cf,os
D=os.path.dirname(os.path.abspath(__file__)).replace('\\','/')+'/'; E='C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'
CASES={'same-cw':(0,1),'same-ccw':(0,-1),'opp-beer-cw':(1,1),'opp-beer-ccw':(1,-1)}
JS=r"""<script>addEventListener('load',()=>{const o=document.createElement('pre');o.id='RES';try{const K=window.kittTest,$=i=>document.getElementById(i),A=ARGS;K.setRun(false);if(A.way<0)$('way').click();if(A.opp)$('opp').click();K.setRun(false);
let seed=A.seed*7919+11;const R=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
const b=K.trains[0],f=K.trains[2],DT=17,r={case:A.case,mode:A.mode,seed:A.seed,beers:[],red:0,pass:0,touch:0,laps:0,maxstand:0,meets:0,held:0,far:0,where:{}},P=new Map;
const pts=t=>{const H=K.headAt(t),a=[];for(let d=1;d<t.L;d+=4)a.push(K.spot(t,H-d));return a};
const near=()=>{const a=pts(b),c=pts(f);for(const u of a)for(const v of c)if(Math.hypot(u[0]-v[0],u[1]-v[1])<6)return 1;return 0};
let stand=0,inWE=0,T=0,next=60+R()*240,j=null,tail=0,side=0,st0=0;const g0=performance.now();
const one=t=>{const e=t.path[t.path.length-1],g=K.sig.find(s=>s.s===e[0]&&s.f===e[1]);let v=9;if(g&&t.h<=g.o&&g.o-t.h<12)v=K.clear(g)[0];const h0=t.h,own=t.crOn;const m=K.go(t,DT)||0;if(g&&v!==9&&h0<=g.o&&!own&&(!t.path.includes(e)||t.h>g.o||t.path[t.path.length-1]!==e)){r.pass++;if(!v&&!t.crOn)r.red++}return m};
while(performance.now()-g0<A.ms&&(A.mode==='none'?T<A.hours*3600:r.beers.length<A.n)){T+=.34;
 if(A.mode!=='none'&&!tail){if(A.mode==='one'){if(!j&&T>=next){$('or-b').click();K.setRun(false);j={t:T,held:0,at:f.path.map(e=>e[0]).join('/')+(f.h|0),st:K.trains[0].path.map(e=>e[0]).join('/')}}}else if(T>=next){if(K.state().wait<5){$('or-b').click();K.setRun(false)}next=T+R()*A.gap}}
 const made=K.state().made;let mb=0,mf=0;for(const t of [...K.trains].sort(K.first1))if(t.on){const m=one(t);if(t===b)mb=m;if(t===f)mf=m}
 if(b.job&&!(b.wait>0)&&!mb&&b.job.st%2===0){r.held+=.34;if(j)j.held+=.34}
 if(A.mode!=='one'&&K.state().made>made)r.beers.push([+(0).toFixed(1),0]);
 if(j&&K.state().made>made){r.beers.push([+(T-j.t).toFixed(1),+j.held.toFixed(1),j.at,j.st]);j=null;next=T+A.gap*(.25+R()*1.5)}
 if(j&&T-j.t>1800){r.beers.push([1800,1800,j.at,j.st]);r.late=(r.late||0)+1;break}
 if(!mf){stand+=.34;if(stand>r.maxstand){r.maxstand=+stand.toFixed(1);r.where=f.path.map(e=>e[0]).join('/')+' '+(f.h|0)}}else stand=0;
 const w=f.path[f.path.length-1][0]==='WE';if(w&&!inWE)r.laps++;inWE=w;const q=f.path.some(e=>e[0]==='WQ')&&b.path.length===1&&b.path[0][0]==='WT'&&!mb;if(q&&!side)r.meets++;side=q;
 if((T/.34|0)%6===0)r.touch+=near()}
r.hours=+(T/3600).toFixed(3);r.fkm=+((f.run||0)/36.1).toFixed(0);let k=0;while(k<40000&&(K.state().wait||K.state().jobs.some(x=>x!==null))){for(const t of K.trains)if(t.on)K.go(t,DT);k++}r.left=K.state().wait+K.state().jobs.filter(x=>x!==null).length;r.ms=Math.round(performance.now()-g0);o.textContent=JSON.stringify(r)}catch(e){o.textContent='ERR '+e.stack}document.body.append(o)})</script>"""
def run(a):
    h=a.pop('html'); i=h.index('<body'); d=tempfile.mkdtemp(); f=d+'/p.html'; js=JS.replace('ARGS',json.dumps(a))
    io.open(f,'w',encoding='utf-8').write(h[:i]+'<script>window.requestAnimationFrame=()=>0;Math.random=(a=>()=>{a=a*16807%%2147483647;return a/2147483647})(%d)</script>'%(a['seed']*7919+1)+h[i:].replace('</body>',js+'</body>'))
    p=subprocess.Popen([E,'--headless=new','--disable-gpu','--no-first-run','--user-data-dir='+d+'/u','--dump-dom','file:///'+f],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    try: t=p.communicate(timeout=a['ms']/1000+25)[0].decode('utf-8','replace')
    except subprocess.TimeoutExpired: subprocess.run(['taskkill','/F','/T','/PID',str(p.pid)],capture_output=True); t=''
    shutil.rmtree(d,ignore_errors=True); m=re.search(r'id="RES">(.*?)</pre>',t,re.S); s=m[1] if m else 'none'
    return a,s
if __name__=='__main__':
    v=sys.argv; cs=list(CASES) if v[1]=='all' else v[1].split(','); x,y=map(int,v[2].split('-')); n=int(v[3]) if len(v)>3 else 32; mode=v[4] if len(v)>4 else 'one'; pg=v[5] if len(v)>5 else D+'index.html'; out=v[6] if len(v)>6 else D+'r.jsonl'; gap=float(v[7]) if len(v)>7 else 300
    h=io.open(pg,encoding='utf-8').read(); J=[dict(case=c,opp=CASES[c][0],way=CASES[c][1],seed=s,n=n,mode=mode,hours=4,gap=gap,ms=55000,html=h) for s in range(x,y+1) for c in cs]
    with cf.ThreadPoolExecutor(5) as X:
        for a,s in X.map(run,J):
            if s[0]!='{': print(a['case'],a['seed'],s[:600]); continue
            r=json.loads(s); io.open(out,'a',encoding='utf-8').write(s+'\n'); B=[b for b in r['beers']]
            print(r['case'],r['seed'],'n',len(B),'held',sum(b[1]>=1 for b in B),'maxheld',max([b[1] for b in B] or [0]),'max',max([b[0] for b in B] or [0]),'laps/h',round(r['laps']/r['hours'],1),'h',r['hours'],'stand',r['maxstand'],r['where'],'red',r['red'],'/',r['pass'],'touch',r['touch'],'meets',r['meets'],'left',r['left'],'ms',r['ms'])
