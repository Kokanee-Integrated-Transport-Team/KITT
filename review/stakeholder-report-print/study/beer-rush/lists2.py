"""lists2.py: run lists for run2.js. cfg(trains, cars, lifts, phase, **more) -> set-up; site A as long as the train needs (cars 1, 2: as drawn)."""
import json
MX2=['>><>','<><<','><>>','<<><','>>>>','><<<','<>>>','<<<<']            # b1 b2 fr pa, half of the trains each way overall
MX3=[m+('>' if i%2 else '<') for i,m in enumerate(MX2)]
def site(c): return '' if c<3 else 'S' if c==3 else 'W'
def cfg(tr,c,lifts,phase=3,**k):
    s={'phase':phase,'beers':tr,'cars':c,'lifts':lifts,'siteA':site(c)}; s.update(k); return s
def name(s):
    n='P%d T%d C%d %s'%(s['phase'],s['beers'],s['cars'],s['lifts'])
    for k in ('load','siteC','act','opt'):
        if s.get(k): n+=' '+k+str(s[k]).replace(' ','')
    if s['siteA']!=site(s['cars']): n+=' site'+(s['siteA'] or '0')
    return n
class L:
    def __init__(s): s.setups={}; s.jobs=[]
    def add(s,c,demand,to,seeds,mx=None):
        n=name(c); s.setups[n]=c; mx=mx or (['>','<'] if c['phase']<3 else MX3 if c['beers']==3 else MX2)
        d=demand['kind']+str(demand.get('n',demand.get('perH')))
        for sd in range(seeds):                       # paired: the same seed and the same directions in every set-up
            m=mx[sd%len(mx)]; s.jobs.append({'id':'|'.join([n,d,to or 'mix',m,str(sd+1)]),'s':n,'mix':m,'seed':sd+1,'demand':dict(demand,mixed=1) if not to and demand['kind']=='burst' else demand,'to':to,'cap':400,**({'warm':[1500,1500]} if demand.get('n')==1 else {})})
    def save(s,p):
        ids=set(); s.jobs=[j for j in s.jobs if not (j['id'] in ids or ids.add(j['id']))]
        json.dump({'setups':s.setups,'jobs':s.jobs},open(p,'w')); print(p,len(s.setups),'set-ups',len(s.jobs),'runs')
