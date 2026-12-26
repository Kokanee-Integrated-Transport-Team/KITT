"""confirm.py: run lists of the confirmation, new seeds 85001+ (never used before). python confirm.py writes runs/k*.json. Simulator = simc/ (build with the finished map-next patches of 2026-12-25 16:53)
k1 k2 k3 k3t = one order twice, then four at once (Phases 1, 2, 3, three beer trains); k*_45 = 45 s loading; kw = three ways of running; e* = evenings of two hours"""
from final import *
import final3
FIRST=3000
def sb(D,n,**k): return jobs([B[x] for x in D],FIRST,n,k)
def ev(D,rates,n,hours=2):
    P=[]
    for h in rates:
        S,J=jobs([B[x] for x in D],FIRST,n,{},'',dict(kind='rate',perH=h,hours=hours,g=1))
        for j in J: j['id']+=f'|r{h}'
        P.append((S,J))
    S={}; [S.update(a) for a,_ in P]; J=[j for t in zip(*[b for _,b in P]) for j in t]   # rates in turn
    return S,J
SLIST=[o['design'] for o in json.load(open('shortlist.json'))]
P1=[n for n in SLIST if n[:2]=='P1']
P2b=[n for n in SLIST if n.startswith('P2') and '>B ' in n]+['P2 2T A>B -0 +0 next can:all','P2 2T Creston>B -WB +S2 next can:all']
P2o=[n for n in SLIST if n.startswith('P2') and '>B ' not in n]+['P2 2T Creston>BC -0 +S2 next can:all']
P3b=[n for n in SLIST if n.startswith('P3 2T') and '>BD ' in n and 'SS' not in n]+['P3 2T A>BD -0 +0 next can:all','P3 2T Creston>BD -WB +0 next can:all']
P3o=[n for n in SLIST if n.startswith('P3 2T') and '>BD ' not in n and 'TB' not in n and 'SS' not in n]+['P3 2T Creston>BCD -0 +0 next can:all']
P3tb=[n for n in SLIST if n.startswith('P3 3T') and '>BD ' in n]
P3to=[n for n in SLIST if n.startswith('P3 3T') and '>BD ' not in n]
def ways():
    """three ways: page = as drawn; rec = the recommended layout. Set and random routes have no planner, so on the recommended layout they use the same track and the waiting cans, not the planner rules"""
    C={'P1 drawn':dict(phase=1,act='b'),'P1 rec':dict(phase=1,act='b',can='all'),'P2 drawn':dict(phase=2,act='b'),'P2 rec':dict(phase=2,act='b',gone=['WB'],can='all'),'P3 drawn':dict(phase=3,act='bd',fix=1),'P3 rec':dict(phase=3,act='bd',gone=['WB'],can='all',fix=1)}
    S={};J=[]
    DEM=[('one',dict(kind='one',n=3,g=1)),('b4',dict(kind='burst',n=4,rep=1,g=1)),('r10',dict(kind='rate',perH=10,hours=2,g=1)),('r20',dict(kind='rate',perH=20,hours=2,g=1)),('idle',dict(kind='idle',hours=2))]
    M3=MIX[3]
    for i in range(32):
        for c,s in C.items():
            p=s['phase']
            if p==3 and i>=24: continue
            for m,n in (('','dispatcher'),('set','set'),('random','random')):
                z=dict(s,mode=m); mixes=['>','<'] if p<3 else M3
                if not m and 'rec' in c:
                    if p==1: mixes=['><','<>']
                    else: z['show']='next'
                k=f'{c} {n}'; S[k]=z
                for t,d in DEM: J.append(dict(id=f'{k}|{t}|{mixes[i%len(mixes)]}|{88001+i}',s=k,mix=mixes[i%len(mixes)],seed=88001+i,demand=d,to=''))
    return S,J
if __name__=='__main__':
    save('runs/k1.json',sb(P1,240)); save('runs/k2.json',sb(P2b,240),sb(P2o,120)); save('runs/k3.json',sb(P3b,160),sb(P3o,64)); save('runs/k3t.json',sb(P3tb,96)); save('runs/k3u.json',sb(P3to,24))
    save('runs/kw.json',ways())
    save('runs/e1.json',ev(P1,(10,20),32),ev([n for n in P2b if 'CO' not in n],(10,20),32))
    save('runs/e3.json',ev([n for n in P3b if 'AA' not in n],(10,20),16))
    save('runs/e3t.json',ev(['P3 2T A>BD -WB +0 next can:all','P3 3T A>BD -WB +0 next can:all','P3 2T both>BD -WB +0 next can:all','P3 3T both>BD -WB +0 next can:all'],(5,30),12),ev(['P3 3T A>BD -WB +0 next can:all','P3 3T both>BD -WB +0 next can:all'],(10,20),12))
    save('runs/k_45.json',sb(P1[-2:],120,loadS=45),sb(['P2 2T A>B -0 +0 page can:no','P2 2T A>B -WB +0 next can:all','P2 2T A>B -WB +S2 next can:all','P2 2T both>B -WB +S2 next can:all'],80,loadS=45),sb(['P3 2T A>BD -0 +0 rest can:D','P3 2T A>BD -WB +0 next can:all','P3 2T A>BD -0 +0 next can:all','P3 2T both>BD -WB +0 next can:all'],64,loadS=45),sb(['P3 3T A>BD -WB +0 next can:all','P3 3T both>BD -WB +0 next can:all'],32,loadS=45))
