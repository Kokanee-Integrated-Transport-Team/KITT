"""run lists: single orders (5 per run) and four orders at once (2 rounds), both directions, 30 s stops, same seeds for every arrangement"""
import json,os
M4=[a+b for b in ('>>','<<','><','<>') for a in ('>>','<<','><','<>')]
one={'kind':'one','n':5}; b4={'kind':'burst','n':4,'rep':2}
def lst(phases,seeds):
    S={};J=[]
    for p in phases:
        n='P%d'%p; S[n]=dict(phase=p,act='bd' if p==3 else 'b',loadS=30,unloadS=30,fix=1)
        for sd in range(seeds if p<3 else 4):
            for d,t in ((one,'one'),(b4,'burst4')):
                if t=='burst4' and sd>=(seeds//2+1 if p<3 else 2): continue
                for m in (['>','<'] if p<3 else M4): J.append({'id':'|'.join([n,t,m,str(91001+3*sd)]),'s':n,'mix':m,'seed':91001+3*sd,'demand':d,'to':''})
    return {'setups':S,'jobs':J}
json.dump(lst((1,2),32),open('runs/p12.json','w')); json.dump(lst((3,),4),open('runs/p3.json','w'))
print(len(lst((1,2),32)['jobs']),len(lst((3,),4)['jobs']))
