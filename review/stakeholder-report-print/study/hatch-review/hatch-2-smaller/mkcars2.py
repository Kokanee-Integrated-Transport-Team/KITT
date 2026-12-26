"""more seeds for two 6-car beer trains in Phase 2: how often do all trains stand still? bursts of 24 beers"""
import sys; sys.path.insert(0,'C:/Users/Matthew/Ron/out-2026-12-24/beer-rush'); sys.dont_write_bytecode=True
from lists2 import *
l=L()
for c in (6,3): l.add(cfg(2,c,'map',2),{'kind':'burst','n':24},'b',80)
l.save('runs/cars2.json')
