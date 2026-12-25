"""lists.py: sets of runs. A set = rows (name, page, var, par) x kinds x seeds. The same start in every row, so rows can be compared pair by pair."""
import itertools
M3=[''.join(p) for p in itertools.product('><',repeat=4)]
B={'page':'base.html','var':{'gone':[],'add':[],'hold':1},'par':{}}
def N(gone=(),**par): return {'page':'index.html','var':{'gone':list(gone),'add':['TB']},'par':par}
KN={'oneb':8000,'one':1000,'two':2000,'four':3000,'ten':4000,'hour':5000,'nocan':6000,'all1':7000}
SETS={}
def S(name,rows,kinds,n,base,phase=3,act='bd',size=16,**kw): SETS[name]=dict(rows=rows,kinds=kinds,n=n,base=base,phase=phase,act=act,size=size,**kw)
def jobs(name):
    q=SETS[name]
    if q.get('gen'): return q['gen']()
    o=[]; act=q['act']; ph=q['phase']
    for s in range(q['n']):
        for rn,row in q['rows'].items():
            for kd in q['kinds']:
                for mi,m in enumerate(M3 if ph==3 else ['>','<']):
                    tos=list(act) if kd in('one','nocan') else ['*']
                    if kd=='one' and q.get('half'): tos=[act[(s+mi)%len(act)]]
                    if kd=='oneb': tos=['b']
                    for ti,to in enumerate(tos):
                        j=dict(id='|'.join([rn,kd,m,to,str(s)]),phase=ph,load=q.get('load','A'),act=act,to=to,seed=q['base']+KN[kd]+s*64+mi*4+ti)
                        if ph==3: j['dirs']=dict(zip(('b1','b2','fr','pa'),m))
                        else: j['way']=1 if m=='>' else -1
                        L=len(act); k=(s*7+mi*3)
                        if kd=='two': j['dests']=[act[(k+s//L)%L],act[(k+mi)%L]]; j['burst']=2
                        if kd=='four': j['dests']=[act[(k*(i+1)+i*(s+1)+(s>>i&1))%L] for i in range(4)]; j['burst']=4
                        if kd=='ten': j['dests']=[act[(k*(i+1)+i*(s+1)+(s>>(i%4)&1))%L] for i in range(6)]; j['burst']=6; j['every']=600; j['cap']=7200
                        if kd=='hour': j['hour']=1
                        j.update(q.get('extra',{}))
                        par=dict(row['par'])
                        if kd=='nocan': par['pre']=0
                        o.append(dict(s=s,page=row['page'],var=row['var'],par=par,j=j,size=q['size'],warm=q.get('warm',[1500,1800])))
    return o
exec(open(__file__.replace('lists.py','sets.py')).read())
