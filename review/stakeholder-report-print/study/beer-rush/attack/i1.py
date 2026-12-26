import sys,json; sys.path.insert(0,'.')
from lists2 import *
A=json.load(open('attack/a1.json')); MX={(j['id'].split()[1],j['seed']):j['mix'] for j in A['jobs']}   # same seeds and directions as the attack list, so the runs are pairs
def make(out,trs,cs,I,seeds,lifts='dump',n=24,to=''):
    l=L()
    for sd in seeds:
        for tr in trs:
            for c in cs:
                for k,(o,x) in I.items():
                    o={a:(c if b=='NC' else b) for a,b in o.items()}; s=cfg(tr,c,x or lifts,opt=o); nm='P3 T%d C%d %s %s'%(tr,c,x or lifts,k); l.setups[nm]=s; m=MX.get(('T%d'%tr,sd)) or MX[('T%d'%tr,1001+(sd-1001)%8)]
                    l.jobs.append({'id':'|'.join([nm,'burst%d'%n,to or 'mix',m,str(sd)]),'s':nm,'mix':m,'seed':sd,'demand':{'kind':'burst','n':n,**({} if to else {'mixed':1})},'to':to,'cap':400})
    l.save(out)
I={'long':({'dest':'long'},''),'split':({'dest':'split'},''),'short':({'dest':'short'},''),'preD':({'preK':'NC'},''),'preAD':({'preK':'NC','preA':1},''),'allU':({'allU':1},''),'mix3':({'mixTo':3},''),'rev':({'revP':60},'')}
if __name__=='__main__': make('attack/i1.json',(2,),(3,6),I,range(1001,1007))
