import json
def L(a,g=[],lt=0): return dict(id=('no '+'+'.join(g) if g else 'base')+(' plus '+'+'.join(a) if a else '')+(' lt' if lt else ''),gone=g,add=a,**({'var':{'lt':1}} if lt else {}))
S=[L(['TB']),L(['TS']),L(['TB','TS']),L(['CO']),L(['S2','TB','TS']),L(['S2','CO','TS']),L(['TB','TS'],['WQ','WB','NS','SS','CR','NL']),L(['CO'],['WQ','WB','NS','SS','CR','NL'])]
T=[L(['TB'],lt=1),L(['TS'],lt=1),L(['TB','TS'],lt=1)]
C=[]
for l in S:
    i=l['id']
    if l['add']!=['TS']: C+=[dict(layout=i,phase=2,load=x,act='bcn',to=t,mixes=['>','<'],seeds=[7]) for x in('A','Creston','both') for t in 'bcn']
    C+=[dict(layout=i,phase=3,load=x,act='bdn',to=t,mixes=['>>>>','<<<<','><><','><>>'],seeds=[7]) for x in('A','both') for t in 'bdn']
D=[dict(layout=l['id'],phase=3,load='A',act='bd',to='b',mixes=['>>>>','<<<<','><><'],seeds=[7,8],turn=t) for l in T for t in('b1','b2','fr','pa')]
json.dump(dict(layouts=S+T,rounds=dict(a=dict(cells=C),t=dict(cells=D)),chunk=16),open('turn/t1.json','w'))
