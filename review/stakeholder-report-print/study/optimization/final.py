"""final.py: run lists of the finalists. Seeds 83000+ (not used in the selection). f = 2 single orders + 4 at once; f45 = the same with 45 s loading; e = an evening of 2 h with 10 and 20 orders per hour"""
from race import *
import re
B={name(d):d for p in(1,2,3) for d in designs(p)}; B.update({name(d):d for d in refs()})
P1=[n for n in B if n.startswith('P1')]
P2='''P2 2T A>B -0 +0 page can:no
P2 2T A>B -0 +0 page can:all
P2 2T A>B -WB +0 page can:all
P2 2T A>B -WQ,WB +0 page can:all
P2 2T A>B -WB +0 next can:all
P2 2T A>B -WB +S2 next can:all
P2 2T A>B -WB +TB next can:all
P2 2T A>B -0 +S2 next can:all
P2 2T AA>B -WB +S2 next can:all
P2 2T both>B -WB,CR +0 next can:all
P2 2T both>B -0 +0 next can:all
P2 2T both>B -WB +S2 next can:all
P2 1T A>B -WB +0 next can:all
P2 1T A>B -WB +S2 next can:all
P2 2T A>BC -0 +0 page can:no
P2 2T A>BC -WQ +0 page can:all
P2 2T A>BC -WQ +S2 page can:all
P2 2T A>BC -0 +S2 next can:all
P2 2T both>BC -WQ,CR +0 page can:all
P2 2T both>BC -0 +S2 next can:all
P2 2T A>BN -0 +0 page can:no
P2 2T A>BN -WQ,WB,NL +0 page can:all
P2 2T A>BN -WB,NL +S2 next can:all
P2 2T Creston>BN -WQ,WB,CR,NL +S2 page can:all
P2 2T Creston>BN -WB +S2 next can:all
P2 2T Creston>BN -WQ,WB +S2 next can:all
P2 2T Creston>BN -WQ,WB +S2,TB next can:all
P2 2T both>BN -WB,NL +S2 next can:all
P2 2T A>BCN -0 +0 page can:no
P2 2T A>BCN -WQ,NL +0 page can:all
P2 2T A>BCN -WQ,NL +S2 page can:all
P2 2T Creston>BCN -WQ,CR,NL +S2 page can:all
P2 2T both>BCN -NL +S2 next can:all'''.split('\n')+[name(d) for d in refs() if d['phase']==2]
def go(tag,names,n,ev=6):
    D=[B[x] for x in names]
    save(f'runs/{tag}.json',jobs(D,1000,n)); save(f'runs/{tag}_45.json',jobs(D,1000,n//2,dict(loadS=45)))
    save(f'runs/{tag}_e.json',*[jobs(D,2000,ev,{},'',dict(kind='rate',perH=h,hours=2)) for h in(10,20)])
def fix(p):   # evening: two rates in one list need different ids
    L=json.load(open(p)); 
    for j in L['jobs']: j['id']+='|'+str(j['demand']['perH'])
    json.dump(L,open(p,'w'))
if __name__=='__main__':
    if sys.argv[1]=='1': go('f1',P1,120,20); fix('runs/f1_e.json')
    if sys.argv[1]=='2': go('f2',P2,60,10); fix('runs/f2_e.json')
