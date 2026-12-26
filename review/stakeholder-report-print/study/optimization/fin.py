"""fin.py <lists> <base name> : finalists against a base design, same starts only (mix[:4] + seed). Mean change with 95 % range over starts"""
import sys; A=sys.argv[1:]; sys.argv=['x']
from paired import *
def table(fs,phase,act):
    G={k.strip():v for k,v in load(fs).items() if BY[k]['phase']==phase and BY[k]['act']==act}; X=runs(G)
    drawn={1:'P1 1T A>B -0 +0 page can:no same',2:f'P2 2T A>{act.upper()} -0 +0 page can:no',3:f'P3 2T A>{act.upper()} -0 +0 rest can:D'}[phase]
    for k in sorted(G,key=lambda k:price(BY[k])[1]):
        s=stat(G[k]); q=[(X[k][x],X[drawn][x]) for x in X[k] if x in X[drawn]]; o=''
        for i in(0,1):
            D=[60*(a[i]-b[i]) for a,b in q]; o+=' %+5.0f±%3.0f'%(S.mean(D),1.96*S.stdev(D)/math.sqrt(len(D)))
        a=[x[1]/60 for r in G[k] for x in r['b'][:2]]
        print(f"{k[3:]:46s} ${price(BY[k])[1]:6d} {price(BY[k])[1]-price(BY[drawn])[1]:+6d} | {s['one']:4.2f} {s['four']:4.2f} last {s['last']:4.1f} w1 {max(a):4.1f} worst {s['worst']:4.1f} free {s['free']:3.0f} | drawn s{o} n{len(q)} | laps {s['laps'][0]:.1f}/{s['laps'][1]:.1f} km {s['km'][0]:.1f}/{s['km'][1]:.1f} | u{s['undel']} nr{s['norun']} b{s['bad']} r{s['runs']}")
if __name__=='__main__':
    for act in A[2:]: print('--',A[0],A[1],act); table(A[0],int(A[1]),act)
