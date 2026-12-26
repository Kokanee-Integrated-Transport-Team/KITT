from lists2 import *; l=L()
for c in (3,6):
    for m in ('dump','real'):
        for k in (0,1,2): l.add(cfg(2,c,m,opt={'mixTo':k}),{'kind':'burst','n':24},'',4)
for c in (1,3,6): l.add(cfg(2,c,'dump'),{'kind':'burst','n':24},'b',3)
l.save('runs/c1.json')
