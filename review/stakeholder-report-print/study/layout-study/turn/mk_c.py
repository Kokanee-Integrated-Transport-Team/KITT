import json
L=[dict(id='base plus TB+TS',gone=[],add=['TB','TS']),dict(id='base plus S2+CO+TS',gone=[],add=['S2','CO','TS'])]
M=['>>>>','<<<<','><><','>><>','<<>>','><<>']
C=[dict(layout=l['id'],phase=3,load='A',act=a,to='b',mixes=M,seeds=[3]) for l in L for a in('b','bd','bcd')]+[dict(layout=l['id'],phase=3,load='A',act=a,to='d',mixes=M,seeds=[3]) for l in L for a in('bd','bcd')]
json.dump(dict(layouts=L,rounds=dict(a=dict(cells=C)),chunk=12),open('turn/mc.json','w'))
