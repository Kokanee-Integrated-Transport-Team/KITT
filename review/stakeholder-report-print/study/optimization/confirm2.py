"""confirm2.py: what does each part bring? (track, waiting can, rules for the long trains) Phases 1 and 2, same seeds as confirm.py"""
from confirm import *
save('runs/k2x.json',sb(['P1 1T A>B -0 +0 page can:all same','P2 2T A>B -0 +0 page can:all','P2 2T A>B -WB +0 page can:all','P2 2T A>B -WB +S2 page can:all'],240))
