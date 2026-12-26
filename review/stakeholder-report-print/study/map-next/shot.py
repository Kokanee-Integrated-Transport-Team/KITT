import io,subprocess,os,sys
PG=sys.argv[1]
D='C:/Users/Matthew/Ron/out-2026-12-24/map-next/'; T=os.environ['TEMP'].replace('\\','/')
def shot(name,ph,w,ht,frame=0,show=''):
    h=io.open(D+''+PG,encoding='utf-8').read().replace('<body',"<script>window.KITT_SHOW='%s'</script><body"%show,1)
    js="<script>(()=>{const K=kittTest,on=()=>K.trains.filter(t=>t.on);K.setPhase(%d);K.setRun(false);for(let k=0;k<30000&&(%d>1?!(K.mix()&&!K.want()):k<3000);k++)for(const t of on())K.go(t,34);if(%d===3)K.trains.forEach(t=>{if(!t.on)K.power(t,true)});K.setRun(false);for(let k=0;k<4200;k++)for(const t of on())K.go(t,34);document.getElementById('or-b').click();for(let k=0;k<200;k++)for(const t of on())K.go(t,34);K.setRun(false);K.draw();document.title='W'+document.documentElement.scrollWidth+'/'+innerWidth})()</script>"%(ph,ph,ph)
    i=h.rindex('</body>'); h=h[:i]+js+h[i:]; f=T+'/shotnxc.html'; io.open(f,'w',encoding='utf-8').write(h); u=f
    if frame: u=T+'/shotnxcf.html'; io.open(u,'w').write('<body style="margin:0"><iframe src="shotnxc.html" style="border:0;width:%dpx;height:%dpx"></iframe>'%(frame,ht))
    E=['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe','--headless=new','--user-data-dir='+T+'/shotnxcp%d'%os.getpid(),'--disable-gpu','--allow-file-access-from-files','--virtual-time-budget=5000']
    subprocess.run(E+['--window-size=%d,%d'%(w,ht),'--screenshot='+D+''+name,'file:///'+u],capture_output=True,timeout=85)
    print(name)
import sys as _s
for a in _s.argv[2:]:
    if a=='phone': shot('phone.png',3,500,1900,375)
    else: shot('p%s.png'%a,int(a),1500,1500)
