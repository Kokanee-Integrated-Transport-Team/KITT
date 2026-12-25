import io,subprocess,os,sys
D=os.path.dirname(os.path.abspath(__file__)).replace('\\','/')+'/'; T=os.environ['TEMP'].replace('\\','/')
def shot(page,name,steps,w,ht,js2=''):
    h=io.open(D+page,encoding='utf-8').read()
    js="<script>window.onerror=(m)=>{document.title='ERR '+m};(()=>{const K=kittTest,on=()=>K.trains.filter(t=>t.on);K.setPhase(3);K.setRun(false);for(let k=0;k<30000&&!(K.mix()&&!K.want());k++)for(const t of on())K.go(t,34);K.trains.forEach(t=>{if(!t.on)K.power(t,true)});K.setRun(false);for(let k=0;k<4200;k++)for(const t of on())K.go(t,34);document.getElementById('or-b').click();for(let k=0;k<%d;k++)for(const t of on())K.go(t,34);K.setRun(false);K.draw();%s})()</script>"%(steps,js2)
    i=h.rindex('</body>'); h=h[:i]+js+h[i:]
    f=T+'/shotarms.html'; io.open(f,'w',encoding='utf-8').write(h)
    subprocess.run(['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe','--headless=new','--user-data-dir='+T+'/shotarmsp','--disable-gpu','--window-size=%d,%d'%(w,ht),'--virtual-time-budget=4000','--screenshot='+D+name,'file:///'+f],capture_output=True,timeout=60); print(name,os.path.exists(D+name))
if __name__=='__main__': shot(sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]))
