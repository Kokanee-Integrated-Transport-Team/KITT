"""paired tables: python ana2.py <phase>"""
from ana import *
R=load('results.jsonl'); NOSAFE=('no safe places','no free placing','no way')
def cells(l,ph,lo,act):
    g,a=canon(l,ph,lo,act); c=cid(g,a); return [(c,ph,lo,key(act,to,ph),to) for to in act]
SEEDS=collections.defaultdict(set)
for k in R: SEEDS[k[:5]].add(k[6])
MX={1:['>','<'],2:['>','<'],3:M3}
def val(r):
    """slong, stand (any other train), total s, undelivered"""
    if r['dead'] in NOSAFE: return None
    b=r['b']; return (b.get('slong',0),max(0,b.get('stand',0)-b.get('by',{}).get('start',0)),b.get('total') or None)
def metrics(l,ph,arr,seeds,mixes=None):
    """equal weight per arrangement, per place, per mix, per seed. Returns dict or None"""
    out=[]
    for lo,act in arr:
        cs=cells(l,ph,lo,act)
        if any(not set(seeds)<=SEEDS[c] for c in cs): return None
        for c in cs:
            for m in mixes or MX[ph]:
                for s in seeds:
                    out.append((1/len(arr)/len(cs)/len(mixes or MX[ph])/len(seeds),(m,s),R[c+(m,s)],(lo,act)))
    return out
def summ(o):
    ok=[(w,cl,val(r),r) for w,cl,r,_ in o if val(r)]; W=sum(x[0] for x in ok); q={}
    if not W: return None
    q['cover']=round(W,3)
    q['no_long']=sum(w for w,_,v,_ in ok if v[0]<3)/W*100; q['no_wait']=sum(w for w,_,v,_ in ok if v[1]<3)/W*100
    q['mw_long']=sum(w*v[0] for w,_,v,_ in ok)/W; q['mw']=sum(w*v[1] for w,_,v,_ in ok)/W; q['mx']=max(v[1] for _,_,v,_ in ok); q['mxl']=max(v[0] for _,_,v,_ in ok)
    d=sorted((v[2],w) for w,_,v,_ in ok if v[2]); WD=sum(w for _,w in d); q['mean']=sum(t*w for t,w in d)/WD/60; a=0
    for i,(t,w) in enumerate(d):
        a+=w
        if 'med' not in q and a>=WD/2-1e-9: q['med']=(t if a>WD/2+1e-9 or i+1==len(d) else (t+d[i+1][0])/2)/60   # exactly half: mean of the two middle beers
        if 'p90' not in q and a>=WD*.9: q['p90']=t/60
    q['worst']=d[-1][0]/60; q['und']=sum(1 for _,_,v,_ in ok if not v[2])
    T=sum(w*r['T'] for w,_,_,r in ok)
    for t in ('fr','pa'): q['m_'+t]=3600*sum(w*r.get('dist',{}).get(t,0) for w,_,_,r in ok)/T; q['l_'+t]=3600*sum(w*r['laps'].get(t,0) for w,_,_,r in ok)/T
    q['n']=len({id(r) for *_,r in ok}); return q
def paired(o1,o0,B=1000,f=None):
    """difference o1-o0, bootstrap over (mix,seed) clusters. Only pairs where both can run. f: value -> number"""
    f=f or (lambda v:v[1]); A=collections.defaultdict(lambda:[0,0])
    for (w,cl,r1,_),(w0,c0,r0,_) in zip(o1,o0):
        assert cl==c0; a,b=val(r1),val(r0)
        if a is None or b is None: continue
        x,y=f(a),f(b)
        if x is None or y is None: continue
        A[cl][0]+=w*(x-y); A[cl][1]+=w
    K=list(A.values()); m=sum(x for x,_ in K)/sum(w for _,w in K); rnd=random.Random(5); bs=[]
    for _ in range(B):
        z=[K[rnd.randrange(len(K))] for _ in K]; bs.append(sum(x for x,_ in z)/sum(w for _,w in z))
    bs.sort(); return m,bs[int(.025*B)],bs[int(.975*B)]
BASE=LY['base']; LONG=lambda v:100*(v[0]<3); DEL=lambda v:v[2]; WAIT=lambda v:v[1]
def blocked(o):
    return sorted({cl[0] for _,cl,r,_ in o if val(r) is None})
def layouts(ph):
    seen={}; 
    for l in STUDY:
        k=(tuple(canon(l,ph,'both' if ph>1 else 'A',UN[ph])))
        if k not in seen: seen[k]=l
    return list(seen.values())
def table(ph,arr,seeds,lays=None,mixes=None):
    rows=[]; o0=metrics(BASE,ph,arr,seeds,mixes)
    for l in lays or layouts(ph):
        o=metrics(l,ph,arr,seeds,mixes)
        if o is None: continue
        q=summ(o)
        if q is None: continue
        pr=[price(P,l,ph,lo,a) for lo,a in arr]; q['price']=sum(p['mid'] for p in pr)/len(pr)
        q['dw']=paired(o,o0,f=WAIT); q['dl']=paired(o,o0,f=LONG); q['dd']=paired(o,o0,f=DEL); q['blk']=blocked(o); q['id']=l['id']; rows.append(q)
    p0=[r for r in rows if r['id']=='base'][0]['price']
    for r in rows: r['dp']=r['price']-p0
    return sorted(rows,key=lambda r:r['price'])
def show(rows,t=''):
    print('==',t,'n',rows[0]['n']); print('%-34s %6s %5s | %5s %5s %5s %4s | %5s %5s %5s %5s | %-22s %-20s %-20s | %4s %4s und %s'%('layout','price','dp','nolng','nowt','mw','mx','med','mean','p90','worst','d wait s','d nolong pp','d deliv s','mfr','mpa','blk'))
    for q in rows:
        f=lambda t:'%+.1f (%+.1f..%+.1f)'%t
        print('%-34s %6d %+5d | %5.1f %5.1f %5.1f %4d | %5.2f %5.2f %5.2f %5.1f | %-22s %-20s %-20s | %4d %4d %s %s'%(q['id'],q['price'],q['dp'],q['no_long'],q['no_wait'],q['mw'],q['mx'],q['med'],q['mean'],q['p90'],q['worst'],f(q['dw']),f(q['dl']),f(q['dd']),q['m_fr'],q['m_pa'],q['und'] or '',len(q['blk']) or ''))
S={1:list(range(1,25))+list(range(101,125)),2:list(range(1,9))+list(range(101,117)),3:[1,101,102,103,104]}
C={1:S[1],2:list(range(1,9)),3:[1]}
