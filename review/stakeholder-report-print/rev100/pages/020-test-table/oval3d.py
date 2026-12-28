# 3D view of the test oval as it stands. Geometry: plan on main, kitt/layouts/oval-4x8 (README.md and track-plan.svg,
# 6 px = 1 in): table 4 x 8 ft (1.22 x 2.44 m); curves 22 in (559 mm) radius, curve centres 46 in (1168 mm) apart,
# about 2 in (51 mm) from the table edge; bypasses inside at 2 in centres; turnouts about 9 to 10 in long;
# cuts at x = 37 in and 59 in from the west edge (940 and 1499 mm). Colours: district of the test oval draft (OV 2.2).
import os, runpy
g = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build3d.py'))
SCENE = r'''
const A=[],PLY=hex('#e2c394'),EDGE=hex('#cdb07f'),CM=hex('#2e9e57'),A1=hex('#3f5bff'),A2=hex('#c48a2a'),PG=hex('#9a9ca3'),SRV=hex('#2b2d33'),RED=hex('#ff2a36'),SPOT=hex('#2f6bff');
box(A,[0,0,-19],[2440,1220,0],PLY);
const R=559,cw=636,ce=1804,yn=1169,ys=51,yc=610,X1=940,X2=1499;
// curves (CS-MAIN) with the turnout zones up to the cuts
track(A,path(X1,yn,Math.PI,[['S',X1-cw],['A',R,180],['S',X1-cw]]),CM);
track(A,path(X2,ys,0,[['S',ce-X2],['A',R,180],['S',ce-X2]]),CM);
// thrown legs: S-curve 51 mm over 229 mm, from 51 mm past the curve end (track-plan.svg)
const sc=[['A',270,-25.1],['A',270,25.1]],sc2=[['A',270,25.1],['A',270,-25.1]];
const legN1=path(cw+51,yn,0,sc),legN2=path(ce-51,yn,Math.PI,sc2),legS1=path(cw+51,ys,0,sc2),legS2=path(ce-51,ys,Math.PI,sc);
for(const P of [legN1,legN2,legS1,legS2])track(A,P,CM);
const xe1=cw+51+229;
track(A,path(xe1,yn-51,0,[['S',X1-xe1]]),CM);track(A,path(ce-51-229,yn-51,Math.PI,[['S',ce-51-229-X2]]),CM);
track(A,path(xe1,ys+51,0,[['S',X1-xe1]]),CM);track(A,path(ce-51-229,ys+51,Math.PI,[['S',ce-51-229-X2]]),CM);
// straights between the cuts
const B3=path(X1,yn,0,[['S',X2-X1]]),B4=path(X1,yn-51,0,[['S',X2-X1]]),B5=path(X1,ys,0,[['S',X2-X1]]),B6=path(X1,ys+51,0,[['S',X2-X1]]);
track(A,B3,A1);track(A,B4,A1);track(A,B5,A2);track(A,B6,A2);
// programming track, 1 ft at the table centre
track(A,path(1067,yc,0,[['S',305]]),PG);
// cuts in both rails: 8 places
for(const P of [B3,B4,B5,B6]){gap(A,P,0,RED);gap(A,P,P.length-1,RED)}
// servos glued beside the track at each turnout, arm up
for(const [x,y] of [[cw+70,yn+26],[ce-70,yn+26],[ce-70,ys-26],[cw+70,ys-26]])box(A,[x-12,y-6,0],[x+12,y+6,22],SRV);
// loading and delivery spot on the north bypass B4
{const n=A.length;ribbon(A,path(1140,yn-51-30,0,[['S',140]]),8,0,1.5,SPOT);for(let i=n+9;i<A.length;i+=10)A[i]=1}
GZ=-700;const a=view('ca',W,H,SC,AZ,EL,[1235,610,-60],A,null);let s='';const L=(p,dx,dy,n)=>{s+=lead(a,p,dx,dy,n)};
L([90,1150,0],-30,-30,1);L([cw+51,yn,8],-40,-40,2);L([ce-51,ys,8],40,40,2);L([cw+70,yn+26,22],30,-40,3);L([X1,yn,10],-10,-46,4);L([X2,ys+51,10],30,52,4);
L([cw-R,yc,6],-34,10,5);L([1220,yn,6],26,-38,6);L([1300,ys,6],30,48,7);L([1220,yc,6],0,-36,8);L([1210,yn-81,2],-40,-70,9);
svg('oa',W,H,s);
'''
def build(png, w=980, h=470, sc=0.345, az=62, el=34):
    g['render'](f'const W={w},H={h},SC={sc},AZ={az},EL={el};' + SCENE, png, w, h)
if __name__ == '__main__':
    build(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'oval3d.png'))
