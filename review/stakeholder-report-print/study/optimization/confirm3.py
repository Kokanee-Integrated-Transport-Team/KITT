"""confirm3.py: how much do the laps cost? Phase 2 with a shorter rest of FREIGHT-01 between laps (PAR.slot2, seconds; map-next: 1800), Phase 3 with long trains that never rest; and Phase 3 without the south office siding. Same seeds as confirm.py"""
from confirm import *
D=['P2 2T A>B -WB +0 next can:all']
for s in (0,600,1200): save(f'runs/k2s{s}.json',sb(D,120,pars=dict(slot2=s)))
save('runs/k3y.json',sb(['P3 2T A>BD -0 +0 run can:all','P3 2T A>BD -WB +S2 run can:all','P3 2T A>BD -WB,SS +0 next can:all'],96))
