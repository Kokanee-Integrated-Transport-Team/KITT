from lists2 import *; l=L()
for ph,tr in ((1,1),(2,2)):
    for c in range(1,7):
        for m in ('map','real','dump','both'):
            for n in (1,4,9,24): l.add(cfg(tr,c,m,ph),{'kind':'burst','n':n},'b',6)
l.save('runs/p1.json')
