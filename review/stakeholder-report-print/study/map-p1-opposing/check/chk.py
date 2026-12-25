"""python check/chk.py <name.js> <seeds a-b> [page] [out.jsonl]: own harness, runs a script body in the page, 5 at a time"""
import io,json,re,sys,os,subprocess,tempfile,shutil,concurrent.futures as cf
C=os.path.dirname(os.path.abspath(__file__)).replace('\\','/')+'/'; D=C+'../'; E='C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'
LIB=io.open(C+'lib.js',encoding='utf-8').read()
def one(a):
    h,js,s=a; i=h.index('<body'); d=tempfile.mkdtemp(); f=d+'/p.html'
    body="<script>addEventListener('load',()=>{const o=document.createElement('pre');o.id='RES';try{const SEED=%d;%s\n%s\no.textContent=JSON.stringify(OUT)}catch(e){o.textContent='ERR '+e.stack+' '+(window.LOG||[]).slice(-40).join(' ; ')}document.body.append(o)})</script>"%(s,LIB,js)
    io.open(f,'w',encoding='utf-8').write(h[:i]+'<script>window.requestAnimationFrame=()=>0;Math.random=(a=>()=>{a=a*16807%%2147483647;return a/2147483647})(%d)</script>'%(s*6271+3)+h[i:].replace('</body>',body+'</body>'))
    p=subprocess.Popen([E,'--headless=new','--disable-gpu','--no-first-run','--user-data-dir='+d+'/u','--dump-dom','file:///'+f],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    try: t=p.communicate(timeout=75)[0].decode('utf-8','replace')
    except subprocess.TimeoutExpired: subprocess.run(['taskkill','/F','/T','/PID',str(p.pid)],capture_output=True); t=''
    shutil.rmtree(d,ignore_errors=True); m=re.search(r'id="RES">(.*?)</pre>',t,re.S); return s,(m[1] if m else 'none').replace('&gt;','>').replace('&lt;','<').replace('&amp;','&')
if __name__=='__main__':
    js=io.open(C+sys.argv[1],encoding='utf-8').read(); x,y=map(int,sys.argv[2].split('-')); pg=sys.argv[3] if len(sys.argv)>3 else D+'index.html'; out=sys.argv[4] if len(sys.argv)>4 else ''
    h=io.open(pg,encoding='utf-8').read(); n=bad=0
    with cf.ThreadPoolExecutor(5) as X:
        for s,t in X.map(one,[(h,js,s) for s in range(x,y+1)]):
            n+=1
            if out: io.open(out,'a',encoding='utf-8').write(json.dumps([sys.argv[1],s,t])+'\n')
            if t[0]=='{' and json.loads(t)['bad']==0: 
                if '-v' in sys.argv: print(s,t[:700])
                continue
            bad+=1; print(s,t[:1500])
    print(sys.argv[1],'runs',n,'bad',bad)
