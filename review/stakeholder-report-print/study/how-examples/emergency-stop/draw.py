# python -I draw.py : writes emergency-stop.html
import io, os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); import importlib, kit
P = [importlib.import_module(m).make() for m in ('p1', 'p2', 'p3', 'p4', 'p5', 'p6', 'p7', 'p8') if os.path.exists(os.path.join(D, m + '.py'))]
io.open(os.path.join(D, 'emergency-stop.html'), 'w', encoding='utf-8', newline='\n').write(P[0].replace('<div class="es">', kit.CSS + '<div class="es">', 1) + ''.join(P[1:])); print(len(P), 'pages')
