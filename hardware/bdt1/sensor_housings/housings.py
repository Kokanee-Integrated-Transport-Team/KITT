"""Gondola lift sensor and light housings: two looks, concept solids and fit checks.
Units mm. World axes as ../wall_lift/lift_design.py: x out from the wall face (wall at x = 0),
y along the track (0 = rail centre), z up from the floor.
Concept level. Nothing here is a print file. EST = estimate.

Run:  py housings.py      checks, writes check_housings.json
"""
import sys, os, json, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
sys.path.append(HERE + "/../basket_gondola_print"); sys.path.append(HERE + "/../wall_lift")
import numpy as np
import gondola_print as G
import lift_design as L
from manifold3d import Manifold, CrossSection
box, cs, ext_x, ext_y, ext_z, rod_x, rod_y, rod_z = G.box, G.cs, G.ext_x, G.ext_y, G.ext_z, G.rod_x, G.rod_y, G.rod_z

# ---------------- positions taken from the existing models ----------------
XW = G.X_WALL_TO_LOCAL                 # 55.1 gondola local x = 0 is this far from the wall
Z0_TOP = G.Z0_TOP                      # gondola local z = 0 (basket floor), gondola at the top
Z0_BOT = Z0_TOP - L.TRAVEL             # same at the pick-up
OVER = 6.0                             # over-travel to each hard stop pad (lift_design: back-off 3 + trip 3)
BX = G.BEAM[0] + XW                    # 95.2 beam line from the wall
ZB_TOP = Z0_TOP + G.BEAM[1]            # beam height at the top
ZB_BOT = Z0_BOT + G.BEAM[1]            # beam height at the pick-up
DX = L.DX_CONCEPT                      # 5.1 shift of the concept shelf and ramp
SHELF_TOP, SHELF_T, NOTCH_HY = 2394.0, 18.0, 85.0      # EST, from ../pusher_basket/kitt_design.py
X_NOTCH = 133.0 + DX
XT = 183.0 + DX                        # track centre
CLEAR = 3.0                            # rule: nothing fixed inside the swept volume plus this

# ---------------- bought parts (sizes from the brief; layout EST) ----------------
SENSOR = (10.0, 8.0, 20.0)             # x, y, z as fitted: LED looks along y out of the 20 x 10 face (EST, not checked on the part)
LED_PITCH = 16.7                       # strip LED spacing (EST)
STRIP_W = 10.0
LAMP_D = 8.0

# ---------------- chosen sizes ----------------
Y_IN = 75.0                            # Look 1 tower inner face
TW = 30.0                              # tower width along the track
WALL_T = 1.6
BASE_Z = (1000.0, 1205.0); BASE_X1 = 148.0
SUM_Z = (SHELF_TOP, 2528.0); SUM_X1 = 132.0
BEAM_BOX = (136.0, 148.0, 1176.0, 1200.0)      # Look 1 base sign beam x0, x1, z0, z1
ROOF_K = 0.42                          # summit roof slope (rise per run)
MY = (79.0, 93.0); MX = (BX - 7.0, BX + 7.0)   # Look 2 mast and leg section 14 x 14
HEAD = (16.0, 20.0, 60.0)              # signal head x, y, z
MAST_Z = (1000.0, 1183.0)
GIRD_Z = (2528.0, 2550.0)


def mir(m): return m.mirror([0, 1, 0])
def side(m, sy): return m if sy > 0 else mir(m)
def P(name, m, mat, grp, printed=None, solid=False):
    """printed = printed part name (parts with the same name are one print). solid: modelled solid, mass by wall + infill."""
    return dict(name=name, m=m, mat=mat, grp=grp, printed=printed, solid=solid)


# ---------------- common items ----------------
def sensor(sy, zb, y_face):
    """one break-beam half behind an inner face at |y| = y_face, LED on the beam line"""
    b = box(BX - 5, BX + 5, y_face + 2.0, y_face + 2.0 + SENSOR[1], zb - 10, zb + 10) + rod_y(1.5, BX, zb, y_face + 0.4, y_face + 2.0)
    return P("sensor half", side(b, sy), "sensor", "inner")


def wire(sy, pts, grp="wire"):
    """wire along axis-aligned points (+y side given, mirrored for -y)"""
    m = Manifold(); r = 1.3
    for a, b in zip(pts[:-1], pts[1:]):
        lo = [min(a[i], b[i]) for i in range(3)]; hi = [max(a[i], b[i]) for i in range(3)]
        m += box(lo[0] - r, hi[0] + r, lo[1] - r, hi[1] + r, lo[2] - r, hi[2] + r)
    return P("wire", side(m, sy), "wire", grp)


def beam_line(zb, y_face, can_in):
    """red line for the infrared beam. Emitter on the -y side. With a can in, the line stops at the can end."""
    y1 = -G.LCAN / 2 if can_in else y_face + 0.4
    return P("beam", rod_y(1.1, BX, zb, -(y_face + 0.4), y1), "beam", "beam")


def lamp_mat(colour, lit): return ("on_" + colour) if lit == colour else ("off_" + colour)


# ---------------- Look 1: gondola stations ----------------
def tower(sy, x1, z0, z1, zb, zlamp, strap_z, name):
    o = box(0, x1, Y_IN, Y_IN + TW, z0, z1) - box(-1, x1 - WALL_T, Y_IN + WALL_T, Y_IN + TW - WALL_T, z0 + WALL_T, z1 - WALL_T)
    o += box(BX - 8, BX + 8, Y_IN + WALL_T - 0.1, Y_IN + 2 + SENSOR[1] + 2, zb - 13, zb + 13)              # sensor sleeve
    o -= box(BX - 5.2, BX + 5.2, Y_IN + 1.8, Y_IN + 20, zb - 10.2, zb + 10.2)
    o -= rod_y(1.7, BX, zb, Y_IN - 1, Y_IN + 3)                                                            # 3.4 hole for the 3 mm LED
    o -= rod_x(LAMP_D / 2, Y_IN + TW / 2, zlamp, x1 - 4, x1 + 1)                                           # 8 lamp hole for later
    ears = Manifold()
    for ze in (z0 + 25, z1 - 25):                                                                          # screw ears flat on the wall
        ears += box(0, 3, Y_IN + TW, Y_IN + TW + 16, ze - 9, ze + 9)
    heads = Manifold()
    for ze in (z0 + 25, z1 - 25): heads += rod_x(4.0, Y_IN + TW + 8, ze, 3, 5.5)
    lens = rod_x(LAMP_D / 2, Y_IN + TW / 2, zlamp, x1 - 2, x1 + 0.6)
    strap = box(2, 16, L.RAIL_HW, Y_IN, strap_z, strap_z + 16) + box(2, 16, L.RAIL_HW, L.RAIL_HW + 4, strap_z - 8, strap_z + 24)
    sh = rod_y(4.5, 9, strap_z + 8, L.RAIL_HW + 4, L.RAIL_HW + 6.5) + rod_y(4.5, 9, strap_z + 8, Y_IN - 8, Y_IN - 5.5).rotate([0, 0, 0])
    return [P(name + " tower", side(o + ears, sy), "brick", "shell", name + " tower %+d" % sy),
            P("wall screw", side(heads, sy), "steel", "fix"),
            P("lamp plug", side(lens, sy), "lens_off", "lamp"),
            P(name + " rail strap", side(strap, sy), "print", "fix", name + " rail strap %+d" % sy, solid=True),
            P("strap screw", side(rod_y(4.5, 9, strap_z + 8, L.RAIL_HW + 4, L.RAIL_HW + 6.5), sy), "steel", "fix")]


def strip(x_back, y0, y1, z0, lit):
    """cut strip on a back wall facing the room, LEDs every 16.7"""
    n = int((y1 - y0) // LED_PITCH)
    pcb = box(x_back, x_back + 0.6, y0, y1, z0, z0 + STRIP_W)
    leds = Manifold(); ya = (y0 + y1) / 2 - (n - 1) * LED_PITCH / 2
    for k in range(n): leds += box(x_back + 0.6, x_back + 2.1, ya + k * LED_PITCH - 2.5, ya + k * LED_PITCH + 2.5, z0 + 2.5, z0 + 7.5)
    return [P("strip", pcb, "pcb", "inner"), P("strip LEDs", leds, ("on_" + lit) if lit else "led_off", "inner")], n


def look1_base(lit="green", can_in=True, beam=True):
    z0, z1 = BASE_Z; zb = ZB_BOT; out = []
    for sy in (1, -1):
        out += tower(sy, BASE_X1, z0, z1, zb, 1150.0, 1030.0, "Base")
        roof = ext_x(cs([(Y_IN - 0.5, z1), (Y_IN + TW + 3, z1), (Y_IN + TW / 2 + 1.25, z1 + 15)]), 0, BASE_X1 + 4)
        out.append(P("Base tower roof", side(roof, sy), "roof", "shell", "Base tower roof %+d" % sy, solid=True))
        out.append(sensor(sy, zb, Y_IN))
        out.append(wire(sy, [(BX, Y_IN + 12, zb), (BX, Y_IN + 12, zb - 40), (3, Y_IN + 12, zb - 40)], "inner"))
        out.append(wire(sy, [(3, Y_IN + 1, zb - 40), (3, 41.3, zb - 40), (10, 41.3, zb - 40), (10, 41.3, L.ZB + 5)]))
    bx0, bx1, bz0, bz1 = BEAM_BOX
    body = box(bx0, bx1, -Y_IN, Y_IN, bz0, bz1) - box(bx0 + 2, bx1 - 1.5, -Y_IN + 2, Y_IN - 2, bz0 + 2, bz1 - 2) - box(bx1 - 2, bx1 + 1, -Y_IN + 2, Y_IN - 2, bz0 + 1, bz0 + 11)
    out.append(P("Base sign beam", body, "trim", "shell", "Base sign beam"))
    out.append(P("Base diffuser", box(bx1 - 1.5, bx1, -Y_IN + 2, Y_IN - 2, bz0 + 1, bz0 + 11), ("on_" + lit) if lit else "diff_off", "lamp", "Base diffuser"))
    s, n = strip(bx0 + 2, -Y_IN, Y_IN, bz0 + 1, lit); out += s
    out.append(P("sign", box(bx1, bx1 + 0.8, -50, 50, bz0 + 12.5, bz1 - 1), "sign", "sign"))
    if beam: out.append(beam_line(zb, Y_IN, can_in))
    return out


def summit_roof_parts(lift=0.0):
    z1 = SUM_Z[1] + lift; hw = Y_IN + TW + 9; x1 = SUM_X1 + 14
    tri = lambda h, dz=0.0: cs([(-h, z1 + dz), (h, z1 + dz), (0, z1 + dz + h * ROOF_K)])
    slab = ext_x(tri(hw), 0, x1) - ext_x(tri(hw - 5, -0.1), -1, SUM_X1)                    # pitched slab, 2.1 thick, hollow gable front 14 deep
    slab -= box(SUM_X1 + 2, x1 - 1.5, -Y_IN + 2, Y_IN - 2, z1 + 1.2, z1 + 11)             # strip pocket behind the diffuser
    slab -= box(x1 - 2, x1 + 1, -Y_IN + 2, Y_IN - 2, z1 + 1.2, z1 + 11)
    for sy in (1, -1): slab += side(box(0, SUM_X1, Y_IN - 0.5, hw, z1, z1 + 2.0), sy)       # soffit that sits on each tower
    diff = box(x1 - 1.5, x1, -Y_IN + 2, Y_IN - 2, z1 + 1.2, z1 + 11)
    sign = box(x1, x1 + 0.8, -34, 34, z1 + 17, z1 + 31)
    return slab, diff, sign, x1, z1


def look1_summit(lit="amber", beam=True, roof_lift=0.0):
    z0, z1 = SUM_Z; zb = ZB_TOP; out = []
    for sy in (1, -1):
        out += tower(sy, SUM_X1, z0, z1, zb, 2500.0, 2420.0, "Summit")
        out.append(sensor(sy, zb, Y_IN))
        out.append(wire(sy, [(BX, Y_IN + 12, zb), (BX, Y_IN + 12, zb - 30), (3, Y_IN + 12, zb - 30)], "inner"))
        out.append(wire(sy, [(3, Y_IN + 1, zb - 30), (3, 41.3, zb - 30), (10, 41.3, zb - 30), (10, 41.3, zb - 230)]))
    slab, diff, sign, x1, zr = summit_roof_parts(roof_lift)
    out.append(P("Summit roof", slab, "roof", "shell", "Summit roof"))
    out.append(P("Summit diffuser", diff, ("on_" + lit) if lit else "diff_off", "lamp", "Summit diffuser"))
    s, n = strip(SUM_X1 + 2, -Y_IN, Y_IN, zr + 1.2, lit); out += s
    out.append(P("sign", sign, "sign", "sign"))
    if beam: out.append(beam_line(zb, Y_IN, False))
    return out


# ---------------- Look 2: railway signals ----------------
def head(x0, yc, z0, lit, name):
    hx, hy, hz = HEAD; out = []
    body = box(x0, x0 + hx, yc - hy / 2, yc + hy / 2, z0, z0 + hz) + rod_x(hy / 2, yc, z0 + hz, x0, x0 + hx)       # round top
    zs = [z0 + hz / 2 + (k - 1) * LED_PITCH for k in range(3)]
    hood = Manifold()
    for z, col in zip(zs, ("green", "amber", "red")):
        body -= rod_x(LAMP_D / 2, yc, z, x0 + hx - 3, x0 + hx + 1)
        hood += (rod_x(6.0, yc, z, x0 + hx, x0 + hx + 7) - rod_x(4.8, yc, z, x0 + hx - 1, x0 + hx + 8)) ^ box(x0, x0 + hx + 9, yc - 7, yc + 7, z + 0.5, z + 8)
        out.append(P("lamp " + col, rod_x(LAMP_D / 2, yc, z, x0 + hx - 2.5, x0 + hx + 0.3), lamp_mat(col, lit), "lamp"))
    out.insert(0, P(name, body + hood, "sig_black", "shell", name, solid=True))
    pcb = box(x0 + 4, x0 + 4.6, yc - 5, yc + 5, zs[0] - 8.4, zs[2] + 8.4)
    out.append(P("strip (3 LEDs)", pcb, "pcb", "inner"))
    return out


def pocket_cut(m, zb):
    m -= box(BX - 5.2, BX + 5.2, MY[0] + 1.8, MY[0] + 2 + SENSOR[1] + 0.2, zb - 10.2, zb + 10.2)
    return m - rod_y(1.7, BX, zb, MY[0] - 1, MY[0] + 3)


def look2_base(lit="green", can_in=True, beam=True):
    zb = ZB_BOT; z0, z1 = MAST_Z; out = []
    za, zc = z0, 1150.0                                                             # lower and upper arm
    for sy in (1, -1):
        m = box(MX[0], MX[1], MY[0], MY[1], z0, z1) + box(MX[0] - 1.5, MX[1] + 1.5, MY[0] - 1.5 + 1.5, MY[1] + 1.5, z1, z1 + 3)
        for z in (za, zc):
            m += box(0, MX[0], MY[0] + 2, MY[1] - 2, z, z + 12)                                             # arm back to the wall
            m += box(0, 4, 66, 106, z - 10, z + 22)                                                         # wall pad
            m += ext_y(cs([(4, z), (40, z), (4, z - 26)]), MY[0] + 4, MY[1] - 4) if z == zc else Manifold()  # gusset under the upper arm
        m += box(2, 16, L.RAIL_HW, MY[0] + 2, za, za + 12) + box(2, 16, L.RAIL_HW, L.RAIL_HW + 4, za - 8, za + 20)   # strap to the rail slot
        m = pocket_cut(m, zb)
        out.append(P("Signal mast frame", side(m, sy), "sig_grey", "shell", "Signal mast frame %+d" % sy, solid=True))
        scr = Manifold()
        for z in (za, zc):
            for y in (71, 101): scr += rod_x(3.5, y, z + 16 if y == 71 else z + 16, 4, 6.5)
        scr += rod_y(4.5, 9, za + 14, L.RAIL_HW + 4, L.RAIL_HW + 6.5)
        out.append(P("screws", side(scr, sy), "steel", "fix"))
        hd = head(MX[1] - 4, (MY[0] + MY[1]) / 2, z1 + 3 - 6, lit, "Signal head")
        for p in hd:
            p["m"] = side(p["m"], sy)
            if p["printed"]: p["printed"] += " base %+d" % sy
        out += hd
        out.append(sensor(sy, zb, MY[0]))
        out.append(wire(sy, [(BX, MY[0] + 11, zb), (BX, MY[0] + 11, za + 6), (3, MY[0] + 7, za + 6)], "inner"))
        out.append(wire(sy, [(3, MY[0] + 2, za + 14), (3, 60, za + 14), (10, 41.3, za + 14), (10, 41.3, L.ZB + 5)]))
    if beam: out.append(beam_line(zb, MY[0], can_in))
    return out


def girder():
    z0, z1 = GIRD_Z
    g = box(MX[0], MX[1], -MY[1], MY[1], z0, z1)
    for k in range(-4, 4):                                                          # lattice openings
        a = k * 20.0 + 2
        g -= ext_x(cs([(a + 1, z0 + 4), (a + 15, z0 + 4), (a + 8, z1 - 4)]), MX[0] - 1, MX[1] + 1)
        if k < 3: g -= ext_x(cs([(a + 11, z1 - 4), (a + 25, z1 - 4), (a + 18, z0 + 4)]), MX[0] - 1, MX[1] + 1)
    for sy in (1, -1):
        g += side(box(0, MX[0], MY[0] + 2, MY[1] - 2, z0 + 6, z0 + 18) + box(0, 4, 66, 106, z0 - 6, z0 + 30), sy)    # stay to the wall and wall pad
    return g


def look2_top(lit="amber", beam=True, lift=0.0):
    zb = ZB_TOP; out = []
    for sy in (1, -1):
        leg = box(MX[0], MX[1], MY[0], MY[1], SHELF_TOP, GIRD_Z[0]) + box(MX[0] - 8, MX[1] + 8, MY[0], MY[1] + 27, SHELF_TOP, SHELF_TOP + 4)
        leg = pocket_cut(leg, zb)
        out.append(P("Bridge leg", side(leg, sy), "sig_grey", "shell", "Bridge leg %+d" % sy, solid=True))
        scr = rod_z(3.5, BX - 8, MY[1] + 17, SHELF_TOP + 4, SHELF_TOP + 6.5) + rod_z(3.5, BX + 8, MY[1] + 17, SHELF_TOP + 4, SHELF_TOP + 6.5)
        for y in (71, 101): scr += rod_x(3.5, y, GIRD_Z[0] + 24 + lift if y == 71 else GIRD_Z[0] + 24 + lift, 4, 6.5)
        out.append(P("screws", side(scr, sy), "steel", "fix"))
        hd = head(MX[1], 40.0, GIRD_Z[0] - 1 + lift, lit, "Signal head")
        for p in hd:
            p["m"] = side(p["m"], sy)
            if p["printed"]: p["printed"] += " top %+d" % sy
        out += hd
        out.append(sensor(sy, zb, MY[0]))
        out.append(wire(sy, [(BX, MY[0] + 11, zb), (BX, MY[0] + 11, GIRD_Z[0] + 12), (3, MY[0] + 7, GIRD_Z[0] + 12)], "inner"))
        out.append(wire(sy, [(3, MY[0] + 2, GIRD_Z[0] + 4), (3, 60, GIRD_Z[0] + 4), (3, 60, 2460), (3, 41.3, 2460), (10, 41.3, 2460), (10, 41.3, 2240)]))
    out.append(P("Signal bridge girder with wall stays", girder().translate([0, 0, lift]), "sig_grey", "shell", "Signal bridge girder with wall stays", solid=True))
    if beam: out.append(beam_line(zb, MY[0], False))
    return out


# ---------------- the lift and its surroundings (context) ----------------
def gondola(z0):
    """printed gondola parts and pad in world axes: list of (manifold, material)"""
    d = [XW, 0, z0 - 0.0]
    out = [(m.translate(d), G.COLOUR[k]) for k, m in G.ASM.items()]
    out.append((G.PAD.translate(d), "pad")); out.append(((G.KNOB + rod_x(2.5, 0, G.THUMB_Z, -8, 3)).translate(d), "black"))
    return out


def can(z0): return G.can_at().translate([XW, 0, z0])


def moving_solid(z0):
    """everything that travels, at basket floor height z0: gondola, pad, knob, cart boxes"""
    m = Manifold()
    for g, _ in gondola(z0): m += g
    zc = z0 + G.ZPC
    for name, grp, kind, x, y, z in L.boxes(zc):
        if grp == "cart": m += box(x[0], x[1], y[0], y[1], z[0], z[1])
    return m


def swept():
    """vertical prism over the plan outline of everything that travels, from the bottom stop to the top stop"""
    m = moving_solid(Z0_TOP); b = m.bounding_box()
    zlo = b[2] - L.TRAVEL - OVER; zhi = b[5] + OVER
    return m.project().extrude(zhi - zlo).translate([0, 0, zlo]), (zlo, zhi), b


def context_fixed():
    """fixed things the housings must miss: lift boxes (guard left out), shelf, ramp, ramp guides. Wall is x < 0."""
    m = Manifold()
    for name, grp, kind, x, y, z in L.boxes():
        if grp == "fixed" and kind != "guard": m += box(x[0], x[1], y[0], y[1], z[0], z[1])
    return m + shelf() + ramp()


def shelf(y_half=420.0, x1=300.0):
    z1 = SHELF_TOP; z0 = z1 - SHELF_T
    return box(X_NOTCH, x1, -y_half, y_half, z0, z1) + box(0, X_NOTCH, NOTCH_HY, y_half, z0, z1) + box(0, X_NOTCH, -y_half, -NOTCH_HY, z0, z1)


def ramp():
    """ramp body and guides as in the concept (EST shapes), from the gondola model numbers"""
    xa = G.X_RAMP + XW; xb = XT - 23.5; za = Z0_TOP + G.ramp_z(G.X_RAMP); zb_ = Z0_TOP + G.ramp_z(xb - XW)
    body = ext_y(cs([(xa, za), (xb, zb_), (xb, SHELF_TOP), (X_NOTCH, SHELF_TOP), (X_NOTCH, za - 9), (xa, za - 5)]), -78, 78)
    gd = Manifold()
    for sy in (1, -1): gd += side(box(xa, xb - 12, 72, 75, za, 2450.0), sy)
    return body + gd


# ---------------- checks ----------------
def union(parts, grp=None):
    m = Manifold()
    for p in parts:
        if p["grp"] in ("beam",): continue
        if grp is None or p["grp"] in grp: m += p["m"]
    return m


def mass_g(p, rho=1.07, wall=1.2, infill=0.15):
    v = p["m"].volume(); a = p["m"].surface_area()
    if not p["solid"]: return v * rho / 1000
    sh = min(a * wall, v)
    return (sh + infill * (v - sh)) * rho / 1000


def run_checks():
    sw, (zlo, zhi), mb = swept(); ctx = context_fixed()
    R = dict(swept=dict(x=[round(mb[0], 1), round(mb[3], 1)], y_half=round(mb[4], 1), z=[round(zlo, 1), round(zhi, 1)], over_travel=OVER),
             beam=dict(x_from_wall=round(BX, 1), z_top=round(ZB_TOP, 1), z_bottom=round(ZB_BOT, 1)))
    # beam through the end windows, with the real gondola mesh (not the prism)
    for nm, z0, zb in (("top", Z0_TOP, ZB_TOP), ("bottom", Z0_BOT, ZB_BOT)):
        gm = Manifold()
        for g, _ in gondola(z0): gm += g
        line = rod_y(1.5, BX, zb, -76, 76)
        blocked = (rod_y(0.05, BX, zb, -76, 76) ^ can(z0)).bounding_box()
        R["beam"][nm] = dict(overlap_mm3=round(float((line ^ gm).volume()), 4), nearest_gondola_part_to_3mm_line=round(float(line.min_gap(gm, 40)), 1),
                             can_blocks_length=round(blocked[4] - blocked[1], 1))
    looks = dict(look1=dict(base=look1_base(), top=look1_summit()), look2=dict(base=look2_base(), top=look2_top()))
    for lk, st in looks.items():
        R[lk] = {}
        tot = {};
        for nm, parts in st.items():
            u = union(parts); bb = union(parts, ("shell", "lamp", "fix", "sign")).bounding_box()
            gaps = sorted(((round(float(p["m"].min_gap(sw, 80)), 1), p["name"]) for p in parts if p["grp"] != "beam"), key=lambda t: t[0])
            cg = sorted(((round(float(p["m"].min_gap(ctx, 80)), 1), round(float((p["m"] ^ ctx).volume()), 2), p["name"]) for p in parts if p["grp"] not in ("beam", "wire", "fix")), key=lambda t: (-t[1], t[0]))
            inner_y = Y_IN if lk == "look1" else MY[0]
            R[lk][nm] = dict(size_x=[round(bb[0], 1), round(bb[3], 1)], width_y=round(bb[4] - bb[1], 1), z=[round(bb[2], 1), round(bb[5], 1)], height=round(bb[5] - bb[2], 1),
                             smallest_gap_to_swept=gaps[0], next_gaps=gaps[1:4], overlap_with_swept_mm3=round(float((u ^ sw).volume()), 3),
                             overlap_with_fixed_context=[c for c in cg if c[1] > 0.01][:6], beam_span=round(2 * (inner_y + 0.4), 1))
            for p in parts:
                if p["printed"]: tot[lk + " " + nm + ": " + p["printed"]] = tot.get(lk + " " + nm + ": " + p["printed"], 0.0) + mass_g(p)
        R[lk]["printed_parts"] = {k: round(v, 1) for k, v in tot.items()}
        R[lk]["printed_part_count"] = len(tot); R[lk]["print_mass_g"] = round(sum(tot.values()), 0)
    return R


if __name__ == "__main__":
    R = run_checks()
    json.dump(R, open(HERE + "/check_housings.json", "w"), indent=1)
    print(json.dumps(R, indent=1))
