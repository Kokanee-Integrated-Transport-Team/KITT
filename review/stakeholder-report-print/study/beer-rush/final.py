"""final.py: tables from runs/*.jsonl. In-hand time with a rack at the unloading place: the wall lift takes one can after the other (96.4 s), or a slide (no waiting)."""
import sys,csv,math; from tab2 import *
a_=math.pi*.066*.123+2*math.pi*.033**2; C_=.355*4190+15
warm=lambda m,h=14,q=24:q-(q-4)*math.exp(-h*a_/C_*60*m)
def hand(r):
    """last can in the hand of a person, min after the order, with one wall lift per place"""
    out=[]
    for p in {x[0] for x in r['b']}:
        free=-1e9
        for u in sorted(x[11] for x in r['b'] if x[0]==p):
            roll=u+20; s=max(roll,free); out.append((s+50)/60); free=s+96.4
    return max(out)
def table(R,ph,trs,n,to,ms,cars=range(1,7),extra=''):
    G=groups(R)
    for t in trs:
        for m in ms:
            row=[]
            for c in cars:
                g=G.get(('P%d T%d C%d %s%s'%(ph,t,c,m,extra),n,to))
                s=summ(g) if g else {}
                row.append('%4.1f %4.1f %4.1f %4.1f±%.1f'%(s['first'],s['med'],s['p90'],s['last'],s['lastse'])+('' if not s['bad'] else '!%d'%s['bad']) if 'med' in s else '-')
            print('T%d %-5s'%(t,m),' | '.join(row),'| n',len(g or []))
if __name__=='__main__':
    P=sys.argv[1]; R=load(P); print('runs',len(R),'not finished',sum(1 for r in R if r['dead'] or r['undel']),'red',sum(r['red'] for r in R),'touch',sum(r['touch'] for r in R),'own',sum(r['own'] for r in R))
    ks=sorted({(k[1],k[2]) for k in groups(R)})
    for n,to in ks: print('\n',n,to,': first, typical, slowest tenth, last (min) for 1..6 cars'); table(R,int(sys.argv[2]) if len(sys.argv)>2 else 3,(2,3) if len(sys.argv)<3 else ((1,) if sys.argv[2]=='1' else (2,)),n,to,('map','real','dump','both'),extra=sys.argv[3] if len(sys.argv)>3 else '')
