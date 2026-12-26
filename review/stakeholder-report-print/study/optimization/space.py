"""space.py: every sensible design per phase (OPTIMIZATION). designs(phase) -> list of dicts, one per design; name(d) = short text; setup(d) -> set-up for sim/run.js; counted() prints how many there are and what was ruled out on paper.
A design = beers (number of beer trains), load, act (unloading places), gone, add, rule ('page rest' | 'page run' | 'next' rules of map-next), can ('D' | 'all'), way (Phase 1: 'same' | 'opp')."""
import itertools
BL={1:[(1,'A')],2:[(1,'A'),(1,'Creston'),(1,'both'),(2,'A'),(2,'AA'),(2,'Creston'),(2,'both')],
    3:[(1,'A'),(1,'Creston'),(1,'both'),(2,'A'),(2,'AA'),(2,'Creston'),(2,'both'),(3,'A'),(3,'AA'),(3,'Creston'),(3,'both'),(3,'AA+Creston')]}
ACT={1:['b'],2:['b','bc','bn','bcn'],3:['bd','bcd','bdn','bcdn']}
def designs(phase):
    R=[]
    if phase==1:
        for w,q,can in itertools.product(('same','opp'),(1,0),('no','all')):
            if w=='opp' and not q: continue          # needs the bypass
            R.append(dict(phase=1,beers=1,load='A',act='b',gone=[] if q else ['WQ'],add=[],rule='page',can=can,way=w))
        return R
    for (n,l),act in itertools.product(BL[phase],ACT[phase]):
        for q,wb,off,s2,rl,can in itertools.product((1,0),(1,0),(1,0) if phase==3 else (1,),(0,1),(['rest','run','next','nextTB'] if phase==3 else ['page','pageCO','next','nextTB']),('D' if phase==3 else 'no','all')):
            if 'AA' in l and not q: continue         # the second elevator stands on the bypass
            if 'c' in act and not wb: continue       # C needs its siding as a way past
            cr=('Creston' in l or l=='both')
            for keepcr,keepnl in itertools.product((1,0) if cr and phase==2 else (1,),(1,0) if 'n' in act and phase==2 else (1,)):
                g=[k for k,x in (('WQ',q),('WB',wb),('SS',off),('CR',keepcr),('NL',keepnl)) if not x]
                a=(['S2'] if s2 else [])+(['TB'] if rl=='nextTB' else [])+(['CO'] if rl=='pageCO' else [])
                R.append(dict(phase=phase,beers=n,load=l,act=act,gone=g,add=a,rule='next' if rl[:4]=='next' else 'page' if rl[:4]=='page' else rl,can=can,way=''))
    return R
def name(d): return f"P{d['phase']} {d['beers']}T {d['load']}>{d['act'].upper()} -{','.join(d['gone']) or '0'} +{','.join(d['add']) or '0'} {d['rule']} can:{d['can']}"+(' '+d['way'] if d['way'] else '')
def setup(d,**k):
    s=dict(phase=d['phase'],beers=d['beers'],load=d['load'],act=d['act'],gone=d['gone'],add=d['add'],can=d['can'],fix=1)
    if d['rule']=='next': s['show']='next'
    if 'track' in d['add']: s.update(show='track',add=['S3','CO','A2'])
    if d['rule']=='run': s['rest']=0
    s.update(k); return s
def refs():
    """designs ruled out on paper (no full laps through the wellness room) or as drawn, run for comparison only"""
    b=lambda p,**k:{**dict(phase=p,beers=2,load='A',act='b' if p==2 else 'bd',gone=[],add=[],rule='page' if p==2 else 'rest',can='D' if p==3 else 'no',way=''),**k}
    return [b(3,add=['track'],rule='run'),b(3,gone=['WB'],add=['S2','CO'],rule='run'),b(3,gone=['WB'],add=['CO'],rule='run',can='all'),b(3,add=['TS']),b(2,gone=['WB'],add=['CO']),b(2,gone=['WB'],add=['CO'],can='all'),b(2,gone=['WB'],add=['S2','CO'],can='all')]
if __name__=='__main__':
    for p in (1,2,3): D=designs(p); print(p,len(D),len(set(map(name,D))))
