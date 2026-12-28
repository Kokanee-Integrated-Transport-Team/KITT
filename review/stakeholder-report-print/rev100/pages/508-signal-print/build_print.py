# Builds print.html: the print beds of one turnout's signal masts and one block light fixture, drawn with the
# drawing code of the signal parts sheet (sheet_template.html, copied here). STL files were exported in this folder with
# OpenSCAD from turnout_signal_masts.scad and block_lights.scad (copies of the 25 December drafts), part by part, in print pose.
# Each part is moved so that its lowest corner sits on the bed at the layout point; sizes are the STL bounding boxes.
import base64, io, json, os, re, struct, subprocess, sys, tempfile, time
D = os.path.dirname(os.path.abspath(__file__))

def stl(n):
    t = io.open(os.path.join(D, 'stl', n + '.stl'), encoding='utf-8').read()
    v = [float(x) for x in re.findall(r'vertex\s+(\S+)\s+(\S+)\s+(\S+)', t) for x in x]
    lo = [min(v[a::3]) for a in range(3)]; hi = [max(v[a::3]) for a in range(3)]
    v = [x - lo[i % 3] for i, x in enumerate(v)]
    return base64.b64encode(struct.pack('<%df' % len(v), *v)).decode(), [round(h - l, 1) for h, l in zip(hi, lo)]

P = ['housing1', 'housing2', 'cover1', 'cover2', 'mast_high', 'mast_low', 'foot', 'base', 'a_plate', 'bl_head', 'bl_cover', 'bl_sign', 'bl_case']
S, SZ = {}, {}
for n in P: S[n], SZ[n] = stl(n)
json.dump(SZ, io.open(os.path.join(D, 'sizes.json'), 'w'), indent=1)
for n in P: print('%-10s %5.1f x %5.1f x %5.1f mm' % (n, *SZ[n]))

t = io.open(os.path.join(D, 'sheet_template.html'), encoding='utf-8').read()
l1 = t[t.index('const TAU='):t.index('const A=[],B=[];')]; l2 = t[t.index('function view('):t.index('try{\n')]
head = t[:t.index('<h1>')]
body = '''<h1>PRINT BEDS</h1>
<div class="card" style="left:20px;top:20px;width:520px;height:400px"><canvas id="ca"></canvas><svg class="o" id="oa"></svg></div>
<div class="card" style="left:560px;top:20px;width:520px;height:400px"><canvas id="cb"></canvas><svg class="o" id="ob"></svg></div>
<script>
const STL={%s};
%s
const A=[],B=[];
// signal masts for one turnout, bed 150 x 110 mm
const SA=[['base',8,8],['base',30,8],['base',52,8],['housing2',78,8],['housing1',94,8],['housing1',94,42],['cover2',110,8],['cover1',124,8],['cover1',124,42],
 ['foot',8,58],['foot',30,58],['foot',52,58],['mast_high',82,76],['mast_high',94,76],['mast_low',106,76],['a_plate',120,80]];
for(const [q,x,y] of SA)put(A,q,[x,y,0],q.startsWith('housing')||q.startsWith('cover')?BLK:q==='a_plate'?WHT:GRY);
// block light fixture, bed 120 x 70 mm
const SB=[['bl_head',8,8],['bl_cover',8,34],['bl_sign',8,52],['bl_case',76,8],['base',100,8],['mast_low',84,50]];
for(const [q,x,y] of SB)put(B,q,[x,y,0],q==='bl_head'||q==='bl_cover'?BLK:q==='bl_sign'?WHT:GRY);
%s
try{
 const a=view('ca',518,398,2.9,68,50,[72,52,12],A,[0,0,150,110]);let s='';
 s+=lead(a,[83,12,13],-30,-14,1)+lead(a,[98,12,13],-6,-26,2)+lead(a,[114,12,2],10,-24,3)+lead(a,[84,78,52],-24,-6,4)+lead(a,[16,22,6],-26,10,5)+lead(a,[16,70,15],-26,-8,6)+lead(a,[124,84,4],16,-10,7);
 svg('oa',518,398,s);
 const b=view('cb',518,398,3.4,68,50,[60,36,8],B,[0,0,120,70]);let u='';
 u+=lead(b,[38,14,13],-20,-24,1)+lead(b,[38,38,2],-30,-8,2)+lead(b,[27,56,1],-30,4,3)+lead(b,[85,20,15],18,-22,4)+lead(b,[108,30,6],20,-6,5)+lead(b,[86,52,23],-20,-16,6);
 svg('ob',518,398,u);document.title='ok';
}catch(e){document.body.append(e.stack);document.title='error'}
</script></body></html>''' % (','.join("%s:'%s'" % (n, S[n]) for n in P), l1, l2)
out = os.path.join(D, 'print.html'); io.open(out, 'w', encoding='utf-8', newline='\n').write(head + body.replace('<h1>PRINT BEDS</h1>', ''))
png = os.path.join(D, 'print.png')
E = [r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', '--headless=new', '--hide-scrollbars', '--force-device-scale-factor=2', '--window-size=1100,440',
     '--virtual-time-budget=20000', '--user-data-dir=' + os.path.join(tempfile.gettempdir(), 'kitt-508-%d' % os.getpid()), '--screenshot=' + png, 'file:///' + out.replace('\\', '/')]
t0 = time.time(); subprocess.run(E, capture_output=True, timeout=120)
print('print.png', 'drawn' if os.path.exists(png) and os.path.getmtime(png) > t0 else 'NOT DRAWN')
