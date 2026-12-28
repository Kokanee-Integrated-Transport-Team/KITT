# Turnout hut, printed parts: an exploded view and a print layout, drawn with the WebGL code of the signal-part sheets
# (sheet_template.html and block_part.html, copied into this folder from review/drafts/host-questions-2026-12-25/signal-parts).
# Every size is taken from the hut's 3D model (hut_part.html and tower.js, copied here): outside 236 x 48 x 97 mm, walls 2 mm,
# floor 2 mm, roof 5 mm. How the model is split into printable parts is a proposal on this page. Output: hutprint.png.
import io, os, subprocess, tempfile, time
D = os.path.dirname(os.path.abspath(__file__)); R = lambda n: io.open(os.path.join(D, n), encoding='utf-8').read()
t = R('sheet_template.html'); b = R('block_part.html')
l1 = t[t.index('const TAU='):t.index('const A=[],B=[];')]
l2 = t[t.index('function view('):t.index('try{\n')]
assert l2.count('LR=grid?95:100') == 1; l2 = l2.replace('LR=grid?95:100', 'LR=grid?250:200')
l3 = b[b.index('function box(A,a,b,c)'):b.index('function cutput(')]
JS = r'''
const STL={};
/*L1*/
/*L3*/
const BRICK=hex('#9a5f4a'),CREAM=hex('#d9cfb4'),SLATE=hex('#50555e'),TRIM=hex('#f0ece0'),GLASS=hex('#6f93b0'),DOORG=hex('#3f5f4a'),FLR=hex('#cdbfa6');
// a box in part coordinates, turned by M (rows: where the part's x, y, z axes go) and moved by o
function bt(A,a,b2,c,M,o){const f=p=>[0,1,2].map(i=>M[0][i]*p[0]+M[1][i]*p[1]+M[2][i]*p[2]+o[i]);const p=f(a),q=f(b2);box(A,[0,1,2].map(i=>Math.min(p[i],q[i])),[0,1,2].map(i=>Math.max(p[i],q[i])),c)}
const I3=[[1,0,0],[0,1,0],[0,0,1]];
// long wall: x along 236, y = thickness 0..2 with the outside face at y = 0, z = height 0..90 above the floor
function longWall(A,M,o,front){const B=(a,c,col)=>bt(A,a,c,col,M,o);B([0,0,0],[236,2,42],BRICK);B([0,0,42],[236,2,44.5],TRIM);B([0,0,44.5],[236,2,90],CREAM);
 if(!front)return;for(let i=0;i<9;i++){const x=10+i*25;B([x,-.7,56],[x+15,0,78],TRIM);B([x+1.3,-1.1,57.3],[x+13.7,-.6,76.7],GLASS);B([x+7,-1.5,57.3],[x+8,-1,76.7],TRIM)}
 for(const x of [14,120]){B([x,-.7,0],[x+22,0,29],TRIM);B([x+1.5,-1.2,0],[x+10.7,-.6,27.5],DOORG);B([x+11.3,-1.2,0],[x+20.5,-.6,27.5],DOORG)}
 for(const x of [50,82,158,192])for(let k=0;k<5;k++)B([x,-.9,14+k*3],[x+20,-.1,15.6+k*3],SLATE)}
// end wall: x = thickness 0..2 with the outside face at x = 2, y along 46, z = height 0..90
function endWall(A,M,o,win){const B=(a,c,col)=>bt(A,a,c,col,M,o);B([0,0,0],[2,46,42],BRICK);B([0,0,42],[2,46,44.5],TRIM);B([0,0,44.5],[2,46,90],CREAM);
 if(!win)return;for(const y of [8,28]){B([2,y,56],[2.7,y+13,78],TRIM);B([2.6,y+1.3,57.3],[3.1,y+11.7,76.7],GLASS)}for(let k=0;k<5;k++)B([2,14,14+k*3],[2.9,34,15.6+k*3],SLATE)}
function floorP(A,M,o){bt(A,[0,0,0],[236,48,2],FLR,M,o)}
function roof(A,M,o){bt(A,[0,0,0],[237.6,49.6,3],TRIM,M,o);bt(A,[2.3,2.3,3],[235.3,47.3,5],SLATE,M,o)}
function chim(A,M,o){bt(A,[0,0,0],[14,12,5],SLATE,M,o)}
// exploded view, standing
const A=[],RZ=[[-1,0,0],[0,-1,0],[0,0,1]];
floorP(A,I3,[0,0,0]);longWall(A,I3,[0,-30,12],1);longWall(A,RZ,[236,78,12],0);endWall(A,I3,[266,1,12],1);endWall(A,I3,[-32,1,12],0);
roof(A,I3,[-.8,-.8,128]);chim(A,I3,[40,18,150]);chim(A,I3,[150,18,150]);
// print layout, flat on the bed
const B=[],WF=[[1,0,0],[0,0,-1],[0,1,0]],EF=[[0,0,1],[1,0,0],[0,1,0]];
longWall(B,WF,[0,0,2],1);longWall(B,WF,[0,100,2],0);floorP(B,I3,[0,200,0]);roof(B,I3,[0,258,0]);endWall(B,EF,[250,0,0],1);endWall(B,EF,[250,100,0],0);chim(B,I3,[252,206,0]);chim(B,I3,[274,206,0]);
/*L2*/
const nb=(q,n)=>`<circle cx="${q[0]}" cy="${q[1]}" r="10.5" fill="#0000dd"/><text x="${q[0]}" y="${q[1]+4.6}" text-anchor="middle" font-size="13" font-weight="600" fill="#fff">${n}</text>`;
const ld=(f,p,dx,dy,n)=>{const q=f(p),r=[q[0]+dx,q[1]+dy];return `<path d="M${q[0]} ${q[1]}L${r[0]} ${r[1]}" stroke="#0000dd" stroke-width="1.3"/><circle cx="${q[0]}" cy="${q[1]}" r="2.3" fill="#0000dd"/>`+nb(r,n)};
try{
 const a=view('ca',430,470,1.28,-238,28,[117,24,74],A,null);let s='';
 s+=ld(a,[232,36,2],18,34,1)+ld(a,[60,-31,70],-36,-10,2)+ld(a,[200,77,96],10,-26,3)+ld(a,[267,20,60],22,-14,4)+ld(a,[-32,20,92],-14,-22,4)+ld(a,[200,10,133],18,-22,5)+ld(a,[47,24,155],-26,-14,6);svg('oa',430,470,s);
 const g=view('cb',660,470,1.42,68,50,[148,154,0],B,[-6,-6,302,314]);let u='';
 u+=ld(g,[118,45,2],-6,-2,2)+ld(g,[118,145,2],-6,-2,3)+ld(g,[118,224,2],-6,-2,1)+ld(g,[118,283,5],-6,-2,5)+ld(g,[273,45,2],0,0,4)+ld(g,[273,145,2],0,0,4)+ld(g,[263,212,5],-16,-18,6);svg('ob',660,470,u);document.title='ok';
}catch(e){document.body.append(e.stack);document.title='error'}
'''.replace('/*L1*/', l1).replace('/*L2*/', l2).replace('/*L3*/', l3)
H = ('<!DOCTYPE html><html><head><meta charset="utf-8"><style>*{box-sizing:border-box}body{margin:0;background:#fff;width:1100px;height:480px;position:relative;overflow:hidden;font-family:Bahnschrift,"Segoe UI",Arial,sans-serif}'
     '.card{position:absolute;background:#f7f7f9;border:1px solid #d9dade;border-radius:5px;overflow:hidden}canvas,svg.o{position:absolute;left:0;top:0}</style></head><body>'
     '<div class="card" style="left:4px;top:4px;width:432px;height:472px"><canvas id="ca"></canvas><svg class="o" id="oa"></svg></div>'
     '<div class="card" style="left:442px;top:4px;width:654px;height:472px"><canvas id="cb"></canvas><svg class="o" id="ob"></svg></div>'
     '<script>' + JS + '</script></body></html>')
out = os.path.join(D, 'hutprint.html'); io.open(out, 'w', encoding='utf-8', newline='\n').write(H)
png = os.path.join(D, 'hutprint.png')
E = [r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', '--headless=new', '--no-first-run', '--hide-scrollbars', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist',
     '--virtual-time-budget=60000', '--force-device-scale-factor=2', '--window-size=1100,480', '--user-data-dir=' + os.path.join(tempfile.gettempdir(), f'kitt-hut3d-{os.getpid()}')]
url = 'file:///' + out.replace('\\', '/')
r = subprocess.run(E + ['--dump-dom', url], capture_output=True, timeout=180).stdout.decode('utf-8', 'replace')
print('title:', r[r.find('<title>'):r.find('</title>') + 8] if '<title>' in r else 'none', '| error text:', 'Error' in r or 'error' in r[r.find('<body'):r.find('<body') + 4000])
t0 = time.time(); subprocess.run(E + ['--screenshot=' + png, url], capture_output=True, timeout=240)
print('png', os.path.getsize(png) if os.path.exists(png) and os.path.getmtime(png) > t0 - 1 else 'NOT DRAWN')
