"""race.py: writes run lists for the search. python race.py <round>. Every design of a round gets the same mixes and seeds (common random numbers); orders: 2 one after the other, then 4 at once (kind sb)"""
import json,sys,itertools
from space import *
MIX={1:{'same':['>','<'],'opp':['><','<>']},2:['>','<'],3:['><><','<>><','>>><','<<<>','>><>','<><<','<<>>','><>>']}
def jobs(D,first,n,setkw={},tag='',dem=dict(kind='sb',n=2,m=4,limit=2400),J=None):
    """n runs per design, seeds first.., mixes in turn"""
    S,J={},[] if J is None else J
    for d in D:
        nm=name(d)+tag; S[nm]=setup(d,**setkw); M=MIX[d['phase']]; M=M[d['way']] if d['phase']==1 else M
        for i in range(n):
            x=M[(i+first)%len(M)]
            if d['phase']==3 and d['beers']==3: x+='><'[(i+first)//2%2]
            if d['phase']==3 and d['beers']==1: pass
            J.append(dict(id=f'{nm}|{x}|{82001+first+i}',s=nm,mix=x,seed=82001+first+i,demand=dem,to=''))
    return S,J
def save(p,*parts):
    S={};J=[]
    for s,j in parts: S.update(s); J+=j
    # round by round, so a stopped run still has something of every design
    json.dump(dict(setups=S,jobs=J),open(p,'w')); print(p,len(S),'designs',len(J),'runs')
if __name__=='__main__':
    r=sys.argv[1]
    if r=='p1': save('runs/p1.json',jobs(designs(1),0,24))
    if r=='p2a': save('runs/p2a.json',jobs([d for d in designs(2) if 'CO' not in d['add']],0,2))
    if r=='p3c': save('runs/p3c.json',jobs([d for d in designs(3) if not d['gone'] and 'S2' not in d['add']],0,2))
    if r=='p3t': save('runs/p3t.json',jobs([d for d in designs(3) if d['beers']==2 and d['load']=='A' and d['can']=='D' and (d['gone'] or 'S2' in d['add']) and d['act'] in('bd','bcdn','bdn')],0,2))
if __name__=='__main__':
    if r=='p3c2': save('runs/p3c2.json',jobs([d for d in designs(3) if not d['gone'] and 'S2' not in d['add'] and d['beers']==3 and 'Creston' in d['load']+('Creston' if d['load']=='both' else '') and d['rule']=='next' and d['can']=='all'],0,2))
    if r=='p3r':
        def ok(d):
            if d['beers']!=2 or d['can']!='all' or 'S2' in d['add'] or d['rule']=='run' or 'AA' in d['load']: return False
            return d['load']=='Creston' or 'WQ' not in d['gone']
        save('runs/p3r.json',jobs([d for d in designs(3) if ok(d)],2,8))
    if r=='p2r':
        K=json.load(open('runs/keep2.json')); B={name(d):d for d in designs(2)}
        ref=[d for d in designs(2) if d['beers']==2 and d['load']=='A' and d['act'] in('b','bc','bn','bcn') and not d['gone'] and d['rule']=='page' and not d['add']]
        D={n:B[n] for n in K}; D.update({name(d):d for d in ref}); save('runs/p2r.json',jobs(list(D.values()),2,10))
    if r=='p3three':
        def ok(d): 
            if d['beers']!=3 or d['can']!='all' or 'AA' in d['load'] or d['rule']!='next' or 'TB' in d['add']: return False
            g=[x for x in d['gone'] if x!='WB']; return not g
        save('runs/p3three.json',jobs([d for d in designs(3) if ok(d) and ('c' in d['act'] or 'WB' in d['gone'] or 'S2' not in d['add'])],2,8))
