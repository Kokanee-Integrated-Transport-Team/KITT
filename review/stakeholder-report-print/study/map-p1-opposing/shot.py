import io,subprocess,tempfile,re,concurrent.futures as cf
D='C:/Users/Matthew/Ron/out-2026-12-24/map-p1-opposing/'; E='C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'; h=io.open(D+'index.html',encoding='utf-8').read()
def one(a):
    n,way,cond,order,w,ht=a; d=tempfile.mkdtemp(); f=d+'/p.html'
    js="<script>{const K=kittTest,$=i=>document.getElementById(i),b=K.trains[0],f=K.trains[2],W=(t,s)=>t.path.some(e=>e[0]===s);if(%d<0)$('way').click();$('opp').click();const go=c=>{let k=0;for(;k<9000&&!c();k++)for(const t of K.trains)if(t.on)K.go(t,17);return k};let k=[go(()=>f.laps9||0)&&0];k.push(go(()=>%s));if(%d){$('or-b').click();k.push(go(()=>%s))}K.setRun(false);K.draw();document.title=k.join()+' W'+document.documentElement.scrollWidth+'/'+innerWidth}</script>"%(way,cond[0],order,cond[1] if order else '1')
    js=js.replace('go(()=>f.laps9||0)&&0','0'); io.open(f,'w',encoding='utf-8').write(h.replace('</body>',js+'</body>')); A=[E,'--headless=new','--disable-gpu','--hide-scrollbars','--user-data-dir='+d+'/u',f'--window-size={w},{ht}','--virtual-time-budget=4000']
    subprocess.run(A+['--screenshot='+D+n+'.png','file:///'+f],timeout=60,capture_output=True); t=subprocess.run(A+['--dump-dom','file:///'+f],timeout=60,capture_output=True).stdout.decode('utf-8','replace'); return n,re.search('<title>(.*?)</title>',t)[1]
S=[('s1-meet',1,("W(f,'WQ')&&f.path.length<3&&f.h>20",''),0,1500,1150),('s2-at-B',1,("W(f,'WW')&&!W(f,'WA')","b.job&&b.job.st===3"),1,1500,1150),('s3-between',-1,("W(f,'WX')","b.job&&b.job.st===2"),1,1500,1150),('s4-at-B-ccw',-1,("W(f,'N2')&&!W(f,'WE')","b.job&&b.job.st===3&&b.wait<9000"),1,1500,1150)]
with cf.ThreadPoolExecutor(3) as x:
    for r in x.map(one,S): print(*r)
