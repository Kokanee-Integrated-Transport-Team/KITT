import json,sys; sys.path.insert(0,'..')
from mkrunlist import *
A=[[],['WQ'],['SS'],['NS'],['CR'],['NL'],['NS','SS'],S]
L=[l for l in LAY if l['gone'] in A]
sel={1:['A'],2:['A','Creston','both'],3:['A','Creston','both']}
def arr(l,ph,load,act): return (ph,load,act) in {(1,'A','b'),(2,'A','b'),(2,'Creston','n'),(2,'both','bcn'),(3,'A','bd'),(3,'Creston','n'),(3,'both','bcdn')}
c,U=cells(L,['>>>>','><>>','<<>>','><><'],[99],[99,98],[99,98,97],arr=arr)
json.dump(dict(layouts=[*({**{l['id']:l for l in L},**U}).values()],study=[l['id'] for l in L],rounds=dict(sample=dict(cells=c),coarse=dict(cells=c)),chunk=24),open('../sample.json','w')); print(count(c))
