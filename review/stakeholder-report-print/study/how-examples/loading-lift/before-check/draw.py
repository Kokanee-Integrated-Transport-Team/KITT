"""Writes loading-lift.html.   python -I draw.py"""
import io, os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.dont_write_bytecode = True
import kit
from p12 import page1, page2
P = [page1, page2]
try:
    from p345 import page3, page4, page5; P += [page3, page4, page5]
    from p67 import page6, page7; P += [page6, page7]
except ImportError as e: print(e)
h = [p() for p in P]; h[0] = h[0].replace('<section class="wide ll">', '<section class="wide ll">' + kit.CSS, 1)
io.open(os.path.join(D, 'loading-lift.html'), 'w', encoding='utf-8', newline='\n').write(''.join(h)); print(len(h), 'pages')
