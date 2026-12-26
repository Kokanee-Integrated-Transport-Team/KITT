"""Torque of one can on the barrel during the back stroke, from the geometry of the designer's front view, without friction (quasi-static).
The can centre rests on the end of the last ramp and on the lip of the pocket: C = the point 32.3 mm from the lip and 34.9 mm from the ramp end."""
import math
BX, BY, R, r = 205.7, 913.3, 38., 32.3; TIP = (170., 875.8); LIPA = 63.43; W = .39*9.81; C0 = (186, 844.8)
D = math.hypot(C0[0] - TIP[0], C0[1] - TIP[1]); XMAX = 238.5 - r
def centre(th):                                       # th: 0 home, -95 load
    a = math.radians(th - LIPA); L = (BX + R*math.cos(a), BY + R*math.sin(a))
    d = math.hypot(L[0] - TIP[0], L[1] - TIP[1])
    if d > D + r: return None
    k = (D*D - r*r + d*d)/(2*d); h2 = D*D - k*k
    if h2 < 0: return None
    h = math.sqrt(h2); ux, uy = (L[0] - TIP[0])/d, (L[1] - TIP[1])/d
    c = [(TIP[0] + k*ux + s*h*uy, TIP[1] + k*uy - s*h*ux) for s in (1, -1)]
    return min(c, key=lambda q: q[1])
def curve(step=.5):
    o = []; th = -40.
    while th >= -95:
        a, b = centre(th + .25), centre(th - .25)
        if a and b: o.append((-th, W*(b[1] - a[1])/1000/math.radians(.5), centre(th)))
        th -= step
    return o
if __name__ == '__main__':
    for q in curve(5): print(round(q[0], 1), 'deg', round(q[1], 3), 'Nm', [round(v, 1) for v in q[2]], 'x limit', XMAX)
    e = (BX + 16*math.cos(math.radians(-95)), BY + 16*math.sin(math.radians(-95))); print('seat', [round(v, 1) for v in e], 'falls', round(e[1] - C0[1], 1))
