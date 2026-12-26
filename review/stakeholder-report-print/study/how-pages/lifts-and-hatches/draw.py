"""Writes 43-lifts-and-hatches.html.   python -I draw.py"""
import importlib, io, os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.dont_write_bytecode = True
import kit
N = [m for m in ('p1a', 'p1b', 'p2a', 'p2b', 'p3a', 'p3b', 'p4a', 'p4b', 'p5a', 'p5b', 'p6a', 'p6b', 'p7a', 'p7b', 'p8a', 'p8b') if os.path.exists(os.path.join(D, m + '.py'))]
h = [importlib.import_module(m).make() for m in N]
h[0] = h[0].replace('<section class="wide lh">', '<section class="wide lh">' + kit.CSS, 1)
io.open(os.path.join(D, '43-lifts-and-hatches.html'), 'w', encoding='utf-8', newline='\n').write(''.join(h)); print(len(h), 'pages', ' '.join(N))
