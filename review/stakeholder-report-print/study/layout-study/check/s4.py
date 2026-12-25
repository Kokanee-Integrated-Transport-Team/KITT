import json
L=[dict(id='base',gone=[],add=[])]; M=['>>>>','><>>','<<>>','><><']
C=[dict(layout='base',phase=3,load=ld,act=a,to=t,mixes=M,seeds=[31]) for ld in('A','both') for t,A in (('n',('n','bdn')),('d',('d','bd')),('c',('c','bdc')),('b',('b','bd'))) for a in A]
C+=[dict(layout='base',phase=2,load=ld,act=a,to=t,mixes=['>','<'],seeds=[31,32]) for ld in('A','both') for t,A in (('n',('n','bn')),('c',('c','bc')),('n',('cn','bcn'))) for a in A]
json.dump(dict(layouts=L,rounds=dict(coarse=dict(cells=C)),chunk=24),open('s4.json','w'))
