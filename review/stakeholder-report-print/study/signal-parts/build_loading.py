# The loading page. Results: final map page (map-95/index.html), one order at a time, run 2026-12-25.
import json, os, runpy
g = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_hut.py'))
# minutes from the order until the can is ready to take, the person not counted. Medians: 45 s + 45 s (can is down when the train leaves);
# 20 s + 26 s plus 0.32 min, because the wall lift now lowers the can after the train has left (1.74, 1.85, 1.53, 0.45, 4.86 in the model).
# Orders per bar, base / changed: Phase 1 and 2 clockwise, to B 128 / 128; Phase 3 B 251 / 233, D 251 / 235 (a loaded train waits at D), D without it 40 / 40
RES = [('Phase 1, B', 2.5, 2.1), ('Phase 2, B', 2.6, 2.2), ('Phase 3, B', 2.1, 1.9), ('Phase 3, D, train waiting', 0.8, 0.8), ('Phase 3, D, none waiting', 5.5, 5.2)]
g['sheet']('loading.html', g['R']('loading_part.html').replace('/*RES*/', json.dumps(RES)), 'LOADING AND UNLOADING CYCLE TIMES', 'Moving the slow lift travel outside the train stop reduces the cycle time. The revised interlocks require a safety review before construction.'); print(RES)
