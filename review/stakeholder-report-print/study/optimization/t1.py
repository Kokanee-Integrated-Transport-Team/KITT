from lists import *
L=List(); one={'kind':'one','n':3}; b4={'kind':'burst','n':4}; r20={'kind':'rate','perH':20,'hours':1}; full={'kind':'full','open':4,'hours':1}
MX=['>>>>','<<><','><>>','<><<','>>><']; s=range(51001,51002); add=lambda n,S,**k: [L.add(n,S,s,d,mx=MX if S['phase']==3 else None,**k) for d in (one,b4,full)]
for n in (1,2,3): add(f'P3 {n} beer trains',dict(phase=3,beers=n,act='bd'))
for l in ('AA','Creston','both','AA+Creston'): add(f'P3 load {l}',dict(phase=3,load=l,act='bcdn')); add(f'P2 load {l}',dict(phase=2,load=l,act='bcn'))
add('P2 1 beer train',dict(phase=2,beers=1,act='b')); add('P2 load A',dict(phase=2,act='b')); add('P1',dict(phase=1)); add('P1 can all',dict(phase=1,can='all')); add('P2 can all',dict(phase=2,act='b',can='all'))
add('P3 no can',dict(phase=3,act='bd',can='no')); add('P3 can all',dict(phase=3,act='bd',can='all')); add('P3 never rest',dict(phase=3,act='bd',rest=0)); add('P3 45 s',dict(phase=3,act='bd',loadS=45)); add('P1 45 s',dict(phase=1,loadS=45))
for g,a,sh in ((['WB'],[],''),(['WB'],['S2'],''),(['WB'],['S2','CO'],''),([],['TB'],''),([],['TS'],''),(['WQ'],[],''),(['NS'],[],''),(['SS','WB'],[],''),([],['S3','CO','A2'],'track')): add('P3 no '+'+'.join(g)+' plus '+'+'.join(a),dict(phase=3,act='bd',gone=g,add=a,show=sh))
for m in ('set','random'):
    add(f'P3 3 beer {m}',dict(phase=3,beers=3,act='bd',mode=m)); add(f'P3 both {m}',dict(phase=3,load='both',act='bcdn',mode=m)); add(f'P2 both {m}',dict(phase=2,load='both',act='bcn',mode=m)); add(f'P3 CO+S2 {m}',dict(phase=3,act='bd',gone=['WB'],add=['S2','CO'],mode=m)); add(f'P3 AA {m}',dict(phase=3,load='AA',act='bd',mode=m))
add("P1 opposing",dict(phase=1)); [L.jobs.pop() for _ in range(6)]
for d in (one,b4,full): L.add("P1 opposing",dict(phase=1),s,d,mx=["><","<>"]); L.add("P2 next",dict(phase=2,show="next",act="b"),s,d); L.add("P3 next",dict(phase=3,show="next",act="bd"),s,d,mx=MX)
L.save('runs/t1.json')
