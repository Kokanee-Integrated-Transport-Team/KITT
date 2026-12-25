# Builds the wiring sheet from the same model and the same drawing code as the parts sheet.
import base64, io, os, struct
D = os.path.dirname(os.path.abspath(__file__)); R = lambda n: io.open(os.path.join(D, n), encoding='utf-8').read(); s = []
for n in ('cut_housing2', 'cut_mast', 'cut_foot', 'cut_base', 'cut_shelf', 'led', 'board', 'resistors'):
    b = open(os.path.join(D, 'stl', n + '.stl'), 'rb').read(); k = struct.unpack_from('<I', b, 80)[0]
    s.append("%s:'%s'" % (n, base64.b64encode(b''.join(b[84 + 50 * i + 12:84 + 50 * i + 48] for i in range(k))).decode()))
t = R('sheet_template.html'); w = R('wiring_part.html')
head = t[:t.index('<div class="card" id="A"')].replace('TURNOUT SIGNAL PARTS', 'TURNOUT SIGNAL WIRING').replace('Example of the 3D-printed parts. Draft: nothing is printed or tested yet.', 'Wiring from the signal lights to the turnout hut. Preliminary design, not yet constructed or tested.').replace('signal parts, mock-up', 'signal wiring')
l1 = t[t.index('const TAU='):t.index('const A=[],B=[];')]; l2 = t[t.index('function view('):t.index('try{\n')]
assert l2.count('V.push(p[0],p[1],0,') == 1; l2 = l2.replace('V.push(p[0],p[1],0,', 'V.push(p[0],p[1],-26,')   # floor well below the shelf
io.open(os.path.join(D, 'wiring.html'), 'w', encoding='utf-8', newline='\n').write(head + w.replace('/*LIB1*/', l1).replace('/*LIB2*/', l2).replace('/*STL*/', ','.join(s)))
