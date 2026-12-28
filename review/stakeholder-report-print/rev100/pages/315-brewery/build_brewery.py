# 3D view and print beds of the control enclosure (Columbia Brewery), drawn with the drawing code of the
# host-question sheets (copies of sheet_template.html and block_part.html in this folder).
# Every size below is taken from params.scad, control_enclosure.scad, light_panels.scad and fan_tower.scad on
# branch feature/control-enclosure (head e4b7fd5); see sources.md. Writes brewery.html and brewery.png.
import io, os, re, subprocess, tempfile, time
D = os.path.dirname(os.path.abspath(__file__)); R = lambda n: io.open(os.path.join(D, n), encoding='utf-8').read()
t = R('sheet_template.html'); b = R('block_part.html')
css = t[t.index('<style>'):t.index('</style>') + 8]
l1 = t[t.index('const TAU='):t.index('const A=[],B=[];')]
l2 = t[t.index('function view('):t.index('try{\n')].replace('LR=grid?95:100', 'LR=grid?150:340')
l3 = b[b.index('function box(A,a,b,c)'):b.index('function cutput(')] + b[b.index('function tube(A,pts'):b.index('const lampsAt=')]
JS = r'''
const Wb=402.3,Db=287.4,Hb=229.9,TW=114.9,TH=287.4,AW=92,AD=172.4,AH=114.9,AY0=Db-AD,PO=12,S=1000/87;
const CW=hex('#c9c4ba'),CW2=hex('#bdb8ae'),CT=hex('#5b5e63'),CR=hex('#8f949b'),CL=hex('#6d96c9'),CL2=hex('#5f87b8'),CS=hex('#4f5156'),CP=hex('#2e3034'),BZ=hex('#9ea8b3');
const LB=hex('#3d6bff'),LG=hex('#2fd06a'),LY=hex('#ffc21a'),LR=hex('#ff3040'),LW=hex('#f2f2f2'),LE=hex('#ffb347');
function lit(A,a,b,c){const n=A.length;box(A,a,b,c);for(let i=n+9;i<A.length;i+=10)A[i]=1}
const M=[];
box(M,[0,0,0],[Wb,Db,Hb],CW);
for(let x=4;x<Wb-4;x+=8)box(M,[x,-0.6,0],[x+1.6,0,Hb-6],CW2);
for(let y=4;y<Db-4;y+=8)box(M,[-0.6,y,100],[0,y+1.6,Hb-6],CW2);
for(const x of [0,Wb/2-PO/2,Wb-PO]){box(M,[x,-1.2,0],[x+PO,0,Hb],CT);box(M,[x,Db,0],[x+PO,Db+1.2,Hb],CT)}
for(const y of [0,Db/2-PO/2,Db-PO])box(M,[-1.2,y,0],[0,y+PO,Hb],CT);
box(M,[-1.5,-1.5,Hb-4],[Wb+1.5,0,Hb],CT);box(M,[-1.5,-1.5,Hb-4],[0,Db+1.5,Hb],CT);
// removable west power panel (blue) with louvres
box(M,[-1.4,PO,4],[-1.2,Db-PO,99.6],CL);for(let y=PO+16;y<Db-PO-30;y+=22)box(M,[-1.6,y,22],[-1.4,y+14,72],CP);
// front louvres above the deck, high vents, light panel
for(let x=18;x<Wb-TW-30;x+=26)if(x+18<27||x>155)box(M,[x,-1,114],[x+18,0,130],CP);
box(M,[16*S,-1,13*S],[17.5*S,0,14.2*S],CP);
box(M,[29,-4,101],[153,0,225],BZ);box(M,[34,-4.3,106],[148,-4,220],CP);
const L=(x,z,c)=>lit(M,[x-2,-5.3,z-2],[x+2,-4.3,z+2],c);
['b','b','g','g','y','y','y','r','r','r'].forEach((k,i)=>L(42,114+i*9.6,{b:LB,g:LG,y:LY,r:LR}[k]));L(42,214,LW);
for(let r=0;r<7;r++)for(let c=0;c<8;c++)L(62+c*10,132+r*10,(r*3+c*5)%7<3?LE:CT);
for(let c=0;c<8;c++)L(62+c*10,116,LB);[LG,LR,LY].forEach((k,i)=>L(118+i*11,212,k));
// west PC fan grille (controller storey intake) and rear power fan grille
box(M,[-3,41,126],[-1.2,129,214],CT);for(let z=134;z<208;z+=7)box(M,[-3.8,49,z],[-3,121,z+3.5],CP);
for(let y=30;y<Db-30;y+=26)if(Math.abs(y+9-85)>52&&Math.abs(y+9-Db/2)>17){box(M,[-1,y,114],[0,y+18,130],CP);box(M,[-1,y,138],[0,y+18,154],CP)}
box(M,[91,Db,8],[179,Db+3,96],CT);
// tower and cap
box(M,[Wb-TW,0,Hb],[Wb,TW,TH-3],CW);for(let x=Wb-TW+4;x<Wb-4;x+=8)box(M,[x,-0.6,Hb],[x+1.6,0,TH-9],CW2);
box(M,[Wb-TW-1.5,-1.5,TH-7],[Wb+1.5,TW+1.5,TH-3],CT);box(M,[Wb-TW-1,-1,TH-3],[Wb+1,TW+1,TH],CL);
// roof: two lift-off lids (blue), fixed rear strip
box(M,[-1.5,-1.5,Hb],[Wb/2,Db-78,Hb+3],CL);box(M,[Wb/2,-1.5,Hb],[Wb-TW,Db-78,Hb+3],CL);box(M,[Wb-TW,TW,Hb],[Wb+1.5,Db-78,Hb+3],CL);
for(let x=20;x<Wb/2-10;x+=25)box(M,[x,0,Hb+3],[x+1.4,Db-82,Hb+4.2],CL2);
for(let x=Wb/2+15;x<Wb-10;x+=25)box(M,[x,x>Wb-TW?TW+2:0,Hb+3],[x+1.4,Db-82,Hb+4.2],CL2);
box(M,[-1.5,Db-78,Hb],[Wb+1.5,Db+1.5,Hb+3],CR);
// cooling tower: casing 152 x 54 x 22, three stacks 52 x 18
{const cx=112,cy=Db-39,z=Hb+3;box(M,[cx-76,cy-27,z],[cx+76,cy+27,z+22],CT);for(let i=-1;i<2;i++){const x=cx+i*48;tube(M,[[x,cy,z+22],[x,cy,z+40]],24,CS,28);box(M,[x-21,cy-21,z+34],[x+21,cy+21,z+35],CP)}}
// annex (rear-east), its removable east panel, door and canopy
box(M,[Wb,AY0,0],[Wb+AW,Db,AH-3],CW);box(M,[Wb-1,AY0-1.5,AH-3],[Wb+AW+1.5,Db+1.5,AH],CR);box(M,[Wb+AW,AY0+3,4],[Wb+AW+0.6,Db-3,AH-3],CL);
box(M,[Wb+2*S,AY0-0.6,0],[Wb+4*S,AY0,2.4*S],CP);box(M,[Wb+S,AY0-6,3*S],[Wb+5*S,AY0,3.3*S],CT);
// cable downspouts: rear at 40, 230, 360 mm; east at 62 mm
for(const x of [40,230,360]){const s=x==360?[22,15]:[16,12];box(M,[x-s[0]/2,Db+1.2,0],[x+s[0]/2,Db+1.2+s[1],Hb-34],CS);box(M,[x-s[0]/2-3,Db+1.2,Hb-34],[x+s[0]/2+3,Db+4.2+s[1],Hb-10],CS)}
box(M,[Wb+1.2,51,0],[Wb+16.2,73,Hb-34],CS);box(M,[Wb+1.2,48,Hb-34],[Wb+19.2,76,Hb-10],CS);
// print beds, 220 x 220 mm each
const B1=[],B2=[],B3=[];
box(B1,[5,5,0],[129,129,4],BZ);box(B1,[13,13,4],[121,121,7],BZ);for(const [a,c] of [[[134,5],[214,10]],[[134,80],[214,85]],[[134,5],[139,85]],[[209,5],[214,85]]])box(B1,[a[0],a[1],0],[c[0],c[1],3],GRY);
{const z=0;box(B2,[5,5,z],[157,59,22],CT);for(let i=0;i<3;i++){const x=33+i*48;box(B2,[x-19,13,22],[x+19,51,22.3],CP);
 const sx=31+i*58;box(B2,[sx-22,74,0],[sx+22,118,2.4],CS);tube(B2,[[sx,96,0],[sx,96,18]],24,CS,28);tube(B2,[[sx,160,0],[sx,160,1.6]],25,CS,28);box(B2,[sx-24,159.4,0],[sx+24,160.6,1.6],CS);box(B2,[sx-0.6,136,0],[sx+0.6,184,1.6],CS)}}
box(B3,[5,5,0],[122,122,3],CL);for(const [a,c] of [[[8.4,8.4],[118.6,11]],[[8.4,116],[118.6,118.6]],[[8.4,8.4],[11,118.6]],[[116,8.4],[118.6,118.6]]])box(B3,[a[0],a[1],3],[c[0],c[1],11],CL);
for(const y0 of [5,98]){box(B3,[127,y0,0],[215,y0+88,3],CT);for(let k=y0+10;k<y0+80;k+=7)box(B3,[135,k,3],[207,k+3.5,3.3],CP)}
// bed 4: tower, hollow 114.9 x 114.9 x 54.5, wall 3, trim band 1.5 out and 4 high (printed trim down: pose proposed)
const B4=[],B5=[];
{const a=6.5,b=121.4,h=54.5,t=3;box(B4,[a,a,0],[b,a+t,h],CW);box(B4,[a,b-t,0],[b,b,h],CW);box(B4,[a,a+t,0],[a+t,b-t,h],CW);box(B4,[b-t,a+t,0],[b,b-t,h],CW);
 box(B4,[a-1.5,a-1.5,0],[b+1.5,a,4],CT);box(B4,[a-1.5,b,0],[b+1.5,b+1.5,4],CT);box(B4,[a-1.5,a,0],[a,b,4],CT);box(B4,[b,a,0],[b+1.5,b,4],CT)}
// beds 5 to 8: one deck tile each, 197.8 x 140.3 x 4 (slots and sled holes not drawn)
box(B5,[11,40,0],[208.8,180.3,4],BZ);
'''
TRY = r'''
try{
 const a=view('ca',560,372,0.78,64,22,[Wb/2+20,Db/2,118],M,null);let s='';
 s+=lead(a,[Wb*0.6,0,60],0,52,1)+lead(a,[-1.4,200,40],-26,36,2)+lead(a,[100,60,Hb+3],-30,-34,3)+lead(a,[300,Db-30,Hb+3],34,-34,4)+lead(a,[Wb-TW/2,0,TH-30],36,-6,5)+lead(a,[Wb-TW/2,TW/2,TH],30,-24,6)
   +lead(a,[60,-5,190],-40,-10,7)+lead(a,[90,Db-39,Hb+50],-70,30,9)+lead(a,[-3,85,214],-30,-6,12)+lead(a,[Wb+AW-10,AY0,50],34,10,13);
 svg('oa',560,372,s);
 const v1=view('c1',182,196,0.48,68,52,[110,104,4],B1,[0,0,220,220]);svg('o1',182,196,lead(v1,[20,120,7],-14,-14,7)+lead(v1,[210,80,3],16,-12,12));
 const v2=view('c2',182,196,0.48,68,52,[110,104,4],B2,[0,0,220,220]);svg('o2',182,196,lead(v2,[30,50,22],-18,-12,9)+lead(v2,[148,110,18],18,-8,10)+lead(v2,[160,178,1.6],18,-6,11));
 const v3=view('c3',182,196,0.48,68,52,[110,104,4],B3,[0,0,220,220]);svg('o3',182,196,lead(v3,[14,110,11],-16,-12,6)+lead(v3,[212,120,3],18,8,12));
 const v4=view('c4',182,196,0.48,68,52,[110,104,20],B4,[0,0,220,220]);svg('o4',182,196,lead(v4,[64,6.5,40],-18,-12,5));
 const v5=view('c5',182,196,0.48,68,52,[110,104,4],B5,[0,0,220,220]);svg('o5',182,196,lead(v5,[60,40,4],-18,-12,15));
 document.title='ok';
}catch(e){document.body.append(e.stack);document.title='error'}
'''
cards = ('<div class="card" style="left:0;top:0;width:562px;height:374px"><canvas id="ca"></canvas><h2>Assembled, from the south-west</h2><svg class="o" id="oa"></svg></div>'
         + ''.join(f'<div class="card" style="left:{x}px;top:384px;width:184px;height:198px"><canvas id="c{i}"></canvas><h2>{h}</h2><svg class="o" id="o{i}"></svg></div>'
                   for i, (x, h) in enumerate([(0, 'Bed 1: panel, frame'), (194, 'Bed 2: cooling tower'), (388, 'Bed 3: cap, grilles'), (582, 'Bed 4: tower'), (776, 'Beds 5 to 8: deck tile')], 1)))
html = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>brewery</title>' + css.replace('width:1100px;height:850px', 'width:960px;height:584px')
        + '</head><body>' + cards + '<script>const STL={};\n' + l1 + l3 + JS + l2 + TRY + '</script></body></html>')
out = os.path.join(D, 'brewery.html'); io.open(out, 'w', encoding='utf-8', newline='\n').write(html)
E = [r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', '--headless=new', '--no-first-run', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--hide-scrollbars',
     '--virtual-time-budget=30000', '--force-device-scale-factor=2', '--window-size=960,584', '--user-data-dir=' + os.path.join(tempfile.gettempdir(), f'kitt-brew-{os.getpid()}')]
url = 'file:///' + out.replace('\\', '/')
r = subprocess.run(E + ['--dump-dom', url], capture_output=True, timeout=120).stdout.decode('utf-8', 'replace')
m = re.search(r'<title>(.*?)</title>', r); print('title:', m[1] if m else '?')
if 'error' in (m[1] if m else ''): print(r[r.rfind('</script>'):][:1500])
png = os.path.join(D, 'brewery.png'); t0 = time.time()
subprocess.run(E + ['--screenshot=' + png, url], capture_output=True, timeout=120)
print('png', os.path.exists(png) and os.path.getmtime(png) > t0 - 1)
