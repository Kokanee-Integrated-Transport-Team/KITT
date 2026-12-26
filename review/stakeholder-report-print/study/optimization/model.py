"""model.py: estimate for every design of a grid from all runs of the grid: seed effects + main effects + pairs with load and rule (least squares with a small ridge), blended with the design's own mean. est(G, sel) -> {name: (one, four)}"""
from res import *
def feats(d):
    r=d['rule']+('TB' if 'TB' in d['add'] else ''); b=['l_'+d['load'],'r_'+r]; m=[g for g in d['gone']]+(['S2'] if 'S2' in d['add'] else [])+(['all'] if d['can']=='all' else [])
    F=['1',*b,*m,b[0]+'*'+b[1]]
    F+=[x+'*'+y for x in b for y in m]+[x+'*'+y for i,x in enumerate(m) for y in m[:i]]
    return F
def solve(A,y):
    n=len(y); M=[r[:]+[v] for r,v in zip(A,y)]
    for i in range(n):
        p=max(range(i,n),key=lambda r:abs(M[r][i])); M[i],M[p]=M[p],M[i]; q=M[i][i]
        for r in range(n):
            if r!=i and M[r][i]:
                f=M[r][i]/q
                M[r]=[a-f*b if b else a for a,b in zip(M[r],M[i])]
    return [M[i][n]/M[i][i] for i in range(n)]
def est(G,own=6):
    X={k:[(r['id'].split('|')[2],val(r)) for r in R if val(r)] for k,R in G.items()}; out={}
    sd={}
    for i,z in ((0,'one'),(1,'four')):
        rows=[(k,s,v[i]) for k,V in X.items() for s,v in V]; seeds=sorted({s for _,s,_ in rows}); mean={s:S.mean(v for _,q,v in rows if q==s) for s in seeds}; allm=S.mean(mean.values())
        ix={}; D=[]
        for k,s,v in rows:
            f=feats(BY[k]); D.append(([ix.setdefault(x,len(ix)) for x in f],v-mean[s]+allm,k))
        n=len(ix); A=[[0.0]*n for _ in range(n)]; y=[0.0]*n
        for f,v,_ in D:
            for a in f:
                y[a]+=v
                for b in f: A[a][b]+=1
        for a in range(1,n): A[a][a]+=2
        A[0][0]+=1e-6
        w=solve(A,y); R={}
        for f,v,k in D: R.setdefault(k,[]).append((v,sum(w[a] for a in f)))
        for k,L in R.items():
            c=len(L)/(len(L)+own); out.setdefault(k,{})[z]=c*S.mean(a for a,_ in L)+(1-c)*L[0][1]
    return out
def front(E,t1=.0,t4=.0,k='total'):
    """designs not beaten: nobody is cheaper or equal and faster in both by more than the tolerances"""
    P={n:price(BY[n],k)[1] for n in E}; keep=[]
    for n,e in E.items():
        if not any(P[m]<=P[n] and E[m]['one']<e['one']-t1 and E[m]['four']<e['four']-t4 for m in E if m!=n): keep.append(n)
    return keep
