# The loading page. Results come from dwell.sh (45 s and 20 s at each lift).
import json, os, runpy
g = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_hut.py'))
# minutes from the order until the can is ready to take, the person not counted. Medians of 30 orders, dwell2.sh: 45 s + 45 s (can is down when the train leaves);
# 20 s + 26 s plus 0.3 min, because the wall lift now lowers the can after the train has left (2.1, 1.4, 3.9, 10.5 in the model)
RES = [('Phase 1', 2.8, 2.4), ('Phase 2', 2.1, 1.7), ('Phase 3, B', 5.0, 4.2), ('Phase 3, D', 11.5, 10.8)]
g['sheet']('loading.html', g['R']('loading_part.html').replace('/*RES*/', json.dumps(RES)), 'LOADING AND UNLOADING CYCLE TIMES', 'Moving the slow lift travel outside the train stop reduces the cycle time. The revised interlocks require a safety review before construction.'); print(RES)
