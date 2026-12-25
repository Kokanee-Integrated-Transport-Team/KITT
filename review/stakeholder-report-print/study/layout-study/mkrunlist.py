"""mkrunlist.py: writes runlist.json = layouts x arrangements x phases x directions x seeds, without the runs that are provably the same.
Why runs may be left out: every order starts from its own warm start, so its result depends only on what the page can see:
 - sidings that exist in that phase and arrangement (Creston siding only with loading at Creston, Nelson siding only with unloading at Nelson, offices sidings and kitchen siding not in Phase 1 ...)
 - loading arrangement, whether Nelson is in use, the place the order goes to. Whether B, D or (in Phase 3) C are also in use changes nothing for an order to another place
   (checked: 72 of 72 runs identical; only the old fallback logic looks at C, table.py counts the runs in which it acted).
 - TB and CO exist from Phase 2 on, TS in Phase 3; before that the layout is the one without them
New track TB, TS, CO (see variants.py): with the base layout, with the kitchen south siding S2, and with reduced layouts. The exact check turn/reach3.py assumed that no train ever reverses; on the final page beer trains may reverse where they stand, and then every place can be reached without the north or without the south office siding too (exact: check2/reach4.py; runs: check2/x1.jsonl). TB and CO cross each other, so never both.
What is left out and why is written into runlist.json, key left_out.
warm = [700,900]: in Phase 3 an order comes 700 to 1,600 s after the start, at any moment of the 800 s cycle in which the long trains of the final page change over.
Tiers = order of usefulness; run.py works through them in this order, so the round may be stopped at any time and what is there is complete arrangement by arrangement: 1 = the 32 layouts without the new pieces, and base and S2 with TB, TS, TB+TS and CO, and the turning tests; 2 = promising reduced layouts. Tier 3 = the other reduced layouts: round "extra", not in the coarse round, to keep that one short.
So an arrangement of unloading places is put together from the runs to each of its places (table.py does that)."""
import json,itertools,sys
S=['WQ','WB','NS','SS','CR','NL']
RED=[[],['WQ'],['WB'],['NS'],['SS'],['CR'],['NL'],['NS','SS'],['WQ','WB'],['CR','NL'],['WB','NS'],['WB','SS'],['WB','NS','SS'],['WQ','WB','NS'],['WQ','WB','NS','SS'],S]
AD=['S2','TB','CO','TS']; adds=lambda a:[] if not a else ['S2'] if a==1 else [x for x in AD if x in a]
name=lambda g,a:('base' if not g else 'all sidings out' if len(g)==6 else 'no '+'+'.join(g))+(' plus '+'+'.join(adds(a)) if a else '')
mk=lambda g,a,t=1:dict(id=name(g,a),gone=g,add=adds(a),tier=t)
LAY=[mk(g,a) for a in (0,1) for g in RED]
# new pieces: (sets of new pieces, reduced layouts, tier)
W,B,N,Z,C,L='WQ','WB','NS','SS','CR','NL'; TBS=[['TB'],['TS'],['TB','TS']]
NEW=[(TBS+[['CO']]+[['S2',*x] for x in TBS+[['CO']]],[[]],1),([['TS','CO'],['S2','TS','CO']],[[]],3),
 (TBS+[['CO']],[[N],[Z],[W,B]],2),([['CO']],[[N,Z],[W,B,N,Z]],2),([['S2','CO']],[[N,Z],[W,B,N,Z],S],2),(TBS+[['CO']],[[W,B,N]],2),([['S2','TB','TS']],[[W,B],[W,B,N]],3),
 (TBS,[[W],[B],[C],[L]],3),(TBS+[['CO']],[[B,N],[B,Z]],3),([['CO'],['S2','CO']],[[B,N,Z]],3)]
LAY2=[mk(g,a,t) for A,G,t in NEW for g in G for a in A]
LEFT=[['TB, TS or both with both office sidings out','exact (check2/reach4.py, beer trains may reverse where they stand, as on the final page): with TB alone 6 of 12 direction mixes have no safe places, exactly as without it; with TS or TB+TS, C cannot be reached from about half of the safe states and D from about 15 percent, when the long trains run against each other. In test runs 4 orders were not delivered in 60 min. Run with CO, S2 and S2+CO, which reach every place'],
 ['CO+TS, S2+TB, S2+TS, S2+CO+TS on reduced layouts','left out for time, not proven worse: S2+TB and S2+TS are run on the base layout, CO+TS and S2+CO+TS on the base layout in round "extra"'],
 ['TB together with CO','impossible as drawn: they cross at map 886, 316'],
 ['TB, TS, CO in Phase 1; TS in Phase 2','the same as without them: the track is not there yet'],
 ['Creston or Nelson siding out together with CO, or both out with TB, TS','not run: no direct link to the new pieces was found; the 32 layouts without new pieces show the effect of these sidings'],
 ['Round "extra" (tier 3)','TB, TS and both with only WQ, only WB, only Creston siding or only Nelson siding out; TB, TS, both and CO without WB+NS and without WB+SS; CO and S2+CO without WB+NS+SS; S2+TB+TS without WQ+WB and without WQ+WB+NS; base with CO+TS and with S2+CO+TS. Left out of the coarse round for time: not proven worse, but each is a step between or beyond layouts that are in it. Run it afterwards if a neighbour looks good'],
 ['C in use for orders to other places (Phase 3); B and D in use','the same, checked run by run; see above']]
LOAD={1:['A'],2:['A','Creston','both'],3:['A','Creston','both']}; UN={1:'b',2:'bcn',3:'bcdn'}
def subsets(s): return [''.join(c) for k in range(1,len(s)+1) for c in itertools.combinations(s,k)]
def relevant(ph,load,act): return {1:{'WQ'},2:{'WQ','WB'},3:{'WQ','WB','NS','SS'}}[ph]|({'CR'} if ph>1 and load!='A' else set())|({'NL'} if ph>1 and 'n' in act else set())
def canon(l,ph,load,act):
    """the layout as the page sees it in this phase and arrangement"""
    r=relevant(ph,load,act); g=[x for x in S if x in l['gone'] and x in r]; return (tuple(g),tuple(x for x in l['add'] if ph>(2 if x=='TS' else 1)))
def key(act,to,ph): return ('b' if ph==1 else 'bd' if ph==3 else 'b')+('c' if 'c' in act and (ph<3 or to=='c') else '')+('n' if 'n' in act else '')   # places in use for the run itself
M3=[a+b for b in ('>>','<<','><','<>') for a in ('>>','<<','><')]   # b1 b2 fr pa; the two beer trains are alike, so <> for them is the mirror of ><
def cid(g,a): return name(list(g),a)
def cells(lays,mixes3,seeds3,seeds2,seeds1,arr=None):
    C={};U={};T={}
    for l in lays:
        for ph in (1,2,3):
            for load in LOAD[ph]:
                for act in subsets(UN[ph]):
                    if arr and not arr(l,ph,load,act): continue
                    g,a=canon(l,ph,load,act); L=cid(g,a); U[L]=dict(id=L,gone=list(g),add=adds(a)); T[L,ph]=min(T.get((L,ph),9),l.get('tier',1))
                    for to in act: C[(L,ph,load,key(act,to,ph),to)]=1
    o=[]
    for (L,ph,load,act,to) in C: o.append(dict(tier=T[L,ph],layout=L,phase=ph,load=load,act=act,to=to,mixes=mixes3 if ph==3 else ['>','<'],seeds=seeds3 if ph==3 else seeds2 if ph==2 else seeds1))
    return o,U
def count(o): return {p:sum(len(c['mixes'])*len(c['seeds']) for c in o if c['phase']==p) for p in (1,2,3)}
def turncells():
    """how long a train takes to turn round, both ways; the long trains may use the new turns here (needs the two reversing districts)"""
    L=[dict(id=name([],a)+' lt',gone=[],add=a,var=dict(lt=1)) for a in ([],['TB'],['TS'],['TB','TS'])]; o=[]
    for l in L:
        for t in ('b1','fr','pa'):
            i=('b1','b2','fr','pa').index(t); o.append(dict(tier=1,layout=l['id'],phase=3,load='A',act='bd',to='b',mixes=[m for m in M3 if l['add'] or m[i]=='>'],seeds=[1],turn=t))
    return L,o
if __name__=='__main__':
    ALL=LAY+LAY2
    co,U=cells(ALL,M3,[1],list(range(1,9)),list(range(1,25))); TL,tc=turncells(); co+=tc; ex=[c for c in co if c['tier']==3]; co=[c for c in co if c['tier']<3]
    st=lambda l:{k:v for k,v in l.items() if k!='tier'}
    rl=dict(layouts=[*({**{l['id']:st(l) for l in ALL},**U,**{l['id']:l for l in TL}}).values()],study=[l['id'] for l in ALL],rounds=dict(coarse=dict(cells=co),extra=dict(cells=ex),coarse2=dict(cells=[{**c,'seeds':[2] if c['phase']==3 else [s+30 for s in c['seeds']]} for c in co])),chunk=40,warm=[700,900],
        left_out=LEFT,needs={'TB':'the wellness district, which the triangle needs already','TS':'the Port district, which the wye needs already, and one more gap place','lt':'the two reversing districts (not priced): long trains turn'})
    json.dump(rl,open('runlist.json','w'),indent=0); n=count(co); print('layouts',len(ALL),'cells after merging',{p:sum(c['phase']==p for c in co) for p in (1,2,3)},'runs',n,'| by tier',{t:count([c for c in co+ex if c['tier']==t]) for t in (1,2,3)})
