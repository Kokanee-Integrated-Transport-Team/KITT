import json
L=[('base',[]),('base plus TB+TS',['TB','TS']),('base plus S2+CO',['S2','CO']),('base plus CO',['CO'])]
LL=[dict(id=i,gone=[],add=a) for i,a in L]
C=[dict(layout=i,phase=3,load='A',act='bd',to=t,mixes=['>>>>','<<<<','><><'],seeds=[5]) for i,_ in L for t in 'bd']+[dict(layout=i,phase=2,load='both',act='bcn',to='c',mixes=['>','<'],seeds=[5]) for i,_ in L]
for s in ('blocks','track'): json.dump(dict(layouts=LL,rounds=dict(a=dict(cells=C)),chunk=12,show=s),open('turn/x_%s.json'%s,'w'))
