# The wye and triangle page. The track comes from the map page.
import io, json, os, re, runpy
D = os.path.dirname(os.path.abspath(__file__)); g = runpy.run_path(os.path.join(D, 'build_hut.py'))
src = io.open(os.path.join(D, '..', 'train-paths', 'index.html'), encoding='utf-8').read(); i = src.index('const P={')
P = dict(re.findall(r"(\w+):'(M[^']+)'", src[i:src.index('};', i)]))
g['sheet']('wye.html', g['R']('wye_part.html').replace('/*PATHS*/', json.dumps(P)), 'TURNING A TRAIN: THE WYE AND THE TRIANGLE', 'Two places where a train can turn around, and why one piece of track there needs its own power.')
