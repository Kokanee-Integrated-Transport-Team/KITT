from lists2 import *; l=L()
for tr in (2,3):
    for c in range(1,7):
        for m in ('map','real','dump'): l.add(cfg(tr,c,m),{'kind':'burst','n':24},'',4)
        l.add(cfg(tr,c,'map'),{'kind':'burst','n':1},'b',4); l.add(cfg(tr,c,'map'),{'kind':'burst','n':1},'d',4)
l.save('runs/c0.json')
