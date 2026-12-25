import sys,cProfile,pstats
sys.path[:0]=['C:/Users/Matthew/Ron/KITT-dispatcher']
from tests.unit import test_traffic_planner as t
r=t.railway("><><",7); r.order(1,"B"); r.order(2,"D")
p=cProfile.Profile(); p.enable(); r.run(70); p.disable()
print(r.last.plans,r.delivered); pstats.Stats(p).sort_stats('cumtime').print_stats(28)
