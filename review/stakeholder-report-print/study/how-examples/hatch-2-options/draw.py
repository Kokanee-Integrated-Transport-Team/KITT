# python -B draw.py : writes hatch-2-options.html
import io, os, sys, importlib
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.dont_write_bytecode = True; import kit
P = [importlib.import_module(m).make() for m in ('p1', 'p2', 'p3', 'p4') if os.path.exists(os.path.join(D, m + '.py'))]
io.open(os.path.join(D, 'hatch-2-options.html'), 'w', encoding='utf-8', newline='\n').write(P[0].replace('<div class="pg0">', kit.CSS + '<div class="pg0">', 1) + ''.join(P[1:])); print(len(P), 'pages')
