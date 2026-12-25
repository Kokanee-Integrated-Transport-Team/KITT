"""mkrunlist.py [--page p.html]: writes runlist.json = layouts x arrangements x phases x directions x seeds, without the runs that are provably the same.
Why runs may be left out: every order starts from its own warm start, so its result depends only on what the page can see:
 - sidings that exist in that phase and arrangement (Creston siding only with loading at Creston, Nelson siding only with unloading at Nelson, offices sidings and kitchen siding not in Phase 1 ...)
 - loading arrangement, whether Nelson is in use, the place the order goes to. Whether B, D or (in Phase 3) C are also in use changes nothing for an order to another place
   (checked: 72 of 72 runs identical; only the old fallback logic looks at C, table.py counts the runs in which it acted).
So an arrangement of unloading places is put together from the runs to each of its places (table.py does that)."""
import json,itertools,sys
S=['WQ','WB','NS','SS','CR','NL']
RED=[[],['WQ'],['WB'],['NS'],['SS'],['CR'],['NL'],['NS','SS'],['WQ','WB'],['CR','NL'],['WB','NS'],['WB','SS'],['WB','NS','SS'],['WQ','WB','NS'],['WQ','WB','NS','SS'],S]
name=lambda g,a:('base' if not g else 'all sidings out' if len(g)==6 else 'no '+'+'.join(g))+(' plus S2' if a else '')
LAY=[dict(id=name(g,a),gone=g,add=['S2'] if a else []) for a in (0,1) for g in RED]
LOAD={1:['A'],2:['A','Creston','both'],3:['A','Creston','both']}; UN={1:'b',2:'bcn',3:'bcdn'}
def subsets(s): return [''.join(c) for k in range(1,len(s)+1) for c in itertools.combinations(s,k)]
def relevant(ph,load,act): return {1:{'WQ'},2:{'WQ','WB'},3:{'WQ','WB','NS','SS'}}[ph]|({'CR'} if ph>1 and load!='A' else set())|({'NL'} if ph>1 and 'n' in act else set())
def canon(l,ph,load,act):
    """the layout as the page sees it in this phase and arrangement"""
    r=relevant(ph,load,act); g=[x for x in S if x in l['gone'] and x in r]; return (tuple(g),1 if l['add'] and ph>1 else 0)
def key(act,to,ph): return ('b' if ph==1 else 'bd' if ph==3 else 'b')+('c' if 'c' in act and (ph<3 or to=='c') else '')+('n' if 'n' in act else '')   # places in use for the run itself
M3=[a+b for b in ('>>','<<','><','<>') for a in ('>>','<<','><')]   # b1 b2 fr pa; the two beer trains are alike, so <> for them is the mirror of ><
def cid(g,a): return name(list(g),a)
def cells(lays,mixes3,seeds3,seeds2,seeds1,arr=None):
    C={};U={}
    for l in lays:
        for ph in (1,2,3):
            for load in LOAD[ph]:
                for act in subsets(UN[ph]):
                    if arr and not arr(l,ph,load,act): continue
                    g,a=canon(l,ph,load,act); L=cid(g,a); U[L]=dict(id=L,gone=list(g),add=['S2'] if a else [])
                    for to in act: C[(L,ph,load,key(act,to,ph),to)]=1
    o=[]
    for (L,ph,load,act,to) in C: o.append(dict(layout=L,phase=ph,load=load,act=act,to=to,mixes=mixes3 if ph==3 else ['>','<'],seeds=seeds3 if ph==3 else seeds2 if ph==2 else seeds1))
    return o,U
def count(o): return {p:sum(len(c['mixes'])*len(c['seeds']) for c in o if c['phase']==p) for p in (1,2,3)}
if __name__=='__main__':
    co,U=cells(LAY,M3,[1],list(range(1,9)),list(range(1,25)))
    full={p:sum(len(LOAD[p])*len(subsets(UN[p])) for l in LAY) for p in (1,2,3)}
    rl=dict(layouts=[*({**{l['id']:l for l in LAY},**U}).values()],study=[l['id'] for l in LAY],rounds=dict(coarse=dict(cells=co),coarse2=dict(cells=[{**c,'seeds':[2] if c['phase']==3 else [s+30 for s in c['seeds']]} for c in co])),chunk=24)
    json.dump(rl,open('runlist.json','w'),indent=0); n=count(co); print('layouts',len(LAY),'layout x arrangement',full,'cells after merging',{p:sum(c['phase']==p for c in co) for p in (1,2,3)},'runs',n)
