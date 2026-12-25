"""recount.py: independent recount of the main rows of result.md, straight from results.jsonl, laps/*.jsonl and prices.json. Uses none of ana*.py, final.py, table.py, mkrunlist.py."""
import json,collections,random,re,os
D=os.path.dirname(os.path.abspath(__file__))+'/../'
P=json.load(open(D+'prices.json')); PCS=P['pieces']
def rd(f):
    o={}
    for l in open(D+f,encoding='utf-8'):
        r=json.loads(l); k=tuple(r['id'].split('|'))
        if len(k)==7: o[k]=r
    return o
MAIN=rd('results.jsonl')
EX={f:rd('laps/r_%s.jsonl'%f) for f in('laps','lp','wb','p2','p2b','end','nr','nr2','nr3','endA','nt3_own','nt3_std','nt2')}
MIX3=[a+b for b in('>>','<<','><','<>') for a in('>>','<<','><')]
S={1:[*range(1,25),*range(101,125)],2:[*range(1,9),*range(101,117)],3:[1,101,102,103,104]}
SRC=collections.Counter()
def get(files,k):
    for f in files:
        R=MAIN if f=='main' else EX[f]
        if k in R: SRC[f]+=1; return R[k]
    return None
def cell(ph,act,to):   # places the page sees
    base='b' if ph<3 else 'bd'
    return base+('c' if 'c' in act and (ph<3 or to=='c') else '')+('n' if 'n' in act else '')
def runs(lay,ph,arr,files,seeds=None):
    o={}; miss=0
    for lo,act in arr:
        for to in act:
            for m in(MIX3 if ph==3 else '><'):
                for s in seeds or S[ph]:
                    r=get(files,(lay,str(ph),lo,cell(ph,act,to),to,m,str(s)))
                    if r is None: miss+=1; continue
                    o[lo,act,to,m,s]=(1/len(arr)/len(act),r)
    return o,miss
def wait(r): return max(0,r['b'].get('stand',0)-r['b'].get('by',{}).get('start',0))
NO=('no safe places','no free placing','no way')
def stat(o):
    v=[(w,r) for w,r in o.values() if r['dead'] not in NO]; W=sum(w for w,_ in v); d=[(w,r['b']['total']) for w,r in v if r['b'].get('total')]; T=sum(w*r['T'] for w,r in v)
    d1=sorted((t,w) for w,t in d); h=sum(w for _,w in d1)/2; a=0
    for t,w in d1:
        a+=w
        if a>=h: med=t; break
    q=dict(n=len({id(r) for _,r in v}),cannot=len(o)-len(v),nolong=100*sum(w for w,r in v if r['b'].get('slong',0)<3)/W,mw=sum(w*wait(r) for w,r in v)/W,mx=max(wait(r) for _,r in v),med=med/60,mean=sum(w*t for w,t in d)/sum(w for w,_ in d)/60,worst=max(t for _,t in d)/60,und=len(v)-len(d),red=sum(r['red'] for _,r in v),touch=sum(r['touch'] for _,r in v))
    for t in('fr','pa'):
        q['m_'+t]=3600*sum(w*r.get('dist',{}).get(t,0) for w,r in v)/T
        q['W_'+t]=3600*sum(w*r['laps'].get(t,0) for w,r in v)/T
    z=[(w,r) for w,r in v if 'rt' in r]
    if z:
        TT=sum(w*r['T'] for w,r in z)
        for t in('fr','pa'):
            # whole line: one offices pass followed by one kitchen pass
            q['L_'+t]=3600*sum(w*len(re.findall('O+K+',re.sub('[^OK]','',r['rt'].get(t,'')))) for w,r in z)/TT
            q['O_'+t]=3600*sum(w*r['rt'].get(t,'').count('O') for w,r in z)/TT; q['K_'+t]=3600*sum(w*r['rt'].get(t,'').count('K') for w,r in z)/TT; q['WE_'+t]=3600*sum(w*r['rt'].get(t,'').count('W') for w,r in z)/TT
        q['rtn']=len(z)
    return q
def pair(a,b,f):
    A=collections.defaultdict(lambda:[0,0]); common=set(a)&set(b)
    for k in common:
        w,r=a[k]; r0=b[k][1]
        if r['dead'] in NO or r0['dead'] in NO: continue
        x,y=f(r),f(r0)
        if x is None or y is None: continue
        c=A[k[3:]]; c[0]+=w*(x-y); c[1]+=w
    K=list(A.values()); g=lambda z:sum(x for x,_ in z)/sum(w for _,w in z); rn=random.Random(77); B=sorted(g(rn.choices(K,k=len(K))) for _ in range(1000)); return (g(K),B[25],B[974],len(common))
DEL=lambda r:r['b'].get('total'); NL=lambda r:100*(r['b'].get('slong',0)<3)
SID={'WQ':'passing_A','WB':'double_C','NS':'office_north','SS':'office_south','CR':'siding_creston','NL':'siding_nelson','S2':'siding_kitchen_south','TB':'turn_TB','TS':'turn_TS','CO':'cutoff_long'}
def nt(ph):
    u=P['unit_prices']; o=[]
    for m in (12.58,8.26)+((5.45,) if ph>2 else ()): o.append({q:2*sum(u[x][q] for x in('turnout','hut','hut_box','fuse'))+m*sum(u[x][q] for x in('flex','shelf','cable'))+u['detector'][q]+u['reader'][q] for q in('low','high')})
    lo=sum(x['low'] for x in o); hi=sum(x['high'] for x in o); return dict(low=lo,mid=(lo+hi)/2,high=hi)
def price(gone,add,ph,arr,isnt=0):
    T=collections.Counter()
    for lo,act in arr:
        t=dict(P['base_per_phase'][str(ph)]['report_total'])
        def ad(p,s):
            for q in t: t[q]+=s*PCS[p]['total'][q]
        for x in gone:
            if x in('WQ','WB','NS','SS') and ph>=PCS[SID[x]]['first_phase']: ad(SID[x],-1)
        if ph==1 and 'WQ' in gone:
            for q in t: t[q]+=PCS['passing_A']['already_bought'][q]
        if lo!='A' and 'CR' not in gone: ad('siding_creston',1)
        if 'n' in act and 'NL' not in gone: ad('siding_nelson',1)
        for x in add:
            if ph>=PCS[SID[x]]['first_phase']: ad(SID[x],1)
        if lo=='both': ad('load_second_place',1)
        if ph>1 and 'c' in act: ad('unload_C',1)
        if ph>1 and 'n' in act: ad('unload_Nelson',1)
        if 'b' not in act: ad('unload_B',-1)
        if ph==3 and 'd' not in act: ad('unload_D',-1)
        if isnt:
            for q in t: t[q]+=nt(ph)[q]
        for q in t: T[q]+=t[q]/len(arr)
    return T
def split(l):
    if l=='NT': return [],[],1
    a,_,b=l.partition(' plus '); return ([] if a=='base' else a[3:].split('+')),(b.split('+') if b else []),0
def sh(title,ph,arr,rows,ref,seeds=None):
    print('\n== '+title); r0,_=runs(ref[0],ph,arr,ref[1],seeds)
    for l,files in rows:
        SRC.clear(); o,miss=runs(l,ph,arr,files,seeds); src=dict(SRC)
        if miss or not o: print('%-24s MISSING %d of %d'%(l,miss,miss+len(o))); continue
        q=stat(o); g,a,x=split(l); p=price(g,a,ph,arr,x); f=lambda t:'%+.0f (%+.0f..%+.0f)'%t[:3]
        print('%-22s n%5d $%5.0f (%.0f-%.0f) nl%5.1f w%4.1f/%3d del %.2f/%.2f/%.1f m %3.0f/%3.0f WE %.1f/%.1f'%(l,q['n'],p['mid'],p['low'],p['high'],q['nolong'],q['mw'],q['mx'],q['med'],q['mean'],q['worst'],q['m_fr'],q['m_pa'],q['W_fr'],q['W_pa']),('whole %.1f/%.1f O %.1f/%.1f K %.1f/%.1f'%(q['L_fr'],q['L_pa'],q['O_fr'],q['O_pa'],q['K_fr'],q['K_pa']) if 'L_fr' in q else ''),'dDel',f(pair(o,r0,DEL)),'dNL',f(pair(o,r0,NL)),'pairs',pair(o,r0,DEL)[3],'| und%d cannot%d red%d touch%d'%(q['und'],q['cannot'],q['red'],q['touch']),src)
if __name__=='__main__':
    print('results.jsonl runs',len(MAIN),'| all rows',sum(1 for _ in open(D+'results.jsonl',encoding='utf-8')),'| red',sum(r['red'] for r in MAIN.values()),'touch',sum(r['touch'] for r in MAIN.values()))
    L=['laps','lp','main','wb','p2','p2b','end']; X=['main','wb','p2','p2b','end','laps','lp']; F=['nr','nr3','endA','nr2']; N=['nt3_std','nt2']; NO_=['nt3_own']
    subs=lambda s:[''.join(x for i,x in enumerate(s) if n>>i&1) for n in range(1,1<<len(s))]
    A2=[(l,a) for l in('A','Creston','both') for a in subs('bcn')]; A3=[(l,a) for l in('A','Creston','both') for a in subs('bcdn')]
    sh('P1',1,[('A','b')],[(x,X) for x in('base','no WQ')],('base',X))
    sh('P2 A-b',2,[('A','b')],[(x,X) for x in('base','no WB','no WB plus TB','no WB plus CO','base plus S2','base plus CO')],('base',X))
    sh('P2 A-bc',2,[('A','bc')],[(x,X) for x in('base','no WB','no WB plus CO')],('base',X))
    sh('P2 all 21',2,A2,[(x,X) for x in('base','no WB','no WB plus CO','no WB plus S2','base plus TB','base plus CO','no WQ+WB')],('base',X))
    sh('P3 plan, rest',3,[('A','bd')],[(x,X) for x in('base','no WB','no WB+SS','base plus TS','base plus TB','base plus S2','base plus TB+TS')]+[('NT',N)],('base',X))
    sh('P3 plan, never rest',3,[('A','bd')],[(x,F) for x in('base','no WB','base plus TS','base plus S2','no WB plus S2+TB','no WB plus S2+CO')]+[('NT',NO_)],('base',F))
    sh('P3 plan, never rest against drawn at rest',3,[('A','bd')],[(x,F) for x in('base','no WB','no WB plus S2+CO')],('base',X))
    sh('P3 all 45, rest',3,A3,[(x,X) for x in('base','no WB','no WB+SS','base plus S2','base plus TB','base plus TS','base plus TB+TS')],('base',X))
    sh('P3 load A only, never rest, seed 1',3,[a for a in A3 if a[0]=='A'],[(x,F) for x in('base','no WB plus S2+CO','no WB plus S2+TB')]+[('NT',NO_)],('base',F),[1])
    print('New track',nt(3),nt(2))
