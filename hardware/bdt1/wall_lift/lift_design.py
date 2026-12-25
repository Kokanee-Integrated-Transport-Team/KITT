"""Wall basket lift, detailed assembly design. Single source of the numbers.
All dimensions in mm. Axes: x = out from the wall face (wall at x = 0), y = along the track
(across the rail), z = up from the floor.
EST = estimate. NV = not verified against a seller or maker page.
Nothing here has been built or tested.
"""
import math

G = 9.81

# ---------------- given by the owner ----------------
RAIL_TOP_TRACK = 2400.0      # track rail top above floor
PICKUP_NOM = 1050.0
TRAVEL = 1350.0
CAN_R = 33.1
CAN_L = 123.0
M_CAN = 0.39                 # kg

# ---------------- from the concept (pusher_basket/kitt_design.py, values printed by that file) ----------------
Z_CAN_REST_TOP = 2444.34     # can centre, basket at the top
Z_FLOOR_BACK_TOP = 2409.92   # basket floor at the back wall, basket at the top
Z_PLAT_TOP = 2415.0          # basket entry platform, basket at the top
CONCEPT_XT = 183.0           # concept wall face to track centre
GUARD_X = 145.0              # concept guard front panel (not designed here)

# ---------------- bought parts ----------------
# C-beam rail. 40 x 80 outside: verified. Slot layout and pocket size: standard profile, NV from a drawing.
RAIL_LEN = 1500.0            # length sold by Spool3D (Canada): 500, 1000, 1500
RAIL_D = 40.0                # x, depth from the wall
RAIL_HW = 40.0               # y, half width (80 wide)
RAIL_BASE = 20.0             # x, thickness of the back web (NV)
POCKET_HW = 20.0             # y, half width of the pocket (40 wide, NV)
SLOT_W = 6.0                 # slot width and depth, one retailer listing
RAIL_KG_M = 2.2              # 3D Printing Canada listing
# XLarge C-beam gantry plate
PLATE = 125.0                # 125 x 125: verified (Spool3D, Ooznest)
PLATE_T = 6.0                # verified
PLATE_KG = 0.232             # Ooznest
WHEEL_Y = 50.3               # wheel hole column from the rail centre: 100.6 spacing, one forum report (99.7 measured), NV
WHEEL_Z = 50.0               # wheel hole rows from the plate centre: EST, NV
# solid V wheel
WHEEL_OD = 23.9              # 23.89 seller listings
WHEEL_W = 10.2               # 10.23 seller listings
WHEEL_BRG = "625 (5 x 16 x 5), two per wheel"
WHEEL_AXIAL_N = 36.2         # static axial rating, Ooznest polycarbonate wheel. POM wheel rating NV.
WHEEL_RADIAL_N = 92.7        # static radial rating, same page
SPACER = 6.0                 # eccentric and plain spacer length: verified
ECC_OFFSET = 0.79            # eccentric offset: EST, NV
# lead screw
SCREW_D = 8.0
LEAD = 8.0                   # 4 start, 2 pitch
SCREW_LEN = 1500.0           # Spool3D lists 1500 as the longest. Straightness not guaranteed over 1000.
SCREW_D2 = 7.0               # pitch diameter = d - 0.5 P
SCREW_D3 = 5.5               # root diameter = d - 2 (0.5 P + 0.25), ISO 2904 formula, NV against a seller page
SCREW_KG_M = 0.30            # EST
# nut block (anti-backlash, POM)
NUT_L = 34.0                 # along the screw (assumed), Spool3D: 34 x 33 x 12
NUT_W = 33.0
NUT_T = 12.0
# bearing, collar, coupler
BRG = (8.0, 16.0, 5.0)       # 688ZZ / F688ZZ, the bearing named for the C-beam end mount
COLLAR = (8.0, 14.0, 7.0)    # 8 mm lock collar: outside diameter and height EST, NV
COUPLER_D = 19.0             # 5 to 8 mm flexible coupler D19 L25
COUPLER_L = 25.0
# motor: on hand, assumed to be the common 59 N.cm type (StepperOnline 17HS19-2004S1 drawing)
MOTOR_SQ = 42.3
MOTOR_L = 48.0
MOTOR_SHAFT = 24.0
MOTOR_HOLD = 0.59            # N.m at 2.0 A per phase
MOTOR_I_RATED = 2.0
MOTOR_ROTOR_J = 82e-7        # kg.m2 (82 g.cm2)
MOTOR_DETENT = 0.015         # N.m. EST. Not on the drawing. Typical NEMA 17 range 12 to 22 mN.m.
MOTOR_KG = 0.40              # EST
# lever microswitch KW11-3Z or SS-5GL size
SW = (6.4, 20.0, 10.0)       # x, y, z as mounted. EST, NV.
SW_TRIP = 3.0                # plate edge to the stop pad when the switch trips. EST, set by test.
# wall bracket: 2020 corner bracket
BRKT = (20.0, 20.0, 17.0)    # EST, NV

# ---------------- chosen layout ----------------
X_AXIS = 30.0                # screw axis = centre of the pocket (pocket is x 20 to 40). Rail sits on the wall face.
PLATE_X0 = RAIL_D - 10.0 + WHEEL_W / 2 + SPACER      # 41.1: wheel centre plane x = 30, half wheel, spacer
PLATE_X1 = PLATE_X0 + PLATE_T                        # 47.1
HANG_T = 8.0                 # printed hanger layer on the plate front
BK_X0 = PLATE_X1 + HANG_T    # 55.1 basket back wall
BK_T = 3.0
FOAM_T = 4.0
X_CAN = BK_X0 + BK_T + FOAM_T + CAN_R                # 95.2 can centre
DX_CONCEPT = BK_X0 - 50.0    # basket moves out by this against the concept (concept back wall at x 50)
XT_NEW = CONCEPT_XT + DX_CONCEPT
X_BASKET_FRONT = 127.0 + DX_CONCEPT
BASKET_HY = 66.5
BASKET_WALL = 3.0

PAD = 2.0                    # rubber pad on each hard stop
BACKOFF = 3.0                # working position to the switch trip point
Z_PLATE_TOP_EDGE = 2465.0    # plate top edge, basket at the top working position
ZC_TOP = Z_PLATE_TOP_EDGE - PLATE / 2                # plate centre at the top = 2402.5
ZC_BOT = ZC_TOP - TRAVEL
ZT = Z_PLATE_TOP_EDGE + BACKOFF + SW_TRIP + PAD      # rail top end = 2473
ZB = ZT - RAIL_LEN                                   # rail bottom end = 973
STOP_TOP = ZT - PAD                                  # pad face the plate top edge meets
BOT_BAR = 9.0                # raised stop bar on the bottom cap (takes up the spare length)
STOP_BOT = ZB + BOT_BAR + PAD                        # pad face the plate bottom edge meets
BLOCK_IN = 38.0              # length of each end block inside the pocket
CAP_T = 5.0
BRG_IN = 35.5                # bearing centre from the rail end
Z_SCREW_TOP = ZT - 18.5
Z_SCREW_BOT = Z_SCREW_TOP - SCREW_LEN
Z_COUPLER = (ZB - 7.0 - COUPLER_L, ZB - 7.0)
Z_MOTOR_FACE = Z_SCREW_BOT - 2.0 - MOTOR_SHAFT       # shaft tip 2 below the screw end
Z_MOTOR_BOT = Z_MOTOR_FACE - MOTOR_L
MPLATE_T = 5.0
BRKT_Z = [ZB + 150.0, ZB + 550.0, ZB + 950.0, ZB + 1350.0]
CRADLE_HZ = NUT_L / 2 + 0.15 + 4.0                   # nut 34 + 0.3 play + two 4 lips
FLOAT_X = 1.1
FLOAT_Y = 1.2
HOOK_Z = 25.0                # hanger top edge above the plate centre

# drive
RPM = 225.0
V_LIFT = LEAD * RPM / 60.0   # 30 mm/s
I_RUN = 0.5                  # A RMS, TMC2209 run current. EST, to be set by test.
I_HOME = 0.3                 # A RMS for homing. EST.
MU = 0.15                    # steel screw on a POM nut. EST.
T_FRICTION = 0.005           # N.m, bearings, wheels, nut preload. EST.
DERATE = 0.5                 # usable share of the holding torque at speed. EST.

# masses, kg. EST unless noted.
M_BASKET = 0.25
M_HANGER = 0.04
M_WHEELS = 4 * 0.013
M_CART_HW = 0.05
M_NUT = 0.03
M_CART = PLATE_KG + M_BASKET + M_HANGER + M_WHEELS + M_CART_HW + M_NUT
M_MOVING = M_CART + M_CAN


def boxes(zc=None):
    """All parts as axis aligned boxes: (name, group, kind, (x0,x1), (y0,y1), (z0,z1)).
    zc = plate centre height. Default is the top working position."""
    if zc is None:
        zc = ZC_TOP
    dz = zc - ZC_TOP
    B = []

    def add(name, group, kind, x, y, z):
        B.append((name, group, kind, (min(x), max(x)), (min(y), max(y)), (min(z), max(z))))

    # ---- fixed ----
    add("rail back web", "fixed", "rail", (0, RAIL_BASE), (-RAIL_HW, RAIL_HW), (ZB, ZT))
    add("rail flange -y", "fixed", "rail", (RAIL_BASE, RAIL_D), (-RAIL_HW, -POCKET_HW), (ZB, ZT))
    add("rail flange +y", "fixed", "rail", (RAIL_BASE, RAIL_D), (POCKET_HW, RAIL_HW), (ZB, ZT))
    for i, zb in enumerate(BRKT_Z):
        for s in (-1, 1):
            add("wall bracket %d %+d" % (i + 1, s), "fixed", "bracket", (0, BRKT[0]),
                (s * RAIL_HW, s * (RAIL_HW + BRKT[1])), (zb - BRKT[2] / 2, zb + BRKT[2] / 2))
    add("screw", "fixed", "screw", (X_AXIS - 4, X_AXIS + 4), (-4, 4), (Z_SCREW_BOT, Z_SCREW_TOP))
    # top end block
    add("top block body", "fixed", "print", (RAIL_BASE, RAIL_D), (-19.7, 19.7), (ZT - BLOCK_IN, ZT))
    add("top cap", "fixed", "print", (0, 50), (-RAIL_HW, RAIL_HW), (ZT, ZT + CAP_T))
    add("top switch cover", "fixed", "print", (RAIL_D, 50), (19.5, RAIL_HW), (ZT + CAP_T, ZT + 10))
    add("top stop pad", "fixed", "pad", (PLATE_X0 - 0.1, 49), (-RAIL_HW, 18), (ZT - PAD, ZT))
    add("top switch", "fixed", "switch", (PLATE_X0, PLATE_X0 + SW[0]), (20, 20 + SW[1]), (ZT - 1, ZT - 1 + SW[2]))
    # bottom end block with motor mount
    add("bottom block body", "fixed", "print", (RAIL_BASE, RAIL_D), (-19.7, 19.7), (ZB, ZB + BLOCK_IN))
    add("bottom cap", "fixed", "print", (0, 50), (-RAIL_HW, RAIL_HW), (ZB - CAP_T, ZB))
    add("bottom stop bar", "fixed", "print", (RAIL_D + 0.5, 50), (-RAIL_HW, 18), (ZB, ZB + BOT_BAR))
    add("bottom stop pad", "fixed", "pad", (PLATE_X0 - 0.1, 49), (-RAIL_HW, 18), (ZB + BOT_BAR, STOP_BOT))
    add("bottom switch", "fixed", "switch", (PLATE_X0, PLATE_X0 + SW[0]), (20, 20 + SW[1]), (STOP_BOT - 1 - SW[2], STOP_BOT - 1))
    for s in (-1, 1):
        add("motor cage wall %+d" % s, "fixed", "print", (10, 50), (s * 14, s * 19), (Z_MOTOR_FACE + MPLATE_T, ZB - CAP_T))
    add("motor plate", "fixed", "print", (X_AXIS - 21.15, X_AXIS + 21.15), (-21.15, 21.15), (Z_MOTOR_FACE, Z_MOTOR_FACE + MPLATE_T))
    add("motor", "fixed", "motor", (X_AXIS - 21.15, X_AXIS + 21.15), (-21.15, 21.15), (Z_MOTOR_BOT, Z_MOTOR_FACE))
    add("coupler", "fixed", "coupler", (X_AXIS - 9.5, X_AXIS + 9.5), (-9.5, 9.5), Z_COUPLER)
    # guard front panel from the concept (above and below the pick-up opening)
    add("guard front upper", "fixed", "guard", (GUARD_X, GUARD_X + 2), (-94, 94), (1225, 2376))
    add("guard front lower", "fixed", "guard", (GUARD_X, GUARD_X + 2), (-94, 94), (870, 1035))

    # ---- cart (moves with zc) ----
    add("gantry plate", "cart", "plate", (PLATE_X0, PLATE_X1), (-PLATE / 2, PLATE / 2), (zc - PLATE / 2, zc + PLATE / 2))
    xw = RAIL_D - 10.0
    for sy in (-1, 1):
        for sz in (-1, 1):
            t = "%+d %+d" % (sy, sz)
            cy, cz = sy * WHEEL_Y, zc + sz * WHEEL_Z
            r = WHEEL_OD / 2
            add("wheel " + t, "cart", "wheel", (xw - WHEEL_W / 2, xw + WHEEL_W / 2), (cy - r, cy + r), (cz - r, cz + r))
            add("wheel bolt head " + t, "cart", "bolt", (xw - WHEEL_W / 2 - 1.5, xw - WHEEL_W / 2), (cy - 4.6, cy + 4.6), (cz - 4.6, cz + 4.6))
            add(("eccentric spacer " if sy > 0 else "spacer ") + t, "cart", "spacer", (xw + WHEEL_W / 2, PLATE_X0), (cy - 5, cy + 5), (cz - 5, cz + 5))
            add("wheel nut " + t, "cart", "bolt", (PLATE_X1, PLATE_X1 + 7.8), (cy - 4.6, cy + 4.6), (cz - 4.6, cz + 4.6))
    add("nut block", "cart", "nut", (X_AXIS - NUT_T / 2, X_AXIS + NUT_T / 2), (-NUT_W / 2, NUT_W / 2), (zc - NUT_L / 2, zc + NUT_L / 2))
    cb = X_AXIS + NUT_T / 2 + FLOAT_X
    add("nut cradle base", "cart", "print", (cb, PLATE_X0), (-19.2, 19.2), (zc - CRADLE_HZ, zc + CRADLE_HZ))
    for sz in (-1, 1):
        for sy in (-1, 1):
            add("nut cradle lip %+d %+d" % (sz, sy), "cart", "print", (X_AXIS - 4, cb), (sy * 7, sy * 19.2),
                (zc + sz * (CRADLE_HZ - 4), zc + sz * CRADLE_HZ))
    add("hanger plate", "cart", "print", (PLATE_X1, BK_X0), (-40, 40), (zc - PLATE / 2, zc + HOOK_Z))
    add("basket hook", "cart", "basket", (PLATE_X1, BK_X0), (-40, 40), (zc + HOOK_Z + 0.5, zc + PLATE / 2 - 3))
    fb = Z_FLOOR_BACK_TOP + dz
    hy = BASKET_HY + BASKET_WALL
    add("basket back wall", "cart", "basket", (BK_X0, BK_X0 + BK_T), (-hy, hy), (fb - 3, fb + 52))
    add("foam pad", "cart", "foam", (BK_X0 + BK_T, BK_X0 + BK_T + FOAM_T), (-55, 55), (fb + 16, fb + 50))
    xs = 106.0 + DX_CONCEPT
    add("basket floor", "cart", "basket", (BK_X0 + BK_T, xs), (-hy, hy), (fb - 3, fb + 1.3))
    add("basket entry platform", "cart", "basket", (xs, X_BASKET_FRONT), (-hy, hy), (fb + 0.8, Z_PLAT_TOP + dz))
    for s in (-1, 1):
        add("basket end wall %+d" % s, "cart", "basket", (BK_X0 + BK_T, X_BASKET_FRONT), (s * BASKET_HY, s * hy), (fb + 1.3, fb + 52))
        add("basket rib %+d" % s, "cart", "basket", (BK_X0, X_BASKET_FRONT - 4), (s * 45 - 2, s * 45 + 2), (fb - 38, fb - 3))
    zcan = Z_CAN_REST_TOP + dz
    add("can", "cart", "can", (X_CAN - CAN_R, X_CAN + CAN_R), (-CAN_L / 2, CAN_L / 2), (zcan - CAN_R, zcan + CAN_R))
    return B


# pairs that touch or pass through each other by design
ALLOWED = [
    ("screw", "top block body"), ("screw", "bottom block body"), ("screw", "bottom cap"), ("screw", "coupler"),
    ("screw", "nut block"), ("top switch", "top cap"), ("top switch", "top switch cover"),
    ("wheel", "rail flange"), ("can", "basket"), ("can", "foam pad"), ("basket", "basket"),
]


def allowed(a, b):
    for p, q in ALLOWED:
        if (a.startswith(p) and b.startswith(q)) or (a.startswith(q) and b.startswith(p)):
            return True
    return False


def numbers():
    d = {}
    W = M_MOVING * G
    d["m_cart"] = M_CART
    d["m_moving"] = M_MOVING
    d["W"] = W
    # travel fit
    d["plate_travel_available"] = (STOP_TOP - STOP_BOT) - PLATE
    d["plate_travel_needed"] = TRAVEL + 2 * (BACKOFF + SW_TRIP)
    d["travel_spare"] = d["plate_travel_available"] - d["plate_travel_needed"]
    d["screw_needed"] = (ZT - 18.5) - (ZB - 7.0 - COUPLER_L + 13.5)
    d["z_top_of_lift"] = ZT + 10.0
    d["z_lowest"] = Z_MOTOR_BOT
    # wheel loads: moment about the wheel plane, which is also the screw axis plane (x = 30)
    xw = RAIL_D - 10.0
    M = (M_CAN * (X_CAN - xw) + M_BASKET * (X_CAN - 2 - xw) + M_HANGER * (PLATE_X1 + 4 - xw)
         + (PLATE_KG + M_CART_HW) * ((PLATE_X0 + PLATE_X1) / 2 - xw)) * G / 1000.0
    d["M_overhang"] = M
    d["F_wheel_axial"] = M * 1000.0 / (2 * WHEEL_Z) / 2.0
    d["wheel_axial_margin"] = WHEEL_AXIAL_N / d["F_wheel_axial"]
    # screw
    lam = math.atan(LEAD / (math.pi * SCREW_D2))
    phi = math.atan(MU / math.cos(math.radians(15.0)))
    d["lead_angle_deg"] = math.degrees(lam)
    d["friction_angle_deg"] = math.degrees(phi)
    r = SCREW_D2 / 2000.0
    d["T_lift"] = W * r * math.tan(lam + phi) + T_FRICTION
    d["T_backdrive"] = W * r * math.tan(lam - phi)
    d["T_hold_run"] = MOTOR_HOLD * (I_RUN * math.sqrt(2)) / MOTOR_I_RATED
    d["T_usable"] = d["T_hold_run"] * DERATE
    d["torque_margin"] = d["T_usable"] / d["T_lift"]
    d["detent_margin"] = (MOTOR_DETENT + T_FRICTION) / d["T_backdrive"]
    d["F_stall_run"] = d["T_hold_run"] / (r * math.tan(lam + phi))
    d["F_stall_home"] = MOTOR_HOLD * (I_HOME * math.sqrt(2)) / MOTOR_I_RATED / (r * math.tan(lam + phi))
    d["F_stall_full"] = MOTOR_HOLD / (r * math.tan(lam + phi))
    # critical speed: both ends in one bearing each (simply held), root diameter, length between bearings
    L = (RAIL_LEN - 2 * BRG_IN) / 1000.0
    k = math.sqrt(2.0e11 / 7850.0) * (SCREW_D3 / 1000.0 / 4.0)
    d["L_between_bearings"] = L * 1000.0
    d["crit_rpm"] = (math.pi / 2.0) / L ** 2 * k * 60.0
    d["speed_ratio"] = RPM / d["crit_rpm"]
    I = math.pi * SCREW_D3 ** 4 / 64.0
    d["euler_N"] = math.pi ** 2 * 200000.0 * I / (L * 1000.0) ** 2
    d["t_travel"] = TRAVEL / V_LIFT + 1.0
    # weight on the wall
    d["m_total"] = RAIL_LEN / 1000 * RAIL_KG_M + SCREW_LEN / 1000 * SCREW_KG_M + MOTOR_KG + M_MOVING + 0.30
    d["shear_per_fixing_N"] = d["m_total"] * G / 8.0
    d["pick_can_centre"] = Z_CAN_REST_TOP - TRAVEL
    d["pick_floor"] = Z_FLOOR_BACK_TOP - TRAVEL
    return d


# printed parts: name, material, bounding size (mm), estimated mass (g)
PRINTED = [
    ("Top end block (bearing seat, cap, switch pocket)", "PETG or ASA", (80, 50, 48), 45),
    ("Bottom end block with motor mount (bearing seat, cap, stop bar, cage, motor plate)", "PETG or ASA", (80, 52, 83), 95),
    ("Nut cradle", "PETG or ASA", (38.4, 15.1, 42.3), 8),
    ("Hanger plate (fixed half of the cleat)", "ASA", (80, 8, 87.5), 40),
    ("Basket with hook, ribs and thumb screw foot", "ASA", (139, 85, 100), 250),
]
BED = 256.0

SRC = {
    "spool_rail": "https://spool3d.ca/c-beam-v-slot-aluminum-extrusion/",
    "spool_plate": "https://spool3d.ca/extra-large-c-beam-gantry-plate/",
    "spool_wheel": "https://spool3d.ca/solid-v-slot-wheel-pom/",
    "spool_ecc": "https://spool3d.ca/eccentric-spacer/",
    "spool_spacer": "https://spool3d.ca/aluminum-spacer/",
    "spool_screw": "https://spool3d.ca/lead-screw-8mm-2mm-pitch-8mm-lead/",
    "spool_nut": "https://spool3d.ca/anti-backlash-nut-block-for-8mm-lead-screw-injection-moulded/",
    "spool_collar": "https://spool3d.ca/8mm-lock-collar-for-lead-screw/",
    "spool_endmount": "https://spool3d.ca/c-beam-end-mount/",
    "spool_tnut": "https://spool3d.ca/m5-t-nut-hammer-head-nickel-plated/",
    "spool_bracket": "https://spool3d.ca/2020-aluminum-corner-bracket/",
    "p3d_coupler": "https://3dprintingcanada.com/products/flexible-coupling-5mmx8mm",
    "p3d_rail": "https://3dprintingcanada.com/products/c-beam-v-slot-extrusion-20-series-40mm-x-80mm-x-2-5m-black",
    "ooz_screw": "https://ooznest.co.uk/1557mm-workbee-replacement-tr8x8-2P-lead-screw",
    "ooz_plate": "https://ooznest.co.uk/product/c-beam-xl-gantry-plate-kit",
    "ooz_wheel": "https://ooznest.co.uk/product/solid-v-xtreme-wheel",
    "bulk_rail": "https://bulkman3d.com/product/v-slot-4080/",
    "bulk_kit": "https://bulkman3d.com/product/cbk/",
    "motor": "https://static.maritex.eu/file/display/5sXxpHH1SP-JwnhJEZ0lhfX-xdYKZRi3/17HS19-2004S1_Full_Datasheet.pdf",
}

# parts list: (no, qty, part, size, source, unit price CAD or None, price status)
# status: "page" = price read on the seller page; "range" = page shows a range, top of range used;
# "est" = estimate, no page price; "hand" = on hand.
PARTS = [
    (1, 1, "C-beam V-slot rail, black or silver", "40 x 80 x 1500", "Spool3D", 72.00, "range"),
    (2, 1, "XLarge C-beam gantry plate", "125 x 125 x 6", "Spool3D", 21.00, "page"),
    (3, 4, "Solid V-slot wheel, POM, with two 625 bearings", "23.9 OD x 10.2", "Spool3D", 5.00, "page"),
    (4, 2, "Eccentric spacer", "6 long, M5", "Spool3D", 2.50, "page"),
    (5, 2, "Aluminium spacer", "6 long, M5", "Spool3D", 1.00, "range"),
    (6, 1, "T8 lead screw, lead 8 (4 start), pitch 2", "8 dia x 1500", "Spool3D", 33.00, "range"),
    (7, 1, "Anti-backlash nut block, POM, lead 8", "34 x 33 x 12", "Spool3D", 12.00, "page"),
    (8, 2, "Lock collar for 8 screw", "8 bore", "Spool3D", 1.50, "page"),
    (9, 2, "Flanged ball bearing F688ZZ", "8 x 16 x 5", "bearing supplier", 4.00, "est"),
    (10, 1, "Flexible coupler", "5 to 8, D19 L25", "3D Printing Canada", 6.95, "snip"),
    (11, 1, "NEMA 17 stepper, 59 N.cm, 1.8 deg", "42 x 42 x 48", "on hand", 0.00, "hand"),
    (12, 2, "Lever microswitch, KW11-3Z or SS-5GL size", "20 x 10 x 6.4", "electronics supplier", 2.00, "est"),
    (13, 8, "2020 aluminium corner bracket (wall bracket)", "20 x 20 x 17", "Spool3D", 2.00, "page"),
    (14, 16, "M5 T-nut, hammer head, 20 series", "M5", "Spool3D", 0.40, "range"),
    (15, 4, "M5 x 30 low profile screw (wheel axles)", "M5 x 30", "hardware lot", None, "lot"),
    (16, 4, "M5 nyloc nut", "M5", "hardware lot", None, "lot"),
    (17, 14, "M5 x 10 button head screw (T-nuts)", "M5 x 10", "hardware lot", None, "lot"),
    (18, 6, "M5 x 16 screw, with M5 heat-set inserts (cradle, hanger)", "M5 x 16", "hardware lot", None, "lot"),
    (19, 4, "M3 x 10 screw (motor)", "M3 x 10", "hardware lot", None, "lot"),
    (20, 4, "M2 x 12 screw and nut (switches)", "M2 x 12", "hardware lot", None, "lot"),
    (21, 1, "Hardware lot, items 15 to 20, plus precision shims", "", "hardware store", 15.00, "est"),
    (22, 8, "Toggle bolt for 1/2 in. gypsum board (snap toggle type)", "3/16 in.", "hardware store", 2.00, "est"),
    (23, 1, "Rubber pad strip 2 thick, foam pad 4 thick", "", "hardware store", 5.00, "est"),
    (24, 1, "M5 thumb screw (basket lock)", "M5 x 16", "hardware store", 2.00, "est"),
    (25, 1, "Filament for the 5 printed parts, about 440 g", "ASA, PETG", "on hand or any", 14.00, "est"),
]


def parts_total():
    page = sum(q * p for _, q, _, _, _, p, s in PARTS if p is not None and s == "page")
    rng = sum(q * p for _, q, _, _, _, p, s in PARTS if p is not None and s == "range")
    est = sum(q * p for _, q, _, _, _, p, s in PARTS if p is not None and s in ("est", "snip"))
    return page, rng, est, page + rng + est


if __name__ == "__main__":
    for k, v in numbers().items():
        print("%-26s %.3f" % (k, v))
    print("ZT %.1f ZB %.1f ZC_TOP %.1f ZC_BOT %.1f motor %.1f to %.1f screw %.1f to %.1f" % (
        ZT, ZB, ZC_TOP, ZC_BOT, Z_MOTOR_BOT, Z_MOTOR_FACE, Z_SCREW_BOT, Z_SCREW_TOP))
    print("XT new %.1f  parts total" % XT_NEW, parts_total())
