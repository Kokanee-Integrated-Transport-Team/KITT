# The loading page. Results come from dwell.sh (45 s and 20 s at each lift).
import json, os, runpy
g = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_hut.py'))
# medians of 30 orders each, from dwell2.sh: 45 s + 105 s, 45 s + 45 s, 20 s + 20 s at the two lifts
RES = [('Phase 1', 3.8, 2.8, 1.9), ('Phase 2', 3.7, 2.1, 1.3), ('Phase 3, B', 6.1, 5.0, 3.5), ('Phase 3, D', 12.7, 11.5, 11.1)]
g['sheet']('loading.html', g['R']('loading_part.html').replace('/*RES*/', json.dumps(RES)), 'FASTER LOADING, STILL SAFE', 'Do the slow part while no train is waiting. The safety checks do not change.'); print(RES)
