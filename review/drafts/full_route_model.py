"""Can a train that only runs forward get back onto the wellness route? (paper only)

Phase 1 of the full-size route, study 6.3b revision 2. Nodes are (place, direction of travel).
Points: a train passing a turnout from its toe may take either leg; from a leg it can only
leave by the toe. T-E: toe to the south; legs: north straight and wellness route.
T-L as drawn: toe to the EAST; legs: west straight and wellness route.
T-L flipped:  toe to the WEST; legs: east straight and wellness route.
"""


def edges(flipped):
    e = {
        # T-E: from either leg southbound to the east leg; from the south a choice
        ('north_E', 'cw'): ['east'], ('well', 'to_TE'): ['east'],
        ('east', 'ccw'): ['north_E', 'well'],
        # the rest of the loop
        ('east', 'cw'): ['north_W'], ('north_W', 'ccw'): ['east'],
    }
    out = {}

    def add(a, b):
        out.setdefault(a, []).append(b)
    add(('north_E', 'cw'), ('east', 'cw'))
    add(('well', 'to_TE'), ('east', 'cw'))
    add(('east', 'ccw'), ('north_E', 'ccw'))
    add(('east', 'ccw'), ('well', 'to_TL'))
    add(('east', 'cw'), ('north_W', 'cw'))
    add(('north_W', 'ccw'), ('east', 'ccw'))
    if flipped:      # toe to the west: an eastbound train has the choice
        add(('north_W', 'cw'), ('north_E', 'cw'))
        add(('north_W', 'cw'), ('well', 'to_TE'))
        add(('north_E', 'ccw'), ('north_W', 'ccw'))
        add(('well', 'to_TL'), ('north_W', 'ccw'))
    else:            # toe to the east: a westbound train has the choice
        add(('north_W', 'cw'), ('north_E', 'cw'))
        add(('well', 'to_TL'), ('north_E', 'cw'))
        add(('north_E', 'ccw'), ('north_W', 'ccw'))
        add(('north_E', 'ccw'), ('well', 'to_TE'))
    return out


def reach(g, s):
    seen, todo = set(), [s]
    while todo:
        for n in g.get(todo.pop(), []):
            if n not in seen:
                seen.add(n)
                todo.append(n)
    return seen


for flipped in (False, True):
    g = edges(flipped)
    print('T-L flipped (toe west)' if flipped else 'T-L as drawn (toe east)')
    for d in ('cw', 'ccw'):
        r = reach(g, ('north_W', d))
        print(f"  running {'clockwise' if d == 'cw' else 'anticlockwise'} on the main loop: wellness route reachable:",
              any(p == 'well' for p, _ in r))
    for w in ('to_TE', 'to_TL'):
        r = reach(g, ('well', w))
        print(f"  leaving the wellness route by {'T-E' if w == 'to_TE' else 'T-L'}: can it get back in, forward only:",
              any(p == 'well' for p, _ in r))
    both = any({('x', 'cw'), ('x', 'ccw')} <= {('x', d) for q, d in reach(g, s) if q == 'east'} for s in g)
    print('  a train can be turned to run the other way (needs a reversing section):', both)
