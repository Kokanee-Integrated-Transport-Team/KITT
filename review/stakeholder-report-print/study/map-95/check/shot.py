import io,subprocess,os
D='C:/Users/Matthew/Ron/out-2026-12-24/map-95/'; T=os.environ['TEMP'].replace('\\','/')
def shot(name,ph,w,ht,frame=0,show=''):
    h=io.open(D+'index.html',encoding='utf-8').read().replace('<body',"<script>window.KITT_SHOW='%s'</script><body"%show,1)
    js="<script>(()=>{const K=kittTest,on=()=>K.trains.filter(t=>t.on);K.setPhase(%d);K.setRun(false);for(let k=0;k<30000&&(%d===3?!(K.mix()&&!K.want()):k<3000);k++)for(const t of on())K.go(t,34);if(%d===3)K.trains.forEach(t=>{if(!t.on)K.power(t,true)});K.setRun(false);for(let k=0;k<4200;k++)for(const t of on())K.go(t,34);document.getElementById('or-b').click();for(let k=0;k<200;k++)for(const t of on())K.go(t,34);K.setRun(false);K.draw();document.title='W'+document.documentElement.scrollWidth+'/'+innerWidth})()</script>"%(ph,ph,ph)
    i=h.rindex('</body>'); h=h[:i]+js+h[i:]; f=T+'/shot95c.html'; io.open(f,'w',encoding='utf-8').write(h); u=f
    if frame: u=T+'/shot95cf.html'; io.open(u,'w').write('<body style="margin:0"><iframe src="shot95c.html" style="border:0;width:%dpx;height:%dpx"></iframe>'%(frame,ht))
    E=['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe','--headless=new','--user-data-dir='+T+'/shot95cp','--disable-gpu','--allow-file-access-from-files','--virtual-time-budget=5000']
    subprocess.run(E+['--window-size=%d,%d'%(w,ht),'--screenshot='+D+'check/'+name,'file:///'+u],capture_output=True,timeout=60)
    o=subprocess.run(E+['--window-size=%d,%d'%(w,ht),'--dump-dom','file:///'+f],capture_output=True,timeout=60).stdout.decode('utf-8','replace'); import re; print(name,re.search('<title>(.*?)</title>',o).group(1))
shot('p1.png',1,1500,1050);shot('p2.png',2,1500,1050);shot('p3.png',3,1500,1050);shot('phone.png',3,500,1700,375)
