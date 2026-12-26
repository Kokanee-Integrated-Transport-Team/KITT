"""t2.py: the circling fault of the page's dispatcher with several orders open, and possible cures"""
from lists import *
L=List(); W=[{'kind':'rate','perH':10,'hours':2},{'kind':'burst','n':4,'rep':2},{'kind':'one','n':5}]
V={'page':{},'fix':{'fix':1}}
for i in range(3):
    for n,v in V.items():
        for d in W: L.add('P3 '+n,{'phase':3,'act':'bd',**v},[80001+3*i],d)
L.save('runs/t2.json')
