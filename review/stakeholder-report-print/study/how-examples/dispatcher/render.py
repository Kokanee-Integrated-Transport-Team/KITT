"""python -I render.py: draws the pages, photographs them as they print (p1.png to p7.png) and checks that nothing runs over."""
import sys,re,io,os,subprocess,tempfile,shutil
H='C:/Users/Matthew/Ron/out-2026-12-24/how-examples/dispatcher/'; D='C:/Users/Matthew/Ron/out-2026-12-24/report/'
subprocess.run([sys.executable,'-I',H+'draw.py'],check=True)
css=io.open(D+'draft/ff.css',encoding='utf-8').read()+re.search(r"CSS = '''(.*?)'''",io.open(D+'build.py',encoding='utf-8').read(),re.S)[1]
s=io.open(H+'73-dispatcher.html',encoding='utf-8').read(); edge=r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
js="<script>document.fonts.load('600 12px D-DIN');document.fonts.load('400 12px D-DIN').then(()=>document.fonts.ready).then(()=>{document.title=[...document.querySelectorAll('section')].map((p,i)=>{const q=p.getBoundingClientRect();let b=0,r=0,o=[];p.querySelectorAll('p,li,td,svg,h2').forEach(e=>{const k=e.getBoundingClientRect();b=Math.max(b,k.bottom-q.top);r=Math.max(r,k.right-q.left)});p.querySelectorAll('svg text').forEach(e=>{const k=e.getBoundingClientRect(),v=e.closest('svg').getBoundingClientRect();if(k.left<v.left-1||k.right>v.right+1||k.top<v.top-2||k.bottom>v.bottom+2)o.push(e.textContent)});return (i+1)+': bottom '+Math.round(b)+'/686 right '+Math.round(r)+'/960 cut '+o.join(' | ')}).join(' ## ')+(document.fonts.check('12px D-DIN')?'':' FONT MISSING')})</script>"
pg=''.join('<div style="width:1056px;height:816px;padding:67px 48px 48px 48px;overflow:hidden">'+x+'</div>' for x in re.findall(r'<section.*?</section>',s,re.S))
f=H+'_all.html'; io.open(f,'w',encoding='utf-8').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}body{{background:#fff!important}}section{{break-after:auto!important}}</style></head><body>{pg}{js}</body></html>')
u=tempfile.mkdtemp(prefix='kitt-how-disp-'); b=[edge,'--headless=new','--disable-gpu','--no-first-run','--window-size=1056,816','--virtual-time-budget=15000','--user-data-dir='+u]
b[b.index('--window-size=1056,816')]='--window-size=1056,8160'; import time; (os.remove(H+'_all.png') if os.path.exists(H+'_all.png') else None); q=subprocess.Popen(b+['--hide-scrollbars','--force-device-scale-factor=1.6',f'--screenshot={H}_all.png','file:///'+f],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
for _ in range(70):
    time.sleep(1)
    if q.poll() is not None or os.path.exists(H+'_all.png') and os.path.getsize(H+'_all.png') and time.time()-os.path.getmtime(H+'_all.png')>3: break
if q.poll() is None: subprocess.run(['taskkill','/F','/T','/PID',str(q.pid)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)

subprocess.run(['powershell','-NoProfile','-ExecutionPolicy','Bypass','-File',H+'cut.ps1'],timeout=80); os.remove(H+'_all.png'); print('pictures done',flush=True)
d=subprocess.run(b+['--dump-dom','file:///'+f],timeout=60,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL).stdout.decode('utf-8','replace')
print(re.search(r'<title>(.*?)</title>',d)[1].replace('##','\n')); os.remove(f); shutil.rmtree(u,ignore_errors=True)
