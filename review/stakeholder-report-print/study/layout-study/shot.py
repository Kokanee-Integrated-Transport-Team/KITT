"""shot.py <out.png> <page.html> [phase clicks js]: picture of the map part of a page (headless Edge)."""
import io,sys,subprocess,tempfile,shutil,os
E='C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'
def shot(html,out,js='',w=1500,ht=900):
    d=tempfile.mkdtemp(prefix='kls'); f=d+'/p.html'
    run="<script>addEventListener('load',()=>{const K=kittTest,$=i=>document.getElementById(i);K.setRun(false);const go=n=>{for(let i=0;i<n;i++)for(const t of [...K.trains].sort(K.first1))if(t.on)K.go(t,17)};%s;K.draw();const s=document.getElementById('tracks').closest('svg');document.body.innerHTML='';s.style.width='100%%';document.body.append(s)})</script>"%js
    io.open(f,'w',encoding='utf-8').write(html.replace('</body>',run+'</body>'))
    subprocess.run([E,'--headless=new','--disable-gpu','--user-data-dir='+d+'/u','--no-first-run','--window-size=%d,%d'%(w,ht),'--virtual-time-budget=3000','--screenshot='+os.path.abspath(out),'file:///'+f.replace('\\','/')],capture_output=True,timeout=60); shutil.rmtree(d,ignore_errors=True)
if __name__=='__main__': shot(io.open(sys.argv[2],encoding='utf-8').read(),sys.argv[1],sys.argv[3] if len(sys.argv)>3 else '')
