"""geo_new.py: lengths, smallest radii and crossings of the new pieces TB, TS, CO, SC (paper only)."""
import sys,math
sys.path.insert(0,'C:/Users/Matthew/Ron/out-2026-12-24/turning')
from final_check import flat,ln,minrad
M=36.1
def bez(d): return flat(d)
P={'N2 west':'M852 296 H796','NX':'M891.4 264 Q891.4 296 862 296 H852','TB':'M852 296 A39.4 39.4 0 0 1 891.4 335.4','TC':'M725 296 H852 A39.4 39.4 0 0 1 891.4 335.4',
'SC (track helper)':'M725 296 H861.4 A30 30 0 0 1 891.4 326 V330','SC new curve only':'M861.4 296 A30 30 0 0 1 891.4 326 V330','CO':'M608 296 H612 C627 296 637 308 652 308 H869.4 A22 22 0 0 1 891.4 330',
'E1 today':'M891.4 264 V330','E1 with TB':'M891.4 264 V335.4','CR today':'M891.4 330 C891.4 340 871 343 871 353 V361 C871 371 891.4 374 891.4 384',
'S1 today':'M891.4 440 V450 Q891.4 469.8 871 469.8 H586','S1 TB':'M891.4 445.4 V450 Q891.4 469.8 871 469.8 H586','S1 TS':'M891.4 440 V450 Q891.4 469.8 871 469.8 H592','WLOW today':'M586 469.8 Q568 469.8 568 452 V446','WLOW TS':'M592 469.8 A24 24 0 0 1 568 446',
'ARRS today':'M586 469.8 H566 Q546 469.8 546 490 V501 Q546 527 522 527 Q496.5 527 496.5 501 V414.8 Q496.5 386.2 468 386.2 H452','ARA':'M592 469.8 A24 24 0 0 0 568 493.8 V500','ARRS TS':'M568 500 A35.75 35.75 0 0 1 496.5 500 V414.8 Q496.5 386.2 468 386.2 H452','TSL':'M568 446 V500','WS':'M568 352 V500',
'S2 TB':'M891.4 445.4 V458.6 A20.2 20.2 0 0 1 871.2 478.8 H616 C603 478.8 599 469.8 586 469.8','S2 TS':'M891.4 440 V458.6 A20.2 20.2 0 0 1 871.2 478.8 H622 C609 478.8 605 469.8 592 469.8'}
F={k:bez(v) for k,v in P.items()}
for k,v in F.items(): r=minrad(v); print('%-20s %6.1f units %5.2f m, radius %s'%(k,ln(v),ln(v)/M,'straight' if r>1e4 else '%.2f m (%.0f in)'%(r/M,r/M*39.37)))
def cross(a,b):
    o=[]
    for p,q in zip(a,a[1:]):
        for r,s in zip(b,b[1:]):
            if max(p[0],q[0])<min(r[0],s[0]) or max(r[0],s[0])<min(p[0],q[0]) or max(p[1],q[1])<min(r[1],s[1]) or max(r[1],s[1])<min(p[1],q[1]): continue
            d=(q[0]-p[0])*(s[1]-r[1])-(q[1]-p[1])*(s[0]-r[0])
            if abs(d)<1e-9: continue
            t=((r[0]-p[0])*(s[1]-r[1])-(r[1]-p[1])*(s[0]-r[0]))/d; u=((r[0]-p[0])*(q[1]-p[1])-(r[1]-p[1])*(q[0]-p[0]))/d
            if 0<=t<=1 and 0<=u<=1: o.append((round(p[0]+t*(q[0]-p[0]),1),round(p[1]+t*(q[1]-p[1]),1)))
    return sorted(set(o))[:4]
print('TB crosses CO at',cross(F['TB'],F['CO'])); 
# the straight parts have only end points in flat(), so they are filled in first (without that the answer was 265 mm, wrong)
def fill(p): return [(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n) for a,b in zip(p,p[1:]) for n in [int(math.dist(a,b)*4)+1] for i in range(n+1)]
SCF=fill(F['SC (track helper)']+[(891.4,335.4)]); d=max(min(math.dist(x,y) for y in SCF) for x in F['TB'][::5]); print('TB and SC curve, largest distance between them %.1f units = %.0f mm'%(d,d/M*1000))
print('ARRS lowest y',max(q[1] for q in F['ARRS TS']))
