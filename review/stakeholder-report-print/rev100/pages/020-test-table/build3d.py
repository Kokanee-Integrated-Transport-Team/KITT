# 3D view builder for the test table pages (020, 021). Drawing code copied from the host-question sheets of
# 25 December (signal-parts/sheet_template.html and block_part.html, copies in this folder); scene units are mm.
# render(scene_js, png, w, h) writes a small HTML file with a WebGL canvas and an SVG overlay, and Edge draws it to PNG.
import io, os, subprocess, tempfile, time
D = os.path.dirname(os.path.abspath(__file__)); R = lambda n: io.open(os.path.join(D, n), encoding='utf-8').read()
t = R('sheet_template.html'); b = R('block_part.html')
L1 = t[t.index('const TAU='):t.index('const A=[],B=[];')]
L2 = t[t.index('function view('):t.index('try{\n')]
L2 = 'let GZ=0;\n' + L2.replace('V.push(p[0],p[1],0,', 'V.push(p[0],p[1],GZ,').replace('LR=grid?95:100', 'LR=2600').replace('dot(q,F)/600.', 'dot(q,F)/9000.').replace('G(-3000,-3000,3000,3000)', 'G(-9000,-9000,12000,12000)')
L3 = b[b.index('function box(A,a,b,c)'):b.index('function cutput(')] + b[b.index('function tube(A,pts'):b.index('const lampsAt=')]
TRACK = r'''
// track geometry: segments ['S',len] or ['A',radius,deg] (deg > 0 turns left); points every 15 mm as [x,y,heading]
function path(x,y,h,segs){const P=[[x,y,h]];for(const s of segs){if(s[0]==='S'){const n=Math.max(1,Math.ceil(s[1]/15));for(let i=1;i<=n;i++)P.push([x+Math.cos(h)*s[1]*i/n,y+Math.sin(h)*s[1]*i/n,h]);x+=Math.cos(h)*s[1];y+=Math.sin(h)*s[1]}
 else{const r=s[1],a=s[2]*Math.PI/180,sg=Math.sign(a),cx=x-Math.sin(h)*r*sg,cy=y+Math.cos(h)*r*sg,n=Math.max(2,Math.ceil(Math.abs(a)*r/15));for(let i=1;i<=n;i++){const hh=h+a*i/n;P.push([cx+Math.sin(hh)*r*sg,cy-Math.cos(hh)*r*sg,hh])}h+=a;x=P[P.length-1][0];y=P[P.length-1][1]}}return P}
const off=(P,d)=>P.map(([x,y,h])=>[x-Math.sin(h)*d,y+Math.cos(h)*d,h]);
function ribbon(A,P,w,z0,z1,c,glow=0){const L=off(P,w/2),Rr=off(P,-w/2);const q=(a,b2,c2,n)=>{for(const p of [a,b2,c2])A.push(p[0],p[1],p[2],n[0],n[1],n[2],...c,glow)};
 for(let i=0;i<P.length-1;i++){const a=[L[i][0],L[i][1],z1],b2=[Rr[i][0],Rr[i][1],z1],c2=[Rr[i+1][0],Rr[i+1][1],z1],d=[L[i+1][0],L[i+1][1],z1];q(a,b2,c2,[0,0,1]);q(a,c2,d,[0,0,1]);
  for(const [S,sg] of [[L,1],[Rr,-1]]){const h=P[i][2],n=[-Math.sin(h)*sg,Math.cos(h)*sg,0],e=[S[i][0],S[i][1],z0],f=[S[i+1][0],S[i+1][1],z0],g2=[S[i+1][0],S[i+1][1],z1],k=[S[i][0],S[i][1],z1];q(e,f,g2,n);q(e,g2,k,n)}}}
const RAILC=hex('#c9ccd3'),TIEC=hex('#4a4542'),CORK=hex('#b8956a');
function track(A,P,bed,gauge=16.5){ribbon(A,P,34,0,2.5,bed);for(let i=0;i<P.length;i+=2){const [x,y,h]=P[i];const u=[-Math.sin(h),Math.cos(h)];ribbon(A,[[x-Math.cos(h)*1.2,y-Math.sin(h)*1.2,h],[x+Math.cos(h)*1.2,y+Math.sin(h)*1.2,h]],27,2.5,4.2,TIEC)}
 for(const d of [gauge/2,-gauge/2]){const Q=off(P,d);for(let i=0;i<Q.length-1;i+=1)ribbon(A,[Q[i],Q[i+1]],2.6,4.2,7.2,RAILC)}}
function gap(A,P,i,c){const [x,y,h]=P[i];ribbon(A,[[x-Math.cos(h)*4,y-Math.sin(h)*4,h],[x+Math.cos(h)*4,y+Math.sin(h)*4,h]],40,7,12,c,1)}
'''
def render(scene, png, w, h):
    html = ('<!DOCTYPE html><html><head><meta charset="utf-8"><style>body{margin:0;width:%dpx;height:%dpx;position:relative;overflow:hidden;background:#fff;font-family:Bahnschrift,"Segoe UI",sans-serif}canvas,svg{position:absolute;left:0;top:0}</style></head>'
            '<body><canvas id="ca"></canvas><svg id="oa"></svg><script>const STL={};\n%s\n%s\n%s\n%s\ntry{\n%s\ndocument.title="ok"}catch(e){document.body.append(e.stack)}</script></body></html>') % (w, h, L1, L3, TRACK, L2, scene)
    f = os.path.join(os.path.dirname(png), '_3d.html'); io.open(f, 'w', encoding='utf-8').write(html)
    E = [r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', '--headless=new', '--no-first-run', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--hide-scrollbars',
         '--virtual-time-budget=20000', '--force-device-scale-factor=2', f'--window-size={w},{h}', '--user-data-dir=' + os.path.join(tempfile.gettempdir(), f'kitt-3d-{os.getpid()}')]
    url = 'file:///' + f.replace('\\', '/')
    r = subprocess.run(E + ['--dump-dom', url], capture_output=True, timeout=120).stdout.decode('utf-8', 'replace')
    err = r[r.find('</script>') + 9:r.find('</body>')].strip()
    print('3D', 'ok' if '<title>ok</title>' in r else 'ERROR ' + err[:600])
    t0 = time.time(); subprocess.run(E + ['--screenshot=' + png, url], capture_output=True, timeout=120)
    print('3D png', 'drawn' if os.path.exists(png) and os.path.getmtime(png) > t0 - 1 else 'NOT DRAWN')
