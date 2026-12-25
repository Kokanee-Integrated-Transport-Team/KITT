import json
M=['>>>>','><>>','<<>>','><><','>><<','<<<<','><<>','>>><']
L={}; C=[]
def lay(g,a): 
    i=('no '+'+'.join(g) if g else 'base')+(' plus S2' if a else ''); 
    if len(g)==6: i='all sidings out'+(' plus S2' if a else '')
    L[i]=dict(id=i,gone=g,add=['S2'] if a else []); return i
# 1 the D orders of the sample again, 2 the Creston turn every way round
for g in (['SS'],['NS','SS'],['WB','NS','SS']):
    for ld in ('A','Creston'): C.append(dict(layout=lay(g,0),phase=3,load=ld,act='bdn',to='d',mixes=M,seeds=[99,5]))
C.append(dict(layout=lay([],0),phase=3,load='A',act='bd',to='d',mixes=M,seeds=[99]))
json.dump(dict(layouts=list(L.values()),rounds=dict(coarse=dict(cells=C)),chunk=24),open('s1.json','w'))
L={};C=[]
for g in ([],['CR'],['NL'],['CR','NL']):
    for ld in ('Creston','both'):
        C.append(dict(layout=lay(g,0),phase=3,load=ld,act='bdn',to='n',mixes=M,seeds=[5,6])); C.append(dict(layout=lay(g,0),phase=2,load=ld,act='bn',to='n',mixes=['>','<'],seeds=[5,6,7,8,9,10]))
json.dump(dict(layouts=list(L.values()),rounds=dict(coarse=dict(cells=C)),chunk=24),open('s2.json','w'))
