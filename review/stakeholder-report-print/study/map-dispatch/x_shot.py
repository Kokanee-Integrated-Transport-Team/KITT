import io,subprocess,tempfile,sys
D='C:/Users/Matthew/Ron/out-2026-12-24/map-dispatch/';E='C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'
h=io.open(D+'index.html',encoding='utf-8').read()
js="""<script>addEventListener('load',()=>{const K=kittTest,$=i=>document.getElementById(i);K.setRun(false);$('ph3').click();K.setRun(false);const s=n=>{for(let i=0;i<n;i++)for(const t of [...K.trains].sort(K.first1))if(t.on)K.go(t,17)};s(6000);K.trains.forEach(t=>{if(!t.on){$('t-'+t.id).click();K.setRun(false)}});s(6000);$('or-d').click();K.setRun(false);s(500);K.draw()})</script>"""
for n,w,ht in(('x_shot.png',1500,1000),('x_shot_m.png',500,1800)):
    d=tempfile.mkdtemp();f=d+'/p.html';io.open(f,'w',encoding='utf-8').write(h.replace('</body>',js+'</body>'))
    subprocess.run([E,'--headless=new','--disable-gpu','--user-data-dir='+d+'/u','--window-size=%d,%d'%(w,ht),'--virtual-time-budget=4000','--screenshot='+D+n,'file:///'+f],capture_output=True,timeout=45)
