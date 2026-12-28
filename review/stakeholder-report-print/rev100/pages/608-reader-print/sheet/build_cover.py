# Tag reader cover sheet for page 608: exploded view and print bed, drawn from reader_cover.scad (copied here, unchanged).
# Every size below is computed from the .scad parameters; nothing else is assumed. Run: python build_cover.py; python ../../606-barrier-arms/sheet/shot.py
import io, os
D = os.path.dirname(os.path.abspath(__file__)); R = lambda n: io.open(os.path.join(D, n), encoding='utf-8').read()
t = R('sheet_template.html'); b = R('block_part.html')
# .scad parameters
board, gap, wall, floor_t, lid_t, cable_w = (42.7, 40.4, 4.0), 0.5, 1.6, 1.0, 1.0, 8
in_ = (board[0] + 2 * gap, board[1] + 2 * gap); out = (in_[0] + 2 * wall, in_[1] + 2 * wall); h_in = board[2] + gap
SIZE = dict(out_x=round(out[0], 1), out_y=round(out[1], 1), tray_h=round(floor_t + h_in, 1), lid_h=round(lid_t + 1.6, 1), box_h=round(floor_t + h_in + lid_t, 1),
            notch=cable_w, notch_x=round(in_[0] / 4, 2), tab_x=round(in_[0] / 2 - 0.7, 2), lid_offset=round(out[0] + 6, 1))
head = t[:t.index('<div class="card" id="A"')].replace('TURNOUT SIGNAL PARTS', 'TAG READER COVER').replace(
    'Example of the 3D-printed parts. Draft: nothing is printed or tested yet.', 'From reader_cover.scad. Draft, nothing printed.').replace('signal parts, mock-up', 'reader cover')
l1 = t[t.index('const TAU='):t.index('const A=[],B=[];')]
l2 = 'let GZ=0;\n' + t[t.index('function view('):t.index('try{\n')].replace('V.push(p[0],p[1],0,', 'V.push(p[0],p[1],GZ,')
l3 = b[b.index('function box(A,a,b,c)'):b.index('function cutput(')] + b[b.index('function tube(A,pts'):b.index('const lampsAt=')]
body = '''<div class="card" style="left:30px;top:84px;width:520px;height:420px;overflow:hidden"><canvas id="ca"></canvas><h2 style="z-index:2">Exploded: Tray, Reader Board, Lid</h2><svg class="o" id="oa"></svg></div>
<div class="card" style="left:560px;top:84px;width:510px;height:420px;overflow:hidden"><canvas id="cb"></canvas><h2 style="z-index:2">Print Bed: Three Readers' Sets</h2><p style="z-index:2;top:32px">Grid: 10 mm (0.4 in).</p><svg class="o" id="ob"></svg></div>
<script>
const STL={};
/*LIB1*/
/*LIB3*/
const P=%s;
const PLA=hex('#e9e6dc'),PLA2=hex('#d6d2c4'),PCB2=hex('#1f6b45'),CU=hex('#c98a3a'),CHIP=hex('#1b1c20'),PIN=hex('#c9c9c9'),CAB=hex('#2b2c31');
const disc=(A,x,y,z,r,c,s=1)=>{const n=24;for(let i=0;i<n;i++){const a=TAU*i/n,b=TAU*(i+1)/n;for(const q of [[x,y,z],[x+r*Math.cos(a),y+r*Math.sin(a),z],[x+r*Math.cos(b),y+r*Math.sin(b),z]])A.push(...q,0,0,s,...c,0)}};
// rounded plate: centre (cx,cy), size sx x sy, corner radius r, from z0 to z1
const rr=(A,cx,cy,sx,sy,r,z0,z1,c)=>{box(A,[cx-sx/2+r,cy-sy/2,z0],[cx+sx/2-r,cy+sy/2,z1],c);box(A,[cx-sx/2,cy-sy/2+r,z0],[cx+sx/2,cy+sy/2-r,z1],c);
 for(const [dx,dy] of [[-1,-1],[1,-1],[1,1],[-1,1]]){const x=cx+dx*(sx/2-r),y=cy+dy*(sy/2-r);tube(A,[[x,y,z0],[x,y,z1]],r,c,16);disc(A,x,y,z1,r,c,1);disc(A,x,y,z0,r,c,-1)}};
const OX=P.out_x,OY=P.out_y,IX=OX-3.2,IY=OY-3.2;
// tray: floor 1.0, walls 1.6 up to 5.5, cable notch 8 mm in the -y wall at x = +in/4
function tray(A,cx,cy,z){rr(A,cx,cy,OX,OY,2,z,z+1,PLA);const H=z+P.tray_h,w=1.6,n0=cx+P.notch_x-P.notch/2,n1=cx+P.notch_x+P.notch/2;
 box(A,[cx-OX/2+1.5,cy+OY/2-w,z+1],[cx+OX/2-1.5,cy+OY/2,H],PLA);box(A,[cx-OX/2,cy-OY/2+1.5,z+1],[cx-OX/2+w,cy+OY/2-1.5,H],PLA);box(A,[cx+OX/2-w,cy-OY/2+1.5,z+1],[cx+OX/2,cy+OY/2-1.5,H],PLA);
 box(A,[cx-OX/2+1.5,cy-OY/2,z+1],[n0,cy-OY/2+w,H],PLA);box(A,[n1,cy-OY/2,z+1],[cx+OX/2-1.5,cy-OY/2+w,H],PLA);
 for(const [dx,dy] of [[-1,-1],[1,-1],[1,1],[-1,1]]){const x=cx+dx*(OX/2-2),y=cy+dy*(OY/2-2);tube(A,[[x,y,z+1],[x,y,H]],2,PLA,16);disc(A,x,y,H,2,PLA,1)}
 box(A,[cx-OX/2+w,cy-OY/2+w,z+1],[cx+OX/2-w,cy+OY/2-w,z+1.02],PLA2)}
// lid: plate 1.0 with two clip tabs 1.0 x 11 x 1.6 and beads; s=1 tabs up (print), s=-1 tabs down (assembled)
function lid(A,cx,cy,z,s){const z1=s>0?z+1:z,zt=s>0?z+1:z-1.6;rr(A,cx,cy,OX,OY,2,s>0?z:z,z+1,PLA);
 for(const d of [-1,1]){const x=cx+d*P.tab_x;box(A,[x-.5,cy-5.5,s>0?z+1:z-1.6],[x+.5,cy+5.5,s>0?z+2.6:z],PLA);const zb=s>0?z+2.2:z-1.2;tube(A,[[x+d*.45,cy-5.5,zb],[x+d*.45,cy+5.5,zb]],.45,PLA,10)}}
// reader board as given in the .scad (42.7 x 40.4 x 4.0 envelope): board, antenna loop, chip, four header pins
function pcb(A,cx,cy,z){box(A,[cx-21.35,cy-20.2,z],[cx+21.35,cy+20.2,z+1.6],PCB2);for(const k of [0,1.6,3.2])box(A,[cx-19+k,cy-18+k,z+1.6],[cx+3-k,cy+18-k,z+1.75],CU),box(A,[cx-17.6+k,cy-16.6+k,z+1.6],[cx+1.6-k,cy+16.6-k,z+1.76],PCB2);
 box(A,[cx+8,cy-4,z+1.6],[cx+15,cy+3,z+2.8],CHIP);for(let i=0;i<4;i++)box(A,[cx+18.6,cy-5.4+i*2.54,z+1.6],[cx+19.4,cy-4.6+i*2.54,z+4],PIN)}
const A=[],B=[];
tray(A,0,0,0);pcb(A,0,0,16);lid(A,0,0,38,-1);
tube(A,[[P.notch_x,-OY/2+1,3],[P.notch_x,-OY/2-6,2.5],[P.notch_x,-OY/2-26,1.5]],2.2,CAB,12);
for(let i=0;i<3;i++){const y=i*(OY+6);tray(B,OX/2,y,0);lid(B,OX/2+P.lid_offset,y,0,1)}
/*LIB2*/
try{
 const a=view('ca',518,418,4.6,58,32,[16,-16,16],A,null);let s='';
 const lb=(p,x,y,h,sub,al)=>{const q=a(p),e=al==='start'?-4:4;s+=`<path d="M${q[0]} ${q[1]}L${x+e} ${y}" stroke="#0000dd" stroke-width="1.2" fill="none"/><circle cx="${q[0]}" cy="${q[1]}" r="2.2" fill="#0000dd"/>`+tx(x,y+5,h,al,14.5,600)+(sub?tx(x,y+22,sub,al,13.5):'')};
 lb([OX/2-6,OY/2-6,39],300,70,'Lid, 1.0 mm plate','clip tabs and beads, no screws','start');
 lb([4,-16,17.7],300,160,'PN532 V3 reader board','42.7 x 40.4 x 4.0 mm, not verified','start');
 lb([-OX/2+3,-OY/2,2.5],112,378,'Tray: floor 1.0, wall 1.6 mm','0.5 mm free on every side','start');
 lb([P.notch_x+3.2,-OY/2+0.8,5.2],336,350,'Cable notch, 8 mm','reader lead to the node','start');
 svg('oa',518,418,s);
 const b=view('cb',508,418,2.7,-64,48,[50,48,4],B,[-4,-28,104,126]);let t='';
 const nb=(p,dx,dy,n)=>{const q=b(p);t+=`<path d="M${q[0]} ${q[1]}L${q[0]+dx} ${q[1]+dy}" stroke="#0000dd" stroke-width="1.2"/>`+num([q[0]+dx,q[1]+dy],n)};
 nb([OX/2-12,2*(OY+6)+10,5.5],-26,-22,1);nb([OX/2+P.lid_offset+P.tab_x,2*(OY+6),2.6],22,-24,2);
 svg('ob',508,418,t);document.title='ok'}catch(e){document.body.append(e.stack);document.title='error'}
</script></body></html>''' % str(SIZE).replace("'", '')
io.open(os.path.join(D, 'cover.html'), 'w', encoding='utf-8', newline='\n').write(head + body.replace('/*LIB1*/', l1).replace('/*LIB2*/', l2).replace('/*LIB3*/', l3))
print('cover.html written', SIZE)
