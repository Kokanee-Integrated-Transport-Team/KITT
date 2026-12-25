# Builds the block lights page from the 3D models, with the drawing code of the signal sheets.
import base64, io, os, struct
D = os.path.dirname(os.path.abspath(__file__)); R = lambda n: io.open(os.path.join(D, n), encoding='utf-8').read(); s = []
for n in ('bl_head', 'bl_cover', 'bl_paint', 'bl_cut_head', 'bl_resistors5', 'bl_sign_view', 'bl_sign_ink', 'bl_case', 'bl_cut_case', 'mast_low', 'foot', 'base', 'cut_mast', 'cut_foot', 'cut_base', 'cut_shelf', 'led', 'board'):
    b = open(os.path.join(D, 'stl', n + '.stl'), 'rb').read(); k = struct.unpack_from('<I', b, 80)[0]
    s.append("%s:'%s'" % (n, base64.b64encode(b''.join(b[84 + 50 * i + 12:84 + 50 * i + 48] for i in range(k))).decode()))
t = R('sheet_template.html')
head = t[:t.index('<div class="card" id="A"')].replace('TURNOUT SIGNAL PARTS', 'BLOCK LIGHTS').replace('Example of the 3D-printed parts. Draft: nothing is printed or tested yet.', 'They show people if a train is there, marked like real trackside equipment. Not signals, so no A plate. Draft: not built.').replace('signal parts, mock-up', 'block lights')
l1 = t[t.index('const TAU='):t.index('const A=[],B=[];')]; l2 = t[t.index('function view('):t.index('try{\n')]
assert l2.count('V.push(p[0],p[1],0,') == 1; l2 = 'let GZ=0;\n' + l2.replace('V.push(p[0],p[1],0,', 'V.push(p[0],p[1],GZ,')
io.open(os.path.join(D, 'block.html'), 'w', encoding='utf-8', newline='\n').write(head + R('block_part.html').replace('/*LIB1*/', l1).replace('/*LIB2*/', l2).replace('/*STL*/', ','.join(s)))
