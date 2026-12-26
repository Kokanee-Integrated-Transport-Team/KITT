"""run list with the multi-car simulator (copy of beer-rush): 1, 3 and 6 beer cars, 24 beers at once to B, every can 30 s at each lift"""
import sys; sys.path.insert(0,'C:/Users/Matthew/Ron/out-2026-12-24/beer-rush'); sys.dont_write_bytecode=True
from lists2 import *
l=L()
for ph,tr in ((1,1),(2,2)):
    for c in (1,6): l.add(cfg(tr,c,'map',ph),{'kind':'burst','n':24},'b',12)
l.save('runs/cars.json')
