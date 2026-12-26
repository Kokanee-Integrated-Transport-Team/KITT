from lists2 import *; l=L()
for c in range(1,7):
    for to in 'bd': l.add(cfg(2,c,'map'),{'kind':'burst','n':1},to,8)
l.save('runs/c2.json')
