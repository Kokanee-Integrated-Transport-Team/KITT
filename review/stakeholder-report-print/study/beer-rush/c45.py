from lists2 import *; l=L()
for tr in (2,3):                                            # Creston as second loading place; cars 1, 2 sidings as drawn, 4 and 6 with the longer Creston siding
    for c in (1,2,4,6):
        for m,n in (('dump',5),('real',3)): l.add(cfg(tr,c,m,load='both',**({'siteC':1} if c>2 else {})),{'kind':'burst','n':24},'',n)
for tr in (2,3):
    for c in range(1,7):
        for n in (4,9): l.add(cfg(tr,c,'dump'),{'kind':'burst','n':n},'',5)
        for to in 'bd': l.add(cfg(tr,c,'dump'),{'kind':'burst','n':1},to,8)
        l.add(cfg(tr,c,'real'),{'kind':'burst','n':9},'',3)
l.jobs.sort(key=lambda j:j['seed']); l.save('runs/c4.json')
l=L()
for p in (10,20,30):
    for tr in (2,3):
        for c in (1,2,3,6): l.add(cfg(tr,c,'dump'),{'kind':'rate','perH':p,'hours':1.5,'cap':7200},'',3)
for p in (10,20):
    for c in (1,3): l.add(cfg(2,c,'real'),{'kind':'rate','perH':p,'hours':1.5,'cap':7200},'',3)
l.jobs.sort(key=lambda j:j['seed']); l.save('runs/c5.json')
