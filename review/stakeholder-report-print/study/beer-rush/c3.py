from lists2 import *; l=L()
for tr in (2,3):
    for c in range(1,7):
        for m,n in (('dump',8),('real',6),('map',4),('both',4)): l.add(cfg(tr,c,m),{'kind':'burst','n':24},'',n)
        for m in ('dump','real'):
            for to in 'bd': l.add(cfg(tr,c,m),{'kind':'burst','n':24},to,3)
l.jobs.sort(key=lambda j:(j['to']!='',j['seed'])); l.save('runs/c3.json')
