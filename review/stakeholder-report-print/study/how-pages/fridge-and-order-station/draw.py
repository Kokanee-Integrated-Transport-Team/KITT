"""Writes 22-fridge.html (3 pairs) and 25-bos.html (2 pairs).   python -I draw.py"""
import io, os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.dont_write_bytecode = True
import kit, re
def write(name, pages):
    h = [p() for p in pages]; h[0] = h[0].replace('<section class="wide fo">', '<section class="wide fo">' + kit.CSS, 1); t = ''.join(h)
    plain = re.sub(r'<style.*?</style>|<[^>]+>', ' ', t, flags=re.S)
    for bad in ('\u2014', '\u2013', '!', ' we ', ' our ', ' us ', ' you ', 'lectrician', ' color', 'meter ', 'center', 'gray'):
        if bad in plain: print('WORD', repr(bad), name, plain[max(0, plain.index(bad) - 50):plain.index(bad) + 30])
    io.open(os.path.join(D, name), 'w', encoding='utf-8', newline='\n').write(t); print(name, len(h), 'pages')
if __name__ == '__main__':
    import f1, f2, f3
    write('22-fridge.html', [f1.a, f1.b, f2.a, f2.b, f3.a, f3.b])
    try: import o1, o2
    except ImportError as e: print(e)
    else: write('25-bos.html', [o1.a, o1.b, o2.a, o2.b])
