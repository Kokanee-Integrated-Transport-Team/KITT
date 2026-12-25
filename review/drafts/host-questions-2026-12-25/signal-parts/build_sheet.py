# Builds the parts sheet: real STL files from turnout_signal_masts.scad, drawn in the browser with many shadow-mapped lights.
import base64, io, os, struct, sys
D = os.path.dirname(os.path.abspath(__file__)); out = {}
for n in ('housing1', 'housing2', 'cover1', 'cover2', 'mast_high', 'mast_low', 'foot', 'base', 'a_plate', 'led', 'board', 'resistors', 'resistors3', 'a_paint'):
    b = open(os.path.join(D, 'stl', n + '.stl'), 'rb').read(); k = struct.unpack_from('<I', b, 80)[0]
    assert len(b) == 84 + 50 * k, n
    v = b''.join(b[84 + 50 * i + 12:84 + 50 * i + 48] for i in range(k)); f = struct.unpack('<%df' % (9 * k), v)
    lo = [min(f[a::3]) for a in range(3)]; hi = [max(f[a::3]) for a in range(3)]
    print('%-10s %6d faces  %5.1f x %5.1f x %5.1f mm' % (n, k, *[h - l for h, l in zip(hi, lo)]))
    out[n] = base64.b64encode(v).decode()
t = io.open(os.path.join(D, 'sheet_template.html'), encoding='utf-8').read()
io.open(os.path.join(D, 'index.html'), 'w', encoding='utf-8', newline='\n').write(t.replace('/*STL*/', ','.join("%s:'%s'" % x for x in out.items())))
