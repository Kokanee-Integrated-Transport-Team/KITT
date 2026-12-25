"""lists.py: helper to write run lists for sim/run.js. from lists import *; L=List(); L.add(name, setup, mixes, seeds, demand, to=''); L.save(path)"""
import json,itertools
M4=[a+b for b in ('>>','<<','><','<>') for a in ('>>','<<','><','<>')]          # b1 b2 fr pa: all 16 mixes
def mixes(phase,beers=2):
    if phase<3: return ['>','<']
    if beers==3: return [m+('>' if i%2 else '<') for i,m in enumerate(M4)]          # b3 last: 8 one way, 8 the other
    if beers==1: return [a+'>'+b for b in ('>>','<<','><','<>') for a in '><']
    return M4
class List:
    def __init__(s): s.setups={}; s.jobs=[]
    def add(s,name,setup,seeds,demand,to='',mx=None,tag=''):
        assert s.setups.get(name,setup)==setup,name; s.setups[name]=setup; d=''.join(str(v) for v in demand.values() if not isinstance(v,list))
        for sd in seeds:
            for m in mx or mixes(setup['phase'],setup.get('beers',2)): s.jobs.append({'id':'|'.join([name,d,to or '*',m,str(sd)]+([tag] if tag else [])),'s':name,'mix':m,'seed':sd,'demand':demand,'to':to})
    def save(s,p): json.dump({'setups':s.setups,'jobs':s.jobs},open(p,'w')); print(p,len(s.setups),'set-ups',len(s.jobs),'runs')
