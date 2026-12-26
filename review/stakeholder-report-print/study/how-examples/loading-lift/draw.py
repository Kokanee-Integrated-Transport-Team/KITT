"""Writes loading-lift.html.   python -I draw.py"""
import io, os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.dont_write_bytecode = True
import kit
from p12 import page1, page2, page3
from p4 import page4
from p345 import page5, page7
P = [page1, page2, page3, page4, page5]
try: from p6 import page6; P += [page6]
except ImportError as e: print(e)
P += [page7]
from p67 import page8, page9; P += [page8, page9]
h = [p() for p in P]; h[0] = h[0].replace('<section class="wide ll">', '<section class="wide ll">' + kit.CSS, 1)
io.open(os.path.join(D, 'loading-lift.html'), 'w', encoding='utf-8', newline='\n').write(''.join(h)); print(len(h), 'pages')
