# The 24 V page. Facts: review/drafts/host-questions-2026-12-25/track-electrics.md section 3 and its check B3 (4 A fuse, Class 2).
import os, runpy
g = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_hut.py'))
g['sheet']('power24.html', g['R']('power24_part.html'), '24 V ALONG THE TRACK', 'How the lifts get their power: one supply and one fused pair of wires for each machine.')
