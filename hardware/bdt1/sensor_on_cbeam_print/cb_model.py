"""Gondola sensor brackets that clamp to the C-beam: PRINT version (copy of ../sensor_on_cbeam/cb_model.py, changed).
Units mm. World axes as ../wall_lift/lift_design.py:
x out from the wall face, y along the track (0 = rail centre), z up from the floor.
Parts are built for the +y side with z measured from the beam (= can centre at that stop), then moved and mirrored.
Other folders are only read. EST = estimate, NV = not verified. Nothing has been printed.

Changes from the concept:
  TOP stop pair ("top"):   cabin and arm only. No pylon, no light bar, no crossarm, no sheave wheels, no LEDs. Closed cabin roof.
  PICK-UP pair ("pick"):   pylon, crossarm and sheave wheels kept (grey). The light bar under the crossarm is replaced by a
                           white lamp on the FRONT face of the cabin (faces the room), 3 LEDs, 0.8 front wall.
  Both:                    top face lowered from 9 to 7.5 above the beam; wire groove in the pad 4.5 x 3.4 (was 4 x 2.8).
"""
import sys, os, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
for _d in ("sensor_housings", "basket_gondola_print", "wall_lift"): sys.path.append(HERE + "/../" + _d)
import numpy as np
import housings as H                      # read only: gondola, can, swept volume, shelf, ramp
from housings import G, L
from manifold3d import Manifold
box, cs, ext_x, ext_y, ext_z, rod_x, rod_y, rod_z = G.box, G.cs, G.ext_x, G.ext_y, G.ext_z, G.rod_x, G.rod_y, G.rod_z

# ---------------- positions from the existing models ----------------
BX = H.BX                                 # 95.2 beam line from the wall = can centre
ZB_TOP, ZB_BOT = H.ZB_TOP, H.ZB_BOT       # can centre at the top stop and at the pick-up
RHW = L.RAIL_HW                           # 40, rail side face
SLOT_X = 10.0                             # rear side slot of the C-beam, centre from the wall (standard profile, NV)
SLOT_W = L.SLOT_W                         # 6.0
CLEAR = 3.0                               # rule in the other models: nothing fixed inside the swept volume plus this

# ---------------- bought parts (EST unless noted) ----------------
SENSOR = (20.0, 8.0, 10.0)                # break-beam half as fitted: 20 along x, 8 along y, 10 high. Size from the brief.
LED_OUT = 3.0                             # 3 mm LED standing out of the 20 x 10 face (EST, position on the body NV)
LED_PITCH, STRIP_T, STRIP_LED = 16.7, 0.6, (5.0, 5.0, 1.6)
STRIP_LEN, STRIP_W = 50.0, 10.0           # 3 LEDs of 60 per metre strip
WIRE_D = 1.3

# ---------------- chosen sizes (+y side, z from the beam) ----------------
Y0, Y1 = 78.0, 92.0                       # inner and outer face of arm and cabin: 7.0 from the gondola (71)
YC = 85.0
TOPZ = 7.5                                # flat top face of pad, arm and cabin (the face on the bed). Concept: 9
PAD_X, PAD_T, PAD_Z = (1.0, 20.0), 5.0, (-46.0, TOPZ)
M5_Z = (-19.0, -37.0)                     # two M5 x 10 into T-nuts in the rear side slot
ADJ = 1.5                                 # slotted holes: bracket moves this much each way along x
GROOVE = (14.5, 19.0, 3.4)                # wire groove on the rail side of the pad: x0, x1, depth (concept 14.5, 18.5, 2.8)
ARM_Z = (-6.5, TOPZ)                      # arm 14 x 14
ARM_X = (1.0, 15.0)                       # the part of the arm that runs along the track
BORE = (3.5, 12.5, 80.5, 89.5, -4.0, 5.0) # wire bore 9 x 9
CAB_X, CAB_Z = (BX - 16.6, BX + 16.6), (-7.5, TOPZ)
CAV_X, CAV_Z, CAV_Y0 = (BX - 15.0, BX + 15.0), (-5.3, 5.3), 81.2      # sensor pocket, open on the outer face
LID_Y = 90.5
PY0 = TOPZ                                # pylon foot
DK0 = 38.0; DK1 = DK0 + 2.6               # crossarm underside and top (as the concept)
ARM_HALF, HW = 30.0, 6.0                  # crossarm 60 long, 12 wide
R0, R1 = 6.4, 5.2
WH_DX, WH_R, WH_W = 20.0, 7.5, 4.0
WH_Z = DK1 + 8.5
TOP_REL = dict(top=TOPZ, pick=WH_Z + WH_R)   # highest point above the can centre
# lamp on the front of the pick-up cabin
LAMP_D = 12.0
LAMP_X = (CAB_X[1], CAB_X[1] + LAMP_D)    # 111.8 to 123.8
LAMP_Z = (-20.0, DK0 - 0.2)               # 57.8 high, ends 0.2 under the crossarm; 5 free under the strip for the solder joints
LAMP_FRONT = 0.8                          # white front wall = diffuser (4 layers of 0.2)
LAMP_WALL = 1.2
BACK_T = 2.4                              # grey backer plate behind the strip
PIN_Z = (-4.5, 4.5)                       # two 1.75 filament pins, backer to cabin front wall
PIN_R = 0.95
WIRE_HOLE_R = 2.2
BRKT_HOOD = (2.0, 18.0, 60.0, 64.0, 12.0) # wire saddle round a wall bracket: x0, x1, y0, y1, half height
COVER = (SLOT_X - 3.6, SLOT_X + 3.6, 1.0) # slot cover strip: x0, x1, how far it stands off the rail face
KINDS = ("top", "pick")


def mir(m): return m.mirror([0, 1, 0])
def side(m, sy): return m if sy > 0 else mir(m)
def cyl(r0, r1, x, y, z0, z1, n=64): return Manifold.cylinder(z1 - z0, r0, r1, n).translate([x, y, z0])
def slot_y(x, z, r, half, y0, y1): return box(x - half, x + half, y0, y1, z - r, z + r) + rod_y(r, x - half, z, y0, y1) + rod_y(r, x + half, z, y0, y1)
def kind_at(zb): return "top" if abs(zb - ZB_TOP) < abs(zb - ZB_BOT) else "pick"


# ---------------- printed parts ----------------
def bracket(kind="top"):
    """clamp pad, hollow arm and sensor cabin in one print (top face on the bed)"""
    m = box(PAD_X[0], PAD_X[1], RHW, RHW + PAD_T, *PAD_Z)
    m += box(ARM_X[0], ARM_X[1], RHW + PAD_T - 0.01, Y1, *ARM_Z)                       # arm along the track, out past the cart
    m += box(ARM_X[0], CAB_X[0] + 0.01, Y0, Y1, *ARM_Z)                                # arm out from the wall
    m += ext_z(cs([(ARM_X[1] - 0.01, 58.0), (ARM_X[1] - 0.01, Y0 + 0.01), (ARM_X[1] + 20.0, Y0 + 0.01)]), *ARM_Z)   # gusset in the corner
    m += ext_x(cs([(RHW + PAD_T - 0.01, ARM_Z[0] + 0.01), (RHW + PAD_T - 0.01, -30.0), (RHW + PAD_T + 14.0, ARM_Z[0] + 0.01)]), 1.0, 4.0)   # web under the arm root
    m += box(CAB_X[0], CAB_X[1], Y0, Y1, *CAB_Z)
    x0, x1, y0, y1, z0, z1 = BORE
    m -= box(x0, x1, RHW - 0.1, y1, z0, z1)                                            # bore along the track, open through the pad to the slot
    m -= box(x0, CAV_X[0] + 0.1, y0, y1, z0, z1)                                       # bore out from the wall, into the cabin
    m -= box(x0, GROOVE[1], RHW - 0.1, RHW + PAD_T - 1.2, z0, z1)                      # link to the groove
    m -= box(GROOVE[0], GROOVE[1], RHW - 0.1, RHW + GROOVE[2], PAD_Z[0] - 0.1, PAD_Z[1] + 0.1)   # wire groove past the two T-nuts
    for z in M5_Z: m -= slot_y(SLOT_X, z, 2.65, ADJ, RHW - 0.1, RHW + PAD_T + 0.1)
    m -= box(CAV_X[0], CAV_X[1], CAV_Y0, Y1 + 0.1, *CAV_Z)                             # sensor pocket
    m -= box(CAV_X[0] - 1.0, CAV_X[1] + 1.0, LID_Y, Y1 + 0.1, CAV_Z[0] - 1.0, CAV_Z[1] + 1.0)    # lid rebate
    m -= rod_y(1.7, BX, 0, Y0 - 0.1, CAV_Y0 + 0.1)                                     # 3.4 hole for the 3 mm LED
    if kind == "pick":
        m -= cyl(4.1, 4.1, BX, YC, CAV_Z[1] - 0.1, TOPZ + 0.1)                         # socket for the pylon spigot
        m -= rod_x(WIRE_HOLE_R, YC, 0.0, CAV_X[1] - 0.1, CAB_X[1] + 0.1)               # lamp wires into the cabin
        for z in PIN_Z: m -= rod_x(PIN_R, YC, z, CAV_X[1] - 0.1, CAB_X[1] + 0.1)       # two filament pins hold the lamp backer
    return m


def lid(): return box(CAV_X[0] - 0.85, CAV_X[1] + 0.85, LID_Y + 0.05, Y1, CAV_Z[0] - 0.85, CAV_Z[1] + 0.85)


def pylon():
    """pick-up only, solid, no wire inside. Prints upside down (collar on the bed)."""
    m = cyl(R0 + 1.2, R0, BX, YC, PY0, PY0 + 2.0)                                      # foot flange on the cabin roof
    m += cyl(R0, R1, BX, YC, PY0 + 1.99, DK0 - 1.99)
    m += cyl(R1 + 0.9, R1 + 0.9, BX, YC, DK0 - 2.0, DK0)                               # collar under the crossarm
    m += cyl(4.0, 4.0, BX, YC, CAV_Z[1] + 0.3, PY0 + 0.01)                             # spigot into the cabin roof
    return m - cyl(PIN_R, PIN_R, BX, YC, DK0 - 6.0, DK0 + 0.1, 32)                     # hole for a filament pin into the crossarm


def deck():
    """pick-up only: the crossarm with the bearings of the two sheave wheels. Sits on the pylon collar and on the lamp top."""
    m = box(BX - ARM_HALF - 0.8, BX + ARM_HALF + 0.8, YC - HW, YC + HW, DK0, DK1)
    for s in (-1, 1):
        x = BX + s * WH_DX
        for t in (-1, 1):
            y0, y1 = sorted((YC + t * (WH_W / 2 + 0.3), YC + t * (WH_W / 2 + 1.9)))
            m += ext_y(cs([(x - 4.5, DK1 - 0.01), (x + 4.5, DK1 - 0.01), (x + 2.4, WH_Z + 2.4), (x - 2.4, WH_Z + 2.4)]), y0, y1)
            m -= rod_y(0.95, x, WH_Z, y0 - 0.1, y1 + 0.1)
    return m - cyl(PIN_R, PIN_R, BX, YC, DK0 - 0.1, DK1 + 0.1, 32)


def wheel():
    m = Manifold.revolve(cs([(1.1, 0), (WH_R, 0), (WH_R, 1.1), (WH_R - 1.2, 2.0), (WH_R, 2.9), (WH_R, WH_W), (1.1, WH_W)]), 72)
    for k in range(5):
        a = math.radians(72 * k + 90)
        m -= cyl(1.35, 1.35, 3.9 * math.cos(a), 3.9 * math.sin(a), -1, WH_W + 1, 24)
    return m


def lamp_cap():
    """pick-up only, WHITE: box open at the back, 0.8 front wall toward the room. Prints front face down."""
    x0, x1 = LAMP_X; z0, z1 = LAMP_Z; w = LAMP_WALL
    m = box(x0, x1, Y0, Y1, z0, z1) - box(x0 - 0.1, x1 - LAMP_FRONT, Y0 + w, Y1 - w, z0 + w, z1 - w)
    for y in (Y0 + w - 0.01, Y1 - w - 1.6 + 0.01):                                     # four stop posts: the backer sits against them
        for z in (z0 + w - 0.01, z1 - w - 1.6 + 0.01): m += box(x0 + BACK_T + 0.1, x1 - LAMP_FRONT + 0.01, y, y + 1.6, z, z + 1.6)
    return m


def lamp_backer():
    """pick-up only, grey: plate behind the strip, closes the back of the lamp. Wire channel on the strip face. Prints back face down."""
    x0 = LAMP_X[0]; z0, z1 = LAMP_Z; w = LAMP_WALL + 0.15
    m = box(x0, x0 + BACK_T, Y0 + w, Y1 - w, z0 + w, z1 - w)
    m -= rod_x(WIRE_HOLE_R, YC, 0.0, x0 - 0.1, x0 + BACK_T + 0.1)
    m -= box(x0 + BACK_T - 1.4, x0 + BACK_T + 0.1, YC - 2.2, YC + 2.2, STRIP_Z[0] - 3.5, 0.0)     # wire channel from below the lower strip end to the hole
    for z in PIN_Z: m -= rod_x(PIN_R, YC, z, x0 - 0.1, x0 + 1.6)
    return m


STRIP_Z = (LAMP_Z[1] - LAMP_WALL - 0.35 - STRIP_LEN, LAMP_Z[1] - LAMP_WALL - 0.35)      # strip against the top end of the backer
STRIP_ZC = sum(STRIP_Z) / 2
def strip():
    """3 LEDs of cut 10 mm strip stuck on the backer, LEDs toward the room"""
    x = LAMP_X[0] + BACK_T
    m = box(x, x + STRIP_T, YC - STRIP_W / 2, YC + STRIP_W / 2, *STRIP_Z)
    for k in (-1, 0, 1):
        z = STRIP_ZC + k * LED_PITCH
        m += box(x + STRIP_T - 0.01, x + STRIP_T + STRIP_LED[2], YC - 2.5, YC + 2.5, z - 2.5, z + 2.5)
    return m
LED_GAP = LAMP_D - LAMP_FRONT - BACK_T - STRIP_T - STRIP_LED[2]      # LED top to the inside of the diffuser wall


def wheel_at(s): return wheel().rotate([-90, 0, 0]).translate([BX + s * WH_DX, YC - WH_W / 2, WH_Z])
def axle(s): return rod_y(0.875, BX + s * WH_DX, WH_Z, YC - WH_W / 2 - 2.4, YC + WH_W / 2 + 2.4)
def sensor_half(): return box(BX - 10, BX + 10, CAV_Y0, CAV_Y0 + SENSOR[1], -5, 5) + rod_y(1.5, BX, 0, CAV_Y0 - LED_OUT, CAV_Y0)
def screws():
    m = Manifold()
    for z in M5_Z: m += rod_y(4.75, SLOT_X, z, RHW + PAD_T, RHW + PAD_T + 2.75)
    return m
LED_TIP = CAV_Y0 - LED_OUT                # 78.2: tip of the LED, 0.2 inside the inner face


# ---------------- one stop in world axes ----------------
def P(name, m, mat, grp, sy=0): return dict(name=name, m=m, mat=mat, grp=grp, sy=sy)
BODY, WHITE = "p_grey", "p_white"
PRINTED = ("bracket", "lid", "pylon", "crossarm", "sheave wheel", "lamp", "lamp backer")


def half(kind="top", lit=None):
    """the +y half, z from the beam"""
    out = [P("bracket", bracket(kind), BODY, "print"), P("lid", lid(), BODY, "print")]
    if kind == "pick":
        out += [P("pylon", pylon(), BODY, "print"), P("crossarm", deck(), BODY, "print"),
                P("lamp", lamp_cap(), ("on_" + lit) if lit else WHITE, "print"), P("lamp backer", lamp_backer(), BODY, "print"), P("strip", strip(), "pcb", "light")]
        for s in (-1, 1): out += [P("sheave wheel", wheel_at(s), BODY, "print"), P("axle", axle(s), "steel", "axle")]
    out += [P("sensor half", sensor_half(), "sensor", "sensor"), P("screws", screws(), "steel", "hw")]
    return out


def station(zb, lit=None, kind=None):
    kind = kind or kind_at(zb); out = []
    for sy in (1, -1):
        for p in half(kind, lit):
            p["m"] = side(p["m"], sy).translate([0, 0, zb]); p["sy"] = sy; out.append(p)
    return out


def beam(zb, can_in):
    """infrared beam, emitter on the -y side. With a can in, it stops at the can end."""
    return rod_y(1.1, BX, zb, -LED_TIP, -G.LCAN / 2 if can_in else LED_TIP)


# ---------------- print positions ----------------
# key: (name, builder, how it lies on the bed, quantity, filament slot 1 grey ASA or 2 white PLA)
def _flip(m): return m.rotate([180, 0, 0])
PRINT = {
    "bracket_top_right":  ("top bracket, right (+y)", lambda: _flip(bracket("top")), "top face down, pad standing", 1, 1),
    "bracket_top_left":   ("top bracket, left (-y)", lambda: _flip(mir(bracket("top"))), "top face down, pad standing", 1, 1),
    "bracket_pick_right": ("pick-up bracket, right (+y)", lambda: _flip(bracket("pick")), "top face down, pad standing", 1, 1),
    "bracket_pick_left":  ("pick-up bracket, left (-y)", lambda: _flip(mir(bracket("pick"))), "top face down, pad standing", 1, 1),
    "lid":                ("cabin lid", lambda: lid().rotate([90, 0, 0]), "flat", 4, 1),
    "pylon":              ("pylon", lambda: _flip(pylon()), "upside down, collar on the bed", 2, 1),
    "crossarm":           ("crossarm", deck, "flat, bearings up", 2, 1),
    "wheel":              ("sheave wheel", wheel, "flat", 4, 1),
    "lamp_backer":        ("lamp backer", lambda: lamp_backer().rotate([0, -90, 0]), "back face down, wire channel up", 2, 1),
    "lamp_cap":           ("lamp, white", lambda: lamp_cap().rotate([0, 90, 0]), "front (diffuser) face down", 2, 2),
}


def print_pose(k):
    m = PRINT[k][1](); b = m.bounding_box()
    return m.translate([-(b[0] + b[3]) / 2, -(b[1] + b[4]) / 2, -b[2]])


# ---------------- wire route in the rear side slot ----------------
WALL_BRKT_Z = list(L.BRKT_Z)              # four 2020 corner brackets each side use the same slot


def covers(z0, z1):
    """slot cover strips between z0 and z1 with a gap and a wire saddle at each wall bracket (+y and -y)"""
    cuts = [(zb - L.BRKT[2] / 2 - 1.5, zb + L.BRKT[2] / 2 + 1.5) for zb in WALL_BRKT_Z if z0 < zb < z1]
    edges = [z0] + [v for c in cuts for v in c] + [z1]
    strips, saddles = Manifold(), Manifold()
    for a, b in zip(edges[0::2], edges[1::2]):
        strips += box(COVER[0], COVER[1], RHW, RHW + COVER[2], a, b)
    x0, x1, y0, y1, hz = BRKT_HOOD
    for a, b in cuts:
        zc = (a + b) / 2
        saddles += box(x0, x1, y0, y1, zc - hz, zc + hz) + box(SLOT_X - 3, SLOT_X + 3, RHW + 0.0, y0 + 0.01, zc + hz - 2.5, zc + hz) + box(SLOT_X - 3, SLOT_X + 3, RHW, y0 + 0.01, zc - hz, zc - hz + 2.5)
    return strips + mir(strips), saddles + mir(saddles), [(a, b) for a, b in zip(edges[0::2], edges[1::2])]


def mass_g(m, rho=1.07, wall=1.2, infill=0.15):
    """3 walls of 0.4 and 15 % infill, ASA 1.07 (EST)"""
    v = m.volume(); sh = min(m.surface_area() * wall, v)
    return (sh + infill * (v - sh)) * rho / 1000
