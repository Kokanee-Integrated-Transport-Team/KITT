"""python -I draw.py : writes 24-unloader-wall-lift.html"""
import io, os, sys, importlib
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.dont_write_bytecode = True
import kit
P = []
for i in range(1, 8):
    if os.path.exists(os.path.join(D, f'p{i}.py')):
        x = importlib.import_module(f'p{i}')
        for ab in 'ab':
            f = getattr(x, f'page{i}{ab}', None)
            if f: P.append((f'{i}{ab}', f()))
h = [p for _, p in P]; h[0] = h[0].replace('<section class="wide ll">', '<section class="wide ll">' + kit.CSS, 1)
io.open(os.path.join(D, '24-unloader-wall-lift.html'), 'w', encoding='utf-8', newline='\n').write(''.join(h)); print(len(h), 'pages', [a for a, _ in P])
