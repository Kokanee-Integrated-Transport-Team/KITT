"""prooflist.py: the runs that are done both on the page (Edge) and in Node: all phases, loading and unloading places, directions, layouts, one, two and four orders"""
import json,random
R=random.Random(20261225); C=[]
M3=[a+b for b in ('>>','<<','><','<>') for a in ('>>','<<','><')]
def job(ph,load,act,to,m,s,**k):
    j={'id':'|'.join(map(str,[ph,load,act,to,m,s,*[f'{a}={b}' for a,b in k.items()]])),'phase':ph,'load':load,'act':act,'to':to,'seed':s,**k}
    if ph<3: j['way']=1 if m=='>' else -1
    else: j['dirs']=dict(zip(('b1','b2','fr','pa'),m))
    return j
def chunk(gone,add,jobs,pars=None,show=''): C.append(dict(n=len(C),var=dict(gone=gone,add=add),jobs=jobs,pars=pars or {},show=show))
s=30000
def S():
    global s; s+=1; return s
chunk([],[],[job(1,'A','b','b',m,S()) for m in '><'*6]); chunk(['WQ'],[],[job(1,'A','b','b',m,S()) for m in '><'*4])
for l in ('A','Creston','both'): chunk([],[],[job(2,l,'bcn',t,m,S()) for t in 'bcn' for m in '><'])
chunk(['WB'],[],[job(2,'A','b','b',m,S()) for m in '><'*3]); chunk(['WB'],['CO'],[job(2,'A','b','b',m,S()) for m in '><'*2]); chunk([],['TB'],[job(2,'A','bc',t,m,S()) for t in 'bc' for m in '><'])
chunk([],['S2'],[job(2,'both','bn',t,m,S()) for t in 'bn' for m in '><']); chunk([],[],[job(2,'A','b','b',m,S(),burst=4) for m in '><'])
for i in range(4): chunk([],[],[job(3,'A','bd',t,m,S()) for t in 'bd' for m in M3[i*3:i*3+3]])
for l in ('Creston','both'): chunk([],[],[job(3,l,'bcdn',t,R.choice(M3),S()) for t in 'bcdn'])
for g,a in ((['WB'],[]),(['WB','SS'],[]),(['NS'],[]),([],['TB']),([],['TS']),(['WB'],['S2','CO']),(['CR','NL'],[])): chunk(g,a,[job(3,'both' if 'CR' in g else 'A','bdn',t,R.choice(M3),S()) for t in 'bdn'])
chunk([],['S3','CO','A2'],[job(3,'A','bd',t,m,S()) for t in 'bd' for m in ('>>>>','>><<')],show='track')
chunk([],[],[job(3,'A','bd','*',m,S(),burst=4) for m in M3[:3]]); chunk([],[],[job(3,'A','bd','*',m,S(),burst=2) for m in M3[5:8]])
chunk([],[],[job(3,'A','bd',t,m,S()) for t in 'bd' for m in M3[6:9]],dict(slot=0,pre=0)); chunk(['WB'],['S2'],[job(3,'A','bd',t,R.choice(M3),S()) for t in 'bd'],dict(slot=0,pre=2,beamo=40,vw=4))
if __name__=='__main__': json.dump(C,open('sim/proof_list.json','w')); print(len(C),'pages',sum(len(c['jobs']) for c in C),'runs')
