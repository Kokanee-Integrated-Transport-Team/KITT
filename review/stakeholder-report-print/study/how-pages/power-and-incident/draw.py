# python -I draw.py : writes power-and-incident.html from p01.py to p14.py
import importlib, io, os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); import kit
P = [importlib.import_module(f'p{i:02d}').make() for i in range(1, 30) if os.path.exists(os.path.join(D, f'p{i:02d}.py'))]
io.open(os.path.join(D, 'power-and-incident.html'), 'w', encoding='utf-8', newline='\n').write(P[0].replace('<div class="pw">', kit.CSS + '<div class="pw">', 1) + ''.join(P[1:])); print(len(P), 'pages')
