"""modes.py: the plan of each phase, run in the three ways on the same track, orders and seeds"""
from lists import *
W=[('one',{'kind':'one','n':5}),('b4',{'kind':'burst','n':4,'rep':2}),('r10',{'kind':'rate','perH':10,'hours':2}),('r20',{'kind':'rate','perH':20,'hours':2}),('r30',{'kind':'rate','perH':30,'hours':2}),('idle',{'kind':'idle','hours':2})]
L=List()
for i in range(8):                                                                # round by round, so that it may be stopped at any time
    for p,act in ((1,'b'),(2,'b'),(3,'bd')):
        if p==3 and i>=4: continue
        for m,n in (('','dispatcher'),('set','set routes'),('random','random routes')):
            for _,d in W: L.add(f'P{p} {n}',dict(phase=p,act=act,mode=m),[80001+i*3+k for k in range(1 if p==3 else 3)],d)
if __name__=='__main__': L.save('runs/modes.json')
