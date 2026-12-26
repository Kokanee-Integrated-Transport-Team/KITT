"""Writes 46-stopping.html and 45-arms.html.   python -I draw.py"""
import io, os, sys, importlib
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.dont_write_bytecode = True
import kit
FILES = {'46-stopping': (('s1', 's1a'), ('s1', 's1b'), ('s2', 's2a'), ('s2', 's2b'), ('s3', 's3a'), ('s3', 's3b'), ('s4', 's4a'), ('s4', 's4b')), '45-arms': (('r1', 'r1a'), ('r1', 'r1b'), ('r2', 'r2a'), ('r2', 'r2b'), ('r3', 'r3a'), ('r3', 'r3b'))}
for n, P in FILES.items():
    h = []
    for m, f in P:
        try: h.append(getattr(importlib.import_module(m), f)())
        except (ModuleNotFoundError, AttributeError) as e: print('missing', m, f, e); h.append(kit.page(f, '', ''))
    h[0] = h[0].replace('<section class="wide sa">', '<section class="wide sa">' + kit.CSS, 1)
    io.open(os.path.join(D, n + '.html'), 'w', encoding='utf-8', newline='\n').write(''.join(h)); print(n, len(h), 'pages')
