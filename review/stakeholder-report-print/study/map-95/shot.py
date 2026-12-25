import io,subprocess,os,sys
D='C:/Users/Matthew/Ron/out-2026-12-24/map-95/'; T=os.environ['TEMP'].replace('\\','/')
def shot(name,show,w,ht):
    h=io.open(D+'index.html',encoding='utf-8').read()
    h=h.replace('<body',"<script>window.KITT_SHOW='%s'</script><body"%show,1)
    js="<script>(()=>{const K=kittTest,on=()=>K.trains.filter(t=>t.on);K.setPhase(3);K.setRun(false);for(let k=0;k<30000&&!(K.mix()&&!K.want());k++)for(const t of on())K.go(t,34);K.trains.forEach(t=>{if(!t.on)K.power(t,true)});K.setRun(false);for(let k=0;k<4200;k++)for(const t of on())K.go(t,34);document.getElementById('or-b').click();for(let k=0;k<200;k++)for(const t of on())K.go(t,34);K.setRun(false);K.draw()})()</script>"
    i=h.rindex('</body>'); h=h[:i]+js+h[i:]
    f=T+'/shot95m.html'; io.open(f,'w',encoding='utf-8').write(h)
    subprocess.run(['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe','--headless=new','--user-data-dir='+T+'/shot95mp','--disable-gpu','--window-size=%d,%d'%(w,ht),'--virtual-time-budget=4000','--screenshot='+D+name,'file:///'+f],capture_output=True,timeout=40); print(name,os.path.exists(D+name))
shot('shot_std.png','',1700,1150); shot('shot_blocks.png','blocks',1700,1150); shot('shot_track.png','track',1700,1150); shot('shot_phone.png','',500,1500)
