import sys, math, re

def parse(text):
    tok = re.findall(r'"(?:[^"\\]|\\.)*"|\(|\)|[^\s()]+', text)
    stack = [[]]
    for t in tok:
        if t == '(':
            stack.append([])
        elif t == ')':
            x = stack.pop()
            stack[-1].append(x)
        else:
            stack[-1].append(t.strip('"') if t.startswith('"') else t)
    return stack[0][0]

def find(node, name):
    return [c for c in node if isinstance(c, list) and c and c[0] == name]

root = parse(open(sys.argv[1], encoding='utf-8').read())
vias = []
for v in find(root, 'via'):
    at = find(v, 'at')[0]
    size = float(find(v, 'size')[0][1])
    drill = float(find(v, 'drill')[0][1])
    net = find(v, 'net')[0][1:] if find(v, 'net') else ''
    vias.append((float(at[1]), float(at[2]), size, drill, net))
print('vias:', len(vias), 'sizes:', sorted(set((v[2], v[3]) for v in vias)))

hits = []
npads = 0
for fp in find(root, 'footprint'):
    at = find(fp, 'at')[0]
    fx, fy = float(at[1]), float(at[2])
    frot = float(at[3]) if len(at) > 3 else 0.0
    ref = ''
    for p in find(fp, 'property'):
        if p[1] == 'Reference':
            ref = p[2]
    a = math.radians(frot)
    for pad in find(fp, 'pad'):
        ptype = pad[2]
        pat = find(pad, 'at')[0]
        px, py = float(pat[1]), float(pat[2])
        prot = float(pat[3]) if len(pat) > 3 else 0.0
        sz = find(pad, 'size')[0]
        sx, sy = float(sz[1]), float(sz[2])
        ax = fx + px * math.cos(a) + py * math.sin(a)
        ay = fy - px * math.sin(a) + py * math.cos(a)
        npads += 1
        b = math.radians(prot)
        for (vx, vy, vs, vd, net) in vias:
            dx, dy = vx - ax, vy - ay
            lx = dx * math.cos(b) - dy * math.sin(b)
            ly = dx * math.sin(b) + dy * math.cos(b)
            # overlap of via annulus with pad rectangle
            ox = abs(lx) - sx / 2
            oy = abs(ly) - sy / 2
            dist = math.hypot(max(ox, 0), max(oy, 0))
            if dist < vs / 2:
                inside_hole = dist < vd / 2
                centre_in = ox <= 0 and oy <= 0
                hits.append((ref, pad[1], ptype, round(ax, 2), round(ay, 2), sx, sy,
                             round(vx, 2), round(vy, 2), vs, vd, net,
                             'centre in pad' if centre_in else ('hole touches pad' if inside_hole else 'ring touches pad')))
print('pads:', npads, 'hits:', len(hits))
for h in hits:
    print(h)
