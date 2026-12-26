"""cost.py: price(design, 'total'|'to_spend') -> [low, middle, high] in dollars, from costs.json alone"""
import json,os
C=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'costs.json'),encoding='utf-8'))
def price(d,k='total'):
    p=d['phase']; v=list(C['base'][str(p)][k]); ad=lambda x,f=1:[a+f*b for a,b in zip(v,x)]
    for g in d['gone']:
        if g in('CR','NL'): continue
        r=C['remove'][g]; v=ad(r['to_spend_phase1'] if g=='WQ' and p==1 and k=='to_spend' else r['price'],-1)
    for a in d['add']: v=ad(C['add'][a]['price'])
    cr='Creston' in d['load'] or d['load']=='both'
    if cr and 'CR' not in d['gone']: v=ad(C['siding_Creston']['price'])
    if 'n' in d['act'] and 'NL' not in d['gone']: v=ad(C['siding_Nelson']['price'])
    for u in d['act']:
        if u in 'cn': v=ad(C['unload'][u]['price'])
    if p==3 and 'd' not in d['act']: v=ad(C['unload']['d']['price'],-1)
    for l in {'AA+Creston':['AA','both']}.get(d['load'],[d['load']]): v=ad(C['load'][l]['price'])
    n=d['beers']; t=C['beer_train']
    if p>1 and n<2: v=ad(t['second'][k if k=='to_spend' else 'price'],-1)
    if n>2: v=ad(t['third']['price'])
    return [round(x) for x in v]
if __name__=='__main__':
    from space import *
    for p in(1,2,3):
        X=[(price(d)[1],name(d)) for d in designs(p)]; print(p,min(X),max(X))
