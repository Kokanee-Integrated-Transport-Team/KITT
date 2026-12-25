"""data of all rounds together. Layout names with ' ~' are other settings of the dispatcher or the New track page"""
import ana2
from ana2 import *
from lapcount import rates
def add(f,tag=None,only=None):
    for k,r in load('laps/'+f).items():
        n=(tag or k[0],)+k[1:]
        if n not in R: R[n]=r; SEEDS[n[:5]].add(n[6])
        elif 'rt' in r: R[n]=dict(R[n],rt=r['rt'])
for f in ('r_laps.jsonl','r_lp.jsonl','r_wb.jsonl','r_p2.jsonl','../check3/r_p2c.jsonl'): add(f)
add('r_nt3_std.jsonl','NT'); add('r_nt2.jsonl','NT'); add('r_nt3_own.jsonl','NT ~full')
for f in ('r_nr.jsonl','r_nr2.jsonl','r_nr3.jsonl','../check3/r_s2full.jsonl','../check3/r_cres.jsonl'):
    for k,r in load('laps/'+f).items(): n=(k[0]+' ~full',)+k[1:]; R[n]=r; SEEDS[n[:5]].add(n[6])
for f,t in (('r_p2b.jsonl',''),('r_end.jsonl',''),('r_endA.jsonl',' ~full')):
    for k,r in load('laps/'+f).items():
        n=(k[0]+t,)+k[1:]
        if n not in R: R[n]=r; SEEDS[n[:5]].add(n[6])
# price of the New track by the rule of prices.json
u=P['unit_prices']
def pc(m,t=2,b=1): return {q:sum(u[k][q] for k in('turnout','hut','hut_box','fuse'))*t+m*sum(u[k][q] for k in('flex','shelf','cable'))+b*(u['detector'][q]+u['reader'][q]) for q in('low','high')}
S3,CO,A2=pc(12.58),pc(8.26),pc(5.45); 
for x in(S3,CO,A2): x['mid']=(x['low']+x['high'])/2
assert abs(CO['mid']-P['pieces']['cutoff_long']['total']['mid'])<1,(CO,P['pieces']['cutoff_long']['total'])
def pr(l,ph,lo,act):
    if l['id'].startswith('NT'):
        p=price(P,BASE,ph,lo,act); return {q:p[q]+S3[q]+CO[q]+(A2[q] if ph>2 else 0) for q in p}
    return price(P,l,ph,lo,act)
def cells(l,ph,lo,act):
    i=l['id']
    if i.startswith('NT'): return [(i,ph,lo,key(act,to,ph),to) for to in act]
    g,a=canon(l,ph,lo,act); c=cid(g,a)
    if i.endswith('~full'): c=i   # run with nothing merged; only places in use differ
    return [(c,ph,lo,key(act,to,ph),to) for to in act]
ana2.cells=cells
def L_(i):
    b=i.replace(' ~full','')
    if b=='NT': return dict(id=i,gone=[],add=[])
    if b in LY: return dict(LY[b],id=i)
    g=[] if b.startswith('base') else b.split(' plus ')[0][3:].split('+'); return dict(id=i,gone=g,add=b.split(' plus ')[1].split('+') if ' plus ' in b else [])
def row(i,ph,arr,seeds,ref='base'):
    l=L_(i); o=metrics(l,ph,arr,seeds)
    if o is None: return None
    q=summ(o); o0=metrics(L_(ref),ph,arr,seeds); p=[pr(l,ph,*a) for a in arr]; q.update(id=i,price=sum(x['mid'] for x in p)/len(p),low=sum(x['low'] for x in p)/len(p),high=sum(x['high'] for x in p)/len(p)); p0=[pr(L_(ref),ph,*a) for a in arr]; q['dp']=q['price']-sum(x['mid'] for x in p0)/len(p0)
    q['dw']=paired(o,o0,f=WAIT); q['dwl']=paired(o,o0,f=lambda v:v[0]); q['dl']=paired(o,o0,f=LONG); q['dd']=paired(o,o0,f=DEL); q['blk']=blocked(o)
    x=[(w,r) for w,_,r,_ in o if 'rt' in r and 'T' in r]
    if x: q['rt']=rates(x); q['rtn']=len(x)
    return q
def lapci(i,arr,seeds,ph=3,B=400):
    """laps past the offices per hour, mean of the two long trains, 95 % range (bootstrap over mix and seed)"""
    A=collections.defaultdict(lambda:[0,0])
    for w,c,r,_ in metrics(L_(i),ph,arr,seeds):
        if 'rt' not in r: continue
        k='O' if ph==3 else 'K'; A[c][0]+=w*sum(r['rt'].get(t,'').count(k) for t in('fr','pa'))/(2 if ph==3 else 1); A[c][1]+=w*r['T']/3600
    K=list(A.values()); f=lambda z:sum(x for x,_ in z)/sum(t for _,t in z); rnd=random.Random(3); b=sorted(f([K[rnd.randrange(len(K))] for _ in K]) for _ in range(B)); return round(f(K),2),round(b[int(.025*B)],2),round(b[int(.975*B)],2)
def show(rows,t=''):
    print('==',t); f=lambda t:'%+.1f (%+.1f..%+.1f)'%t
    for q in rows:
        if not q: continue
        z=q.get('rt'); lp='O %.1f/%.1f W %.1f/%.1f X %.1f/%.1f OO %.1f/%.1f K %.1f/%.1f'%tuple(z.get(a+k,0) for k in('O','W','X','OO','K') for a in('fr','pa')) if z else ''
        print('%-32s n%4d %6d %+5d | %5.1f %5.1f %5.1f %4d | %5.2f %5.2f %5.2f %5.1f | %-20s %-20s %-22s | %4d %4d und%s blk%s | %s'%(q['id'],q['n'],q['price'],q['dp'],q['no_long'],q['no_wait'],q['mw'],q['mx'],q['med'],q['mean'],q['p90'],q['worst'],f(q['dw']),f(q['dl']),f(q['dd']),q['m_fr'],q['m_pa'],q['und'] or '-',len(q['blk']) or '-',lp))
