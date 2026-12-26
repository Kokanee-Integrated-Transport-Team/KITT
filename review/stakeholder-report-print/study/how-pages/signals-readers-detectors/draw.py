"""python -I draw.py : writes signals-readers-detectors.html, all page pairs. Then shot.py for the pictures."""
import io, os, re, sys, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
o = []
for m in ('p1', 'p2', 'p3', 'p4', 'p5', 'p6', 'p7', 'p8', 'p9', 'p10', 'p11'):
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), m + '.py')): x = importlib.import_module(m); o += [x.a(), x.b()]
h = ''.join(o); h = h.replace('<div class="pg0">', kit.CSS + kit.CSS2 + '<div class="pg0">', 1)
t = re.sub(r'<style.*?</style>|<[^>]+>', ' ', h, flags=re.S)
for w in (r'!', '\u2014', '\u2013', r'\b[Ww]e\b', r'\b[Oo]urs?\b', r'\b[Uu]s\b', r'\b[Yy]ou', r'district', r'electrician', r'\b(color|center|meter[^s ]|gray)\b', r'\bD-\d', r'\babout\b'):
    for q in re.finditer(w, t): print('CHECK', w, '|', t[max(0, q.start()-40):q.end()+30].replace('\n', ' '))
io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'signals-readers-detectors.html'), 'w', encoding='utf-8', newline='\n').write(h); print(len(o), 'pages')
