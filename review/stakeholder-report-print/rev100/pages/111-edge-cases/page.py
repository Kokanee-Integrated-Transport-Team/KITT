import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

# night shift, job rush-24-7, results file of 27 December 2026 (22:46 UTC); middle beer delivery time, min, for 1 to 6 beer cars
R = {('2', 'd'): [41.62, 31.87, 29.68, 29.57, 29.57, 30.63], ('2', 'a'): [40.93, 27.77, 24.67, 22.75, 23.63, 23.58],
     ('3', 'd'): [32.58, 27.33, 27.18, 27.42, 29.97, 30.38], ('3', 'a'): [31.65, 22.42, 22.78, 22.03, 23.50, 23.75]}

s = S(960, 296)
# 24 cans
for i in range(24):
    x = i*18.5; s.r(x, 0, 13, 22, '#f6c35b', '#9a6206', 1, 2); s.l(x+2, 5, x+11, 5, '#fff', 1.2)
s.t(0, 38, '24 cans: one full fridge as designed (capacity not decided). All ordered at once.', 12, GR)
def box(y, head, lines, c=GR, dash=''):
    s.r(0, y, 444, 18 + 14*len(lines) + 6, '#fff', c, 1.5, 0, dash); s.t(8, y+16, head, 12.5, INK, 600, 'start', 0)
    for i, l in enumerate(lines): s.t(8, y+31+14*i, l, 12, GR, 400, 'start', 0)
    return y + 18 + 14*len(lines) + 6
y = box(50, 'Queue on the Pi (Orders tab), merged', ['special guests first, then first come, first served; 1 to 24 beers per order', 'one order served at a time on main (one fridge, one lift)', 'more than the fridge holds: 1 beer, a partial order, or the big-order question'], GN)
s.ar(222, y, 222, y+16, BL, 1.4)
y = box(y+18, 'Traffic planner, dry run', ['each order to the beer train that delivers first over a whole plan', 'wider search while a beer is on order', 'long trains start no lap unless they have stood 25 min'], GN)
s.ar(222, y, 222, y+16, BL, 1.4)
y = box(y+18, 'Right of way, then the command station', ['block by block; a refusal holds the train and causes a new plan'], GN)
s.t(0, y+18, 'Not reconciled: the queue serves one order at a time; the simulation runs 2 or 3 beer trains on them.', 12, RD)
# chart
X0, Y0, CW, CH = 530, 262, 380, 200
def px(i): return X0 + 20 + i*(CW-40)/5
def py(v): return Y0 - v/45*CH
s.t(500, 12, '24 beers at once: middle beer delivery time, min', 12.5, INK, 600)
for v in range(0, 46, 15):
    s.l(X0, py(v), X0+CW, py(v), LG, 1); s.t(X0-6, py(v)+4, str(v), 12, GR, 400, 'end')
for i in range(6): s.t(px(i), Y0+16, str(i+1), 12, GR, 400, 'middle')
s.t(X0+CW/2, Y0+32, 'beer cars per train', 12, GR, 400, 'middle')
ST2 = {('2', 'd'): (GR, ''), ('2', 'a'): (GR, '5 3'), ('3', 'd'): (BL, ''), ('3', 'a'): (BL, '5 3')}
for k, v in R.items():
    c, d = ST2[k]; s.p('M' + 'L'.join(f'{px(i):.1f} {py(t):.1f}' for i, t in enumerate(v)), c, 1.8, dash=d)
    for i, t in enumerate(v): s.c(px(i), py(t), 2.6, c, c, 0)
s.t(px(0)+8, py(41.62)+4, '41.6', 12, GR); s.t(px(3), py(22.03)+18, '22.0', 12, BL, 600, 'middle')
lx = 744
for j, (k, n) in enumerate([(('2', 'd'), '2 trains, lifts as designed'), (('2', 'a'), '2 trains, all cans unloaded at once'), (('3', 'd'), '3 trains, lifts as designed'), (('3', 'a'), '3 trains, all cans unloaded at once')]):
    c, d = ST2[k]; yy = 30 + 15*j; s.l(lx-30, yy-4, lx-6, yy-4, c, 1.8, d); s.t(lx, yy, n, 12, c)
h = s.html()
g = table(['Edge case', 'What the software does', 'Beer delivery time', 'Why it matters'], [
    ('24 beers at once, 2 or 3 beer trains', 'as drawn above; 1173 simulated runs, 0 unsafe; with 3 one-car trains 6 beers of 1152 were not delivered', 'middle 22.0 to 41.6 min; one beer in ten slower than 37.0 to 74.4 min', 'sets the number of beer trains and cars, and with them the siding lengths'),
    ('24 beers at once, Phase 1 (one beer train)', 'same queue and planner, one train', 'not simulated yet', 'Phase 1 is built first'),
    ('Office day: 0.5 to 12 orders an hour, busiest in the evening (assumed)', 'normal service on the Phase 3 layout options', 'whole day, 2 beer trains: middle 2.4, slow tenth 9.8 min; 1 train: 8.6 and 40.7 min', 'the daily load, for comparison with a burst'),
    ('More beer ordered than the fridge holds', 'nothing free: only 1 beer may queue; some free: a partial order; big-order question, never waited for; no stock limit until the fridge sensors are commissioned', 'not simulated yet', 'a big order can empty the fridge; orders behind it wait for a restock'),
    ('Special guest orders during a rush', 'goes ahead of every open order, never ahead of a started one', 'not simulated yet', 'a client is served first'),
    ('An order is cancelled', 'the beer is still delivered; no can returns to the fridge (host, 27 December)', 'unchanged', 'no return path is needed'),
    ('Both beer trains driven by hand', 'an order goes only to a beer train nobody is driving; with both driven it waits', 'not simulated yet', 'hand driving holds deliveries')], (200, 360, 220, None))
h += '<div style="margin-top:6px">' + g + '</div>'
foot = ('Simulation only: night shift jobs "24 beers at once" (running, round 49 of at most 112) and "a day at the office", results of 27 December; the result files do not name the phase of the 24-beer case. '
        '"All cans unloaded at once" is a simulation option, not a designed unloader. Middle: half the beers are faster. Sources: night shift summary and results; KITT LINK and traffic planner documents on main; fact sheet E; host marks.')
finish(__file__, land('Edge Cases: Many Orders at Once', h, foot=foot))
