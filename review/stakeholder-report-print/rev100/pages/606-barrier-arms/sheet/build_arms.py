# Barrier arm sheet for page 606, revised after the host's marks of 27 December on sample page 91:
#  - "THIS STUFF NEEDS TO BE ON THE EDGE SIDE SO PEOPLE CAN SEE IT": the whole scene is mirrored across the siding,
#    so arm, signal, lamps and equipment hut stand on the aisle side; the main track goes to the wall side.
#  - "SHOW INSIDE THIS": a second view with the equipment hut opened (servo, hub, spring, switches, wiring).
# Geometry and lamp code: arms_part_orig.html (study/signal-parts, 25 December), numbers from the barrier arms design.
# The signal masts of the original came from STL files that are not on disk; the signal is drawn here from boxes.
# Run: python build_arms.py, then python shot.py (Edge renders arms.html to arms.png).
import io, os
D = os.path.dirname(os.path.abspath(__file__)); R = lambda n: io.open(os.path.join(D, n), encoding='utf-8').read()
t = R('sheet_template.html'); b = R('block_part.html')
head = t[:t.index('<div class="card" id="A"')].replace('TURNOUT SIGNAL PARTS', 'BARRIER ARMS AT THE LIFTS').replace(
    'Example of the 3D-printed parts. Draft: nothing is printed or tested yet.', 'Proposed, not constructed or tested.').replace('signal parts, mock-up', 'barrier arms')
l1 = t[t.index('const TAU='):t.index('const A=[],B=[];')]
l2 = t[t.index('function view('):t.index('try{\n')]
l2 = 'let GZ=0;\n' + l2.replace('V.push(p[0],p[1],0,', 'V.push(p[0],p[1],GZ,').replace('LR=grid?95:100', 'LR=LRV')
l3 = b[b.index('function box(A,a,b,c)'):b.index('function cutput(')] + b[b.index('function tube(A,pts'):b.index('const lampsAt=')] + "\nconst DARK2=hex('#34363c');"
p = R('arms_part_orig.html')
def rep(a, c, n=1):
    global p
    assert p.count(a) == n, (p.count(a), a[:60]); p = p.replace(a, c)
# cards: large view as before; opened hut view wider; the rest of the page is drawn by page.py
i0 = p.index('<div class="card" style="left:30px;top:480px;width:310px'); i1 = p.index('<script>')
p = p[:i0] + ('<div class="card" style="left:30px;top:480px;width:640px;height:356px;overflow:hidden"><canvas id="cb"></canvas>'
              '<h2 style="z-index:2">Equipment Hut Opened: Front, End Wall and Roof Removed</h2><svg class="o" id="ob"></svg></div>\n') + p[i1:]
rep("<h2>Arm Down, Train Held at the Lift</h2>", "<h2>Arm Down, Train Held at the Lift, Seen from the Aisle</h2>")
# procedural signal (the STL masts are not available): base, mast 3 mm, two-head housing, red over red
rep("const signal=(A,x,y,lit)=>{const T=[];mastAt(T,0,2,'mast_high',52.5,lit);for(let i=0;i<T.length;i+=10)A.push(x-T[i+1],y+T[i],T[i+2],-T[i+4],T[i+3],T[i+5],T[i+6],T[i+7],T[i+8],T[i+9])};",
    "const signal=(A,x,y,lit)=>{box(A,[x-6,y-6,0],[x+6,y+6,3],CONC);tube(A,[[x,y,3],[x,y,52]],1.5,ALU,14);box(A,[x-4.5,y-4.5,50],[x+3,y+4.5,82],BKC);"
    "[[74,lit[0]],[58,lit[1]]].forEach(([z,c])=>{box(A,[x-7,y-3.6,z+2.8],[x-4.5,y+3.6,z+3.6],BKC);glow(A,()=>disc(A,x-4.6,y,z,2.6,'x',LIT[c],-1))})};")
# opened equipment hut: the solid bungalow of arm() is replaced when OPEN is set
rep("function arm(A,th,lit,blue){", "let OPEN=0;\nfunction arm(A,th,lit,blue){")
rep("const X=6,Y=73;box(A,[X-2,Y-2,0],[X+36,Y+32,1.6],CONC);box(A,[X,Y,1.6],[X+34,Y+30,33],ALU);",
    "const X=6,Y=73;box(A,[X-2,Y-2,0],[X+36,Y+32,1.6],CONC);if(OPEN){hutOpen(A,X,Y)}else{box(A,[X,Y,1.6],[X+34,Y+30,33],ALU);")
rep("box(A,[X-.5,Y+18,3],[X,Y+28,28],ALU2);box(A,[X-.9,Y+19.5,14.5],[X-.5,Y+20.5,17],BKC);for(let k=0;k<4;k++)box(A,[X-.8,Y+20.5,22+k*1.3],[X-.5,Y+26.5,22.6+k*1.3],BKC);",
    "box(A,[X-.5,Y+18,3],[X,Y+28,28],ALU2);box(A,[X-.9,Y+19.5,14.5],[X-.5,Y+20.5,17],BKC);for(let k=0;k<4;k++)box(A,[X-.8,Y+20.5,22+k*1.3],[X-.5,Y+26.5,22.6+k*1.3],BKC);}")
HUT = r"""
const SERVO=hex('#1d3f8f'),BRASS=hex('#c9a24a'),SWB=hex('#2b2c31'),WRD=hex('#c8102e'),WBR=hex('#6b3f22'),WOR=hex('#ff8a1f'),WBK=hex('#202124'),WWH=hex('#e8e8e8'),ENAM=hex('#b8742c');
function hutOpen(A,X,Y){const PZ0=PZ;
 // floor, wall toward the track, both end walls; the long wall toward the aisle and the roof are left off
 box(A,[X,Y,1.6],[X+34,Y+30,2.6],ALU2);box(A,[X,Y,2.6],[X+34,Y+1.2,33],ALU);box(A,[X,Y,2.6],[X+1.2,Y+30,33],ALU);box(A,[X-.3,Y+30-.3,2.6],[X+1.5,Y+30,33],ALU2);
 // servo AD002: body drawn 27 x 22 x 11 mm (one seller listing, not verified), output shaft along the pivot axis
 box(A,[X+6.2,Y+4,PZ0-5.5],[X+32.6,Y+26,PZ0+5.5],SERVO);box(A,[X+6.2,Y+1.4,PZ0-1],[X+8.2,Y+28.6,PZ0+1],SERVO);box(A,[X+30.6,Y+1.4,PZ0-1],[X+32.6,Y+28.6,PZ0+1],SERVO);
 tube(A,[[X+6.2,PY,PZ0],[X+4.6,PY,PZ0]],2.6,WWH,16);tube(A,[[X+4.6,PY,PZ0],[-2,PY,PZ0]],1.2,STEEL,12);
 // soft spring between servo horn and hub: the servo lowers the arm through it
 {const H=[];for(let k=0;k<=48;k++){const q=k/48*TAU*3.5;H.push([X+4.4-k/48*2.2,PY+2.6*Math.cos(q),PZ0+2.6*Math.sin(q)])}tube(A,H,.35,BRASS,6)}
 // hub with switch cams, 20 mm diameter x 12 mm, on the shaft; the cam lobe works the two switches
 tube(A,[[-2,PY,PZ0],[X+2.2,PY,PZ0]],10,hex('#d7dade'),30);disc(A,X+2.2,PY,PZ0,10,'x',hex('#d7dade'),1);
 box(A,[X-2,PY-2,PZ0+9.4],[X+2.2,PY+2,PZ0+11.4],hex('#aab0b8'));
 // UP switch above the hub, DOWN switch at its side; type and size not set
 box(A,[X+.4,PY-4,PZ0+12.2],[X+5.8,PY+4,PZ0+17.4],SWB);box(A,[X+1.4,PY-3,PZ0+11.2],[X+4.8,PY+3,PZ0+12.2],WWH);
 box(A,[X+.4,PY-17.6,PZ0-3],[X+5.8,PY-12.4,PZ0+5],SWB);box(A,[X+1.4,PY-12.4,PZ0-2],[X+4.8,PY-11.2,PZ0+4],WWH);
 // cables to the hole in the floor, then under the shelf to the zone node
 const hx=X+27,hy=Y+15;box(A,[hx-3,hy-3,2.6],[hx+3,hy+3,2.7],hex('#111214'));
 [[WBR,-1.2],[WRD,0],[WOR,1.2]].forEach(([c,o])=>tube(A,[[X+32.6,PY+o,PZ0-3],[X+33.6,PY+o,PZ0-6],[hx+3,hy+o,6],[hx+o,hy,2.6]],.55,c,8));
 [[WBK,-.7],[WWH,.7]].forEach(([c,o])=>{tube(A,[[X+5.8,PY+o,PZ0+16],[X+12,PY+o,PZ0+16],[hx-2,hy+o+2,PZ0+14],[hx-2,hy+o,8],[hx-1,hy+o,2.6]],.45,c,8);
  tube(A,[[X+5.8,PY-15+o,PZ0+1],[X+12,PY-15+o,PZ0-4],[hx-2,hy-3+o,6],[hx-1,hy-1+o,2.6]],.45,c,8)});
 // lamp wires: enamelled, along the blade into the hub
 for(const o of [-.5,0,.5])tube(A,[[-0.2,PY-14,PZ0+o],[-0.2,PY-9.6,PZ0+o],[X-1,PY-6,PZ0-6+o],[hx-2,hy-4,6],[hx,hy-1,2.6]],.18,ENAM,6)}
"""
rep("/*LIB2*/", HUT + "/*LIB2*/")
# mirror the large scene across the siding: arm side becomes the aisle side (the camera side, -y)
rep("const B=[];shelf(B,-62,62);", "for(let i=0;i<A.length;i+=10){A[i+1]=-A[i+1];A[i+4]=-A[i+4]}\nconst B=[];shelf(B,-62,62);")
i0 = p.index("{const n=B.length;arm(B,85,[0,0,0],0);"); i1 = p.index('\ntry{')
p = p[:i0] + ("{OPEN=1;arm(B,0,[1,1,0],1);OPEN=0;for(let i=0;i<B.length;i+=10){B[i+1]=-B[i+1];B[i+4]=-B[i+4]}}") + p[i1:]
rep("GZ=-13;const a=view('ca',1038,390,2.12,35,16.5,[42,10,46],A,null);",
    "GZ=-13;const a0=view('ca',1038,390,2.12,35,16.5,[42,-10,46],A,null),a=p=>a0([p[0],-p[1],p[2]]);")
rep("s+=T3(a,[CUT-3,86,37.6],[0,-1,0],[0,0,-1],'STOP.',7.4,'#17181c')+T3(a,[CUT-3,86,29.6],[0,-1,0],[0,0,-1],'DEAD RAIL',6.4,'#17181c');",
    "s+=T3(a0,[CUT-3,-86,37.6],[0,-1,0],[0,0,-1],'STOP.',7.4,'#17181c')+T3(a0,[CUT-3,-86,29.6],[0,-1,0],[0,0,-1],'DEAD RAIL',6.4,'#17181c');")
rep("s+=canName(a,CAR-61,0,52.2);", "s+=canName(a0,CAR-61,0,52.2);")
rep("const K=[['Signal, one per arm: red over red, stop'],['Sign at the rail cut'],['Rail cut: dead track starts here'],['Blue lamp: train held, track dead'],['Mast and dummy housing'],['Counterweight, dummy'],['Equipment hut: servo, switches'],['Clear shield: protects fingers'],['Neck: bends if a train hits the arm'],['Red arm lamps: tip lamp steady'],['Light beam: senses blade or train'],['Catch tray for a knocked can'],['Beer car with a can, at the lift'],['Amber lamp: lift moving, hands clear'],['Main track, 61 mm (2.4 in) centres']];",
    "const K=[['Signal, one per arm: red over red = stop'],['Sign at the rail cut: STOP. DEAD RAIL'],['Rail cut: dead rails start here'],['Blue lamp: train held, rails dead'],['Mast and dummy mechanism'],['Counterweight, dummy'],['Equipment hut: servo and switches'],['Clear shield, r 45 mm: no finger at the pivot'],['Bending neck: blade gives way to a train'],['Red arm lamps: tip steady, others alternate'],['Light beam under the blade'],['Catch tray, edges 12 mm high'],['Beer car with a can, at the lift'],['Amber lamp: machine moving, hands out'],['Main track, 61 mm (2.4 in) centres; side as drawn, TBC']];")
rep("s+=tx(236,23.6,'Location A. Track shortened at the shelf gaps, true lengths on the next page.','start',13);",
    "s+=tx(400,23.6,'Location A. Track shortened at the shelf gaps.','start',13);")
# Fable check of 27 December: bubble 2 off the sign face (leader to the sign edge); bubble 11 on the beam post under the blade, not on the signal
rep("at([CUT+4,38,112],1,20,-24);at([CUT-3,102,40],2,-24,-14);", "at([CUT+4,46,80],1,-30,-30);at([CUT-3,102,40],2,22,34);")
rep("at([-3.4,-36,12],11,30,18);", "at([3.4,36,12],11,26,12);")
rep("at([-9,82,64],4,2,-34);", "at([-9,82,64],4,-46,-30);")
rep("at([0,60,56],8,40,-34);", "at([0,60,56],8,34,-58);")
rep("at([140,-14,16],13,-22,26);", "at([270,-14,22],13,24,30);")
rep("at([225,-61,4],15,22,26);", "at([-150,-61,4],15,-26,22);")
rep("const l=i<10,x=l?25:808,", "const l=i<10,x=l?25:735,")
# opened hut view
i0 = p.index(" GZ=-13;LRV=170;const b=view('cb'"); i1 = p.index(" svg('ob',308,334,t);")
p = p[:i0] + r""" GZ=-13;LRV=120;const b0=view('cb',638,354,5.4,118,26,[20,-86,16],B,null),b=p=>b0([p[0],-p[1],p[2]]);let t='<rect x="0" y="0" width="638" height="34" fill="#f7f7f9" fill-opacity=".94"/>';
 const X=6,Y=73,lb=(p,x,y,h,sub,al)=>{const q=b(p),e=al==='start'?-4:4;return `<path d="M${q[0]} ${q[1]}L${x+e} ${y}" stroke="#0000dd" stroke-width="1.2" fill="none"/><circle cx="${q[0]}" cy="${q[1]}" r="2.2" fill="#0000dd"/>`+tx(x,y+5,h,al,15.5,600)+(sub?tx(x,y+23,sub,al,14.5):'')};
 t+=lb([X+20,Y+4,PZ+5.5],448,70,'Servo AD002','lifts the arm directly','start');
 t+=lb([X+3.3,PY+2.6,PZ+2],448,128,'Soft spring, 6 to 17 mN&#183;m','the servo lowers the arm','start');
 t+=lb([X+33.4,PY,PZ-5],448,186,'Servo plug 3-pin, 22 AWG','switches: 24 AWG cables','start');
 t+=lb([X+27,Y+15,2.6],448,296,'Floor hole: cables down','to the zone node, 1 m max.','start');
 t+=lb([X+3,PY,PZ+17],214,62,'UP switch, from 75 degrees','rails live only if both are up','end');
 t+=lb([X+3,PY-15,PZ+4],214,130,'DOWN switch, below 3 degrees','proves the arm down','end');
 t+=lb([X+2.2,PY+3,PZ-8],214,214,'Hub, 20 dia. x 12 mm','switch cams, stops','end');
 t+=lb([X+10,PY-4,5],214,296,'Lamp wires, 38 AWG','enamelled, along the blade','end');"""+"\n" + p[i1:]
rep(" svg('ob',308,334,t);", " svg('ob',638,354,t);")
io.open(os.path.join(D, 'arms.html'), 'w', encoding='utf-8', newline='\n').write(head + p.replace('/*STL*/', '').replace('/*LIB1*/', l1).replace('/*LIB2*/', l2).replace('/*LIB3*/', l3).replace('/*TOWER*/', R('tower.js')).replace('/*CAN*/', R('can.js')))
print('arms.html written')
