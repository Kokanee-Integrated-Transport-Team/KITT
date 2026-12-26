"""fig.py: the time and distance diagram (fig.svg). Drawing only, not to scale"""
import io, os
D = os.path.dirname(os.path.abspath(__file__)); o = []; a = o.append
G, B, K, L = '#1F5C3A', '#0000dd', '#1c1d1f', '#6c6d6f'
Y = lambda y: 22 + (y - 22) * .82
X0, X1, T, M, U, E = 58, 324, Y(22), Y(74), Y(84), Y(126)      # block 2 = T..M, turnout = M..U, block 1 = U..E
line = lambda p, c, w=1.6, x='': a('<path d="M%s" fill="none" stroke="%s" stroke-width="%s" %s/>' % (' L'.join('%g %g' % (q[0], Y(q[1])) for q in p), c, w, x))
t = lambda x, y, s, c=K, an='start': a('<text x="%g" y="%g" fill="%s" text-anchor="%s">%s</text>' % (x, y, c, an, s))
sym = lambda b, s='': f'<tspan font-family="Cambria,serif" font-style="italic">{b}</tspan>' + (f'<tspan font-family="Cambria,serif" font-style="italic" dy="3" font-size="10">{s}</tspan>' if s else '')
box = lambda x, w, y0, y1, c, f: a('<rect x="%g" y="%g" width="%g" height="%g" fill="%s" fill-opacity="%s"/>' % (x, y0, w, y1 - y0, c, f))
arrow = lambda x, z, y: a(f'<path d="M{x} {y} H{z} M{x+3} {y-3} L{x} {y} L{x+3} {y+3} M{z-3} {y-3} L{z} {y} L{z-3} {y+3}" fill="none" stroke="{K}"/>')
box(X0, X1 - X0, M, U, '#f3f4f7', 1); box(92, 118, T, U, G, .14); box(210, 88, T, U, B, .12)
for y in (22, 74, 84): line([(X0, y), (X1, y)], '#c9cbd2', .8)
a(f'<path d="M{X0} 12 V{E} H{X1}" fill="none" stroke="{K}"/>')
a('<path d="M%s Z" fill="%s" fill-opacity=".28"/>' % (' L'.join('%g %g' % (x, Y(y)) for x, y in ((58, 108), (92, 84), (180, 22), (210, 22), (122, 84), (63, 126), (58, 126))), G))
line([(58, 108), (92, 84), (180, 22)], G); line([(63, 126), (122, 84), (210, 22)], G, 1.2)      # head and tail of the long train
line([(110, 126), (148, 88)], B, 1.8); line([(148, 88), (214, 22)], B, 1.2, 'stroke-dasharray="4 3"')
a('<path d="M148 %g H210 Q218 %g 224 %g L284 %g" fill="none" stroke="%s" stroke-width="1.8"/>' % (Y(88), Y(88), Y(82), Y(22), B))
line([(210, 84), (210, 126)], K, .8, 'stroke-dasharray="2 2"'); arrow(148, 210, Y(97)); arrow(214, 284, 16)
t(179, Y(97) + 14, sym('ε', 'q'), K, 'middle'); t(249, 12, sym('δ'), K, 'middle')
for x, s in ((110, sym('ρ', 'i')), (210, sym('A', 'r'))): t(x, E + 13, s, K, 'middle')
t(54, 13, 'distance', L, 'end'); t(54, 48, 'block 2', L, 'end'); t(54, 73, 'turnout', L, 'end'); t(54, 95, 'block 1', L, 'end'); t(X1, E + 12, 'time', L, 'end')
io.open(os.path.join(D, 'fig.svg'), 'w', encoding='utf-8', newline='\n').write('<svg viewBox="0 0 326 126" xmlns="http://www.w3.org/2000/svg" font-family="D-DIN,Bahnschrift,sans-serif" font-size="13" role="img" aria-label="Time and distance of a long train and a beer train that waits for it">' + ''.join(o) + '</svg>')
