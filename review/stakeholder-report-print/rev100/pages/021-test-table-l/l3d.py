# 3D view of the proposed L-shaped second test layout (host proposal, 27 December). Uses the drawing code of
# ../020-test-table/build3d.py. Nothing here is sized by a source: bench sizes, track positions and lengths are
# proposed, to be set. Only the 610 mm (24 in) curve radius (host, 27 December) and the 61 mm track spacing are given.
import os, runpy
g = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '020-test-table', 'build3d.py'))
SCENE = r'''
const A=[],PLY=hex('#e2c394'),FR=hex('#b7966a'),TR=hex('#2e9e57'),RV=hex('#3f5bff'),PG=hex('#9a9ca3'),RED=hex('#ff2a36'),WALL=hex('#eceae4'),MOCK=hex('#8d929c'),HT=hex('#3f5bff');
// bench work: L-shaped top on an open frame with legs
box(A,[0,0,-12],[4000,1600,0],PLY);box(A,[2300,1600,-12],[4000,3700,0],PLY);
for(const [x0,y0,x1,y1] of [[0,0,4000,1600],[2300,1600,4000,3700]]){box(A,[x0,y0,-110],[x1,y0+20,-12],FR);box(A,[x0,y1-20,-110],[x1,y1,-12],FR);box(A,[x0,y0,-110],[x0+20,y1,-12],FR);box(A,[x1-20,y0,-110],[x1,y1,-12],FR)}
for(const [x,y] of [[30,30],[30,1540],[1300,30],[1300,1540],[2330,30],[2330,1540],[3940,30],[3940,1540],[2330,2600],[3940,2600],[2330,3640],[3940,3640]])box(A,[x,y,-760],[x+30,y+30,-110],FR);
// main loop, 610 mm curves
const LOOP=path(700,150,0,[['S',2450],['A',610,90],['S',2140],['A',610,180],['S',920],['A',610,-90],['S',1230],['A',610,180]]);track(A,LOOP,TR);
// turning track: S-curve from the east side to the west side of leg 2, a reversing section, cut at both ends
const TT=path(3760,1300,Math.PI/2,[['A',610,90],['A',610,-90]]);track(A,TT,RV);const G2=(P,i)=>{const [x,y,h]=P[i];const n=A.length;ribbon(A,[[x-Math.cos(h)*9,y-Math.sin(h)*9,h],[x+Math.cos(h)*9,y+Math.sin(h)*9,h]],80,7,16,RED);for(let k=n+9;k<A.length;k+=10)A[k]=1};G2(TT,6);G2(TT,TT.length-7);
// passing siding on the south side of leg 1, 61 mm spacing
const PS=path(1200,150,0,[['A',1396,12],['A',1396,-12],['S',640],['A',1396,-12],['A',1396,12]]);track(A,PS,TR);
// loading siding with a stand-in for the loading lift at A
const LS=path(1800,1370,Math.PI,[['A',1396,-12],['A',1396,12],['S',400]]);track(A,LS,TR);
box(A,[800,1462,0],[940,1580,320],MOCK);
// programming track, on its own
track(A,path(1450,760,0,[['S',500]]),PG);
// wall hatch mock-up across the east side of leg 2, panel open
box(A,[3560,2090,0],[3715,2110,320],WALL);box(A,[3805,2090,0],[3980,2110,320],WALL);box(A,[3715,2090,130],[3805,2110,320],WALL);
box(A,[3805,2068,0],[3890,2086,128],HT);
// unloader and wall lift stand-ins beyond the wall
box(A,[3800,2330,0],[3880,2430,90],MOCK);box(A,[3890,2300,0],[3985,2460,420],MOCK);
GZ=-760;const a=view('ca',W,H,SC,AZ,EL,[2150,1650,-150],A,null);let s='';const L=(p,dx,dy,n)=>{s+=lead(a,p,dx,dy,n)};
L([300,40,0],-30,24,1);L([90,760,6],-34,-10,2);L([3150,1910,6],-30,-44,3);L([2100,211,6],10,44,4);L([870,1520,320],-20,-36,5);L([3760,2100,320],30,-40,6);L([3940,2380,420],34,-30,7);L([1700,760,6],20,-40,8);
svg('oa',W,H,s);
'''
def build(png, w=980, h=560, sc=0.152, az=52, el=36):
    g['render'](f'const W={w},H={h},SC={sc},AZ={az},EL={el};' + SCENE, png, w, h)
if __name__ == '__main__':
    build(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'l3d.png'))
