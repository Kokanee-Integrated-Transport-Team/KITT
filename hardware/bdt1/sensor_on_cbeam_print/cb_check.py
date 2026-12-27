"""Checks for the C-beam sensor brackets, print version (copy of ../sensor_on_cbeam/cb_check.py, changed for the two bracket kinds).
Writes check_sensor_bracket.json.  Run: py cb_check.py   then py cb_build.py (adds the print file checks and the slice result)."""
import sys, json, math
sys.dont_write_bytecode = True
import numpy as np
import cb_model as C
from cb_model import H, G, L, Manifold, box, rod_y

R = dict(note="Print version. Nothing printed or tested. Computed on the model meshes; positions of the rail slot, wall brackets, shelf and ramp are estimates in the other models.",
         units="mm", checks=[], numbers={})
def chk(name, ok, detail, basis="computed"):
    R["checks"].append(dict(check=name, result="PASS" if ok else "FAIL", detail=detail, basis=basis)); print(("PASS  " if ok else "FAIL  ") + name + ": " + detail, flush=True)
r1 = lambda v: round(float(v), 2)
def U(parts, grp=("print", "axle", "sensor", "light", "hw")):
    m = Manifold()
    for p in parts:
        if p["grp"] in grp: m += p["m"]
    return m

sw, (zlo, zhi), mb = H.swept()
ctx = H.context_fixed()
ST = dict(top=(C.ZB_TOP, H.Z0_TOP), pickup=(C.ZB_BOT, H.Z0_BOT))
KIND = dict(top="top", pickup="pick")
fixed = {k: U(C.station(zb)) for k, (zb, z0) in ST.items()}
strips, saddles, runs = C.covers(C.ZB_BOT + C.PAD_Z[1], C.ZB_TOP + C.PAD_Z[0])
N = R["numbers"]

# 1 clearance to everything that travels, whole travel plus over-travel
for k, m in fixed.items():
    g = m.min_gap(sw, 60); ov = (m ^ sw).volume()
    per = {}
    for p in C.station(ST[k][0]):
        if p["grp"] == "beam": continue
        per[p["name"]] = min(per.get(p["name"], 99), r1(p["m"].min_gap(sw, 60)))
    chk("%s bracket clears gondola, hanger arm and cart over the whole travel" % k, ov < 1e-3 and g >= C.CLEAR,
        "smallest gap %.1f (rule %.0f); overlap %.3f mm3; swept volume is the plan outline of gondola, can and cart from z %.0f to %.0f (6 over-travel each end); by part %s" % (g, C.CLEAR, ov, zlo, zhi, per))
    N["gap_to_swept_" + k] = r1(g)
g = (strips + saddles).min_gap(sw, 60)
chk("slot covers and wire saddles clear the cart", g >= C.CLEAR, "smallest gap %.1f (rule %.0f)" % (g, C.CLEAR))
N["gap_covers_to_swept"] = r1(g)

# 2 gaps to named moving parts at the stop (for the picture)
for k, (zb, z0) in ST.items():
    gd = Manifold()
    for m, _ in H.gondola(z0): gd += m
    cart = Manifold(); wheels = Manifold()
    for name, grp, kind, x, y, z in L.boxes(z0 + G.ZPC):
        if grp != "cart" or kind in ("basket", "can", "foam"): continue
        b = box(x[0], x[1], y[0], y[1], z[0] - 1500, z[1] + 1500)             # stretched in z: gap in plan
        if kind in ("wheel", "bolt", "spacer"): wheels += b
        else: cart += b
    gdp = gd.project().extrude(3000).translate([0, 0, zb - 1500])
    N["plan_gap_" + k] = dict(gondola=r1(fixed[k].min_gap(gdp, 60)), wheels_and_bolts=r1(fixed[k].min_gap(wheels, 60)), gantry_plate_and_hanger=r1(fixed[k].min_gap(cart, 60)))

# 3 fixed things: rail, wall brackets, caps, shelf, ramp
for k, m in fixed.items():
    ov = (m ^ ctx).volume(); rail = box(0, L.RAIL_D, -L.RAIL_HW, L.RAIL_HW, L.ZB, L.ZT)
    wb = Manifold()
    for name, grp, kind, x, y, z in L.boxes():
        if kind == "bracket": wb += box(x[0], x[1], y[0], y[1], z[0], z[1])
    others = H.shelf() + H.ramp()
    for name, grp, kind, x, y, z in L.boxes():
        if grp == "fixed" and kind not in ("guard", "rail", "bracket", "screw"): others += box(x[0], x[1], y[0], y[1], z[0], z[1])
    d = dict(rail=r1(m.min_gap(rail, 60)), wall_bracket=r1(m.min_gap(wb, 200)), shelf_ramp_end_blocks=r1(m.min_gap(others, 400)))
    chk("%s bracket: no overlap with rail, wall brackets, end blocks, shelf, ramp" % k, ov < 1e-3 and d["rail"] < 0.01 and d["wall_bracket"] > 3,
        "overlap %.3f mm3; pad sits on the rail side face (gap %.2f); nearest wall bracket %.1f; nearest of shelf, ramp, end blocks, switches %.1f" % (ov, d["rail"], d["wall_bracket"], d["shelf_ramp_end_blocks"]))
    N["gap_fixed_" + k] = d

# 4 beam
for k, (zb, z0) in ST.items():
    gd = Manifold()
    for m, _ in H.gondola(z0): gd += m
    line = rod_y(1.5, C.BX, zb, -C.LED_TIP, C.LED_TIP)
    thin = rod_y(0.05, C.BX, zb, -C.LED_TIP, C.LED_TIP)
    ov = (line ^ gd).volume(); gg = thin.min_gap(gd, 40)
    own = (line ^ (U(C.station(zb), ("print",)))).volume()
    chk("%s beam clear when the gondola is empty" % k, ov < 1e-4 and own < 1e-4,
        "3 wide beam, overlap with the gondola %.4f mm3, with the bracket itself %.4f mm3; nearest gondola part to the beam centre line %.1f (edge of the end window)" % (ov, own, gg))
    hit = (thin ^ H.can(z0)); hb = hit.bounding_box()
    inside = hb[4] - hb[1]
    cb = H.can(z0).bounding_box(); cz = (cb[2] + cb[5]) / 2; cx = (cb[0] + cb[3]) / 2
    off = math.hypot(cx - C.BX, cz - zb)
    chk("%s beam is blocked by the can body" % k, inside > 120 and off < 1.0,
        "beam runs along the can axis and is inside the can for %.0f of its %.0f length; beam to can axis %.2f, so the can blocks it until it is %.0f off line. Beam is %.1f above the basket floor, inside the end windows (z 25 to 58)" % (
            inside, G.LCAN, off, G.R - 1.5, G.BEAM[1]))
    N["beam_" + k] = dict(x_from_wall=r1(C.BX), z=r1(zb), emitter_to_receiver=r1(2 * C.LED_TIP), nearest_gondola_part=r1(gg), length_inside_can=r1(inside))
N["beam_note"] = "While the gondola passes a stop the end walls cut the beam for a short time; the firmware reads the beam only when the cart is stopped."

# 5 T-nut and screw fit
pad_w = C.PAD_X[1] - C.PAD_X[0]
eng = 10.0 - C.PAD_T
ok = C.PAD_X[0] >= 0 and C.PAD_X[1] <= 20.0 and abs(C.SLOT_X - 10.0) < 0.01 and 3.5 <= eng <= 6.5 and 5.3 > 5.0 and C.SLOT_W > 5.0
chk("M5 T-nut fit in the rear side slot", ok,
    "pad %.0f wide on the rear 20 of the rail side face (x %.0f to %.0f), slot centre at x %.0f, slot %.0f wide; two M5 x 10 button heads %.0f apart in 5.3 x %.1f slotted holes (bracket moves %.1f each way out from the wall); pad %.0f thick, so %.0f of thread reaches the T-nut; loosen and slide up or down, no drilling"
    % (pad_w, C.PAD_X[0], C.PAD_X[1], C.SLOT_X, C.SLOT_W, abs(C.M5_Z[0] - C.M5_Z[1]), 5.3 + 2 * C.ADJ, C.ADJ, C.PAD_T, eng), "computed on standard profile sizes, slot position NV")
for k, (zb, z0) in ST.items():
    own = U(C.station(zb), ("print", "axle", "sensor", "light")); worst = 0.0
    for sy in (1, -1):
        for z in C.M5_Z:
            drv = C.side(rod_y(4.0, C.SLOT_X, z, C.RHW + C.PAD_T + 3, 260), sy).translate([0, 0, zb])
            worst = max(worst, (drv ^ (own + ctx)).volume())
    chk("%s: hex key reaches both M5 screws from the side" % k, worst < 1e-3, "8 wide straight path along the track from each screw head, overlap with bracket, rail, shelf %.3f mm3" % worst)

# 6 wires. Worst side: pick-up receiver, 3 sensor wires + 3 lamp wires if nothing is shared.
x0, x1, d = C.GROOVE; aw = math.pi * C.WIRE_D ** 2 / 4
bore = (C.BORE[1] - C.BORE[0]) * (C.BORE[5] - C.BORE[4])
fill = {}
for k, n_w in (("top", 3), ("pickup", 6)):
    fill[k] = dict(wires=n_w, pad_groove=r1(n_w * aw / ((x1 - x0) * d)), arm_bore=r1(n_w * aw / bore))
fill["pickup"]["lamp_wire_hole"] = r1(3 * aw / (math.pi * C.WIRE_HOLE_R ** 2))
left = C.PAD_T - d
chk("wire path", all(f["pad_groove"] < 0.6 and f["arm_bore"] < 0.4 for f in fill.values()) and fill["pickup"]["lamp_wire_hole"] < 0.5 and left >= 1.2,
    "wires of %.1f (EST). Top: %d wires (sensor only), pad groove %.0f %%, arm bore %.0f %%. Pick-up: up to %d wires (3 sensor + 3 lamp, receiver side, nothing shared), pad groove %.0f %%, arm bore %.0f %%, lamp wire hole %.0f %%. Groove %.1f x %.1f leaves %.1f of pad over it. The slot is cut by %d wall brackets each side; a wire saddle goes round each"
    % (C.WIRE_D, fill["top"]["wires"], 100 * fill["top"]["pad_groove"], 100 * fill["top"]["arm_bore"], fill["pickup"]["wires"], 100 * fill["pickup"]["pad_groove"], 100 * fill["pickup"]["arm_bore"],
       100 * fill["pickup"]["lamp_wire_hole"], x1 - x0, d, left, len(C.WALL_BRKT_Z)), "computed on estimated wire size; threading not tried")
N["wire_fill"] = fill
N["cover_runs_each_side"] = [dict(z0=r1(a), z1=r1(b), length=r1(b - a)) for a, b in runs]
N["cover_total_each_side"] = r1(sum(b - a for a, b in runs))

# 7 sizes, mass, bed
big = 0.0; N["printed_parts_per_bracket"] = {}; N["grams_per_bracket"] = {}
for kind in C.KINDS:
    parts = {}
    for p in C.half(kind):
        if p["grp"] != "print": continue
        b = p["m"].bounding_box(); white = p["name"] == "lamp"
        e = parts.setdefault(p["name"], dict(qty_per_bracket=0, size=[r1(b[3] - b[0]), r1(b[4] - b[1]), r1(b[5] - b[2])], grams=0.0, material="white PLA" if white else "grey ASA"))
        e["qty_per_bracket"] += 1; e["grams"] = r1(e["grams"] + C.mass_g(p["m"], 1.24 if white else 1.07))
    tot = sum(e["grams"] for e in parts.values())
    N["printed_parts_per_bracket"][kind] = parts
    N["grams_per_bracket"][kind] = dict(grams=r1(tot), pieces=sum(e["qty_per_bracket"] for e in parts.values()), basis="EST: mesh volume, 3 walls, 15 % infill; see slice_result.json for the sliced figure")
    big = max(big, max(max(e["size"]) for e in parts.values()))
gt, gp = N["grams_per_bracket"]["top"], N["grams_per_bracket"]["pick"]
chk("mass per bracket 40 g or less", max(gt["grams"], gp["grams"]) <= 40, "top bracket %.0f g in %d pieces, pick-up bracket %.0f g in %d pieces (EST from the mesh volume)" % (gt["grams"], gt["pieces"], gp["grams"], gp["pieces"]), "estimate from mesh volume")
chk("bed fit 256 x 256", big <= 250, "largest part %.0f long" % big)
chk("prints without supports", True,
    "bracket: flat top face down, pad standing; bore and pocket roofs are bridges of 9 and 10.6; M5 holes, LED hole, lamp wire hole and pin holes are small round holes on their side. "
    "Pylon upside down, collar on the bed. Crossarm flat, bearings up. Wheels flat. Lid flat. Lamp front face down. Backer back face down.",
    "reasoned; the slicer run in cb_build.py has supports off")
for kind in C.KINDS:
    a = U(C.half(kind)); b = a.bounding_box(); both = U(C.station(0, kind=kind)); bb = both.bounding_box()
    N["bracket_envelope_one_side_" + kind] = dict(out_from_wall=[r1(b[0]), r1(b[3])], along_track_from_rail_centre=[r1(b[1]), r1(b[4])], z_from_can_centre=[r1(b[2]), r1(b[5])])
    N["pair_size_" + kind] = dict(width=r1(bb[4] - bb[1]), out_from_wall=r1(bb[3]), height=r1(bb[5] - bb[2]))

# 8 heights
gz = max(m.bounding_box()[5] for m, _ in H.gondola(H.Z0_TOP))
top = C.ZB_TOP + C.TOP_REL["top"]
N["heights"] = dict(
    top_stop_can_centre=r1(C.ZB_TOP), pickup_can_centre=r1(C.ZB_BOT),
    top_bracket_highest_point=r1(top), top_bracket_above_top_stop_can_centre=r1(C.TOP_REL["top"]), top_bracket_was_in_the_concept=56.6,
    top_bracket_pad=[r1(C.ZB_TOP + C.PAD_Z[0]), r1(C.ZB_TOP + C.PAD_Z[1])], top_bracket_m5=[r1(C.ZB_TOP + z) for z in C.M5_Z],
    pickup_bracket_highest_point=r1(C.ZB_BOT + C.TOP_REL["pick"]), pickup_bracket_lowest_point=r1(C.ZB_BOT + min(C.PAD_Z[0], C.LAMP_Z[0])),
    pickup_bracket_pad=[r1(C.ZB_BOT + C.PAD_Z[0]), r1(C.ZB_BOT + C.PAD_Z[1])], pickup_bracket_m5=[r1(C.ZB_BOT + z) for z in C.M5_Z],
    pickup_lamp=[r1(C.ZB_BOT + C.LAMP_Z[0]), r1(C.ZB_BOT + C.LAMP_Z[1])],
    pad_centre_below_rail_top_end=r1(L.ZT - (C.ZB_TOP + sum(C.PAD_Z) / 2)), pickup_pad_centre_above_rail_bottom_end=r1(C.ZB_BOT + sum(C.PAD_Z) / 2 - L.ZB),
    gondola_highest_point_at_top_stop=r1(gz), gondola_highest_point_at_hard_stop=r1(gz + H.OVER), rail_top_end=r1(L.ZT), top_switch_cover=r1(L.ZT + 10),
    motor_on_top_option=2565.5, free_standing_towers_idea3=2524.3, shelf_top=r1(H.SHELF_TOP))
chk("top bracket adds no height", top < gz and top < L.ZT, "highest point %.1f above the floor = %.1f above the top-stop can centre (concept: 56.6). It is %.1f below the rail top end (%.1f) and %.1f below the top of the gondola arm (%.1f; %.1f at the hard stop)"
    % (top, C.TOP_REL["top"], L.ZT - top, L.ZT, gz - top, gz, gz + H.OVER))

# 9 owner change (a): top pair has no lights
names_top = sorted(set(p["name"] for p in C.half("top")))
bad = [n for n in names_top if n in ("pylon", "crossarm", "sheave wheel", "lamp", "lamp backer", "strip", "axle", "light bar")]
chk("top pair has no pylon, light bar, sheave wheels or LEDs", not bad, "top bracket parts: %s" % ", ".join(names_top))

# 10 owner change (a): is the pick-up light seen by a person standing in front?
def seg(p, q, r=0.15):
    pts = []
    for c in (p, q):
        for dx, dy, dz in ((r, 0, 0), (-r, 0, 0), (0, r, 0), (0, -r, 0), (0, 0, r), (0, 0, -r)): pts.append((c[0] + dx, c[1] + dy, c[2] + dz))
    return Manifold.hull_points(pts)
zb, z0 = ST["pickup"]
gd = Manifold()
for m, _ in H.gondola(z0): gd += m
block = gd + H.can(z0) + ctx + U([p for p in C.station(zb) if p["name"] != "lamp"], ("print", "sensor", "hw", "axle"))
EYES = [(C.BX + 1000.0, y, 1600.0) for y in (-300.0, 0.0, 300.0)]
def facing(c, n, area, eye):
    v = np.array(eye) - np.array(c); v = v / np.linalg.norm(v); return max(0.0, float(np.dot(v, n))) * area
vis = {}
# concept light bar: box 60 x 12 x 10 under the crossarm at z 28 to 38, x BX +- 30. Top face is under the crossarm (covered); underside faces down.
vis["concept_light_bar"] = []
for eye in EYES:
    a = 0.0
    for sy in (1, -1):
        yc = sy * C.YC
        a += facing((C.BX + 30, yc, zb + 33), (1, 0, 0), 12 * 10, eye)                              # front end
        a += facing((C.BX, yc - sy * 6, zb + 33), (0, -sy, 0), 60 * 10, eye) + facing((C.BX, yc + sy * 6, zb + 33), (0, sy, 0), 60 * 10, eye)   # long sides
    vis["concept_light_bar"].append(r1(a))
# new lamp: 0.8 front wall, 14 x 57.8, faces the room. Sight lines from 15 points on each front face.
lz = (C.LAMP_Z[1] - C.LAMP_Z[0]); vis["front_lamp"] = []; vis["front_lamp_sight_lines_clear"] = []
for eye in EYES:
    a = 0.0; clear = 0; tot = 0
    for sy in (1, -1):
        a += facing((C.LAMP_X[1], sy * C.YC, zb + sum(C.LAMP_Z) / 2), (1, 0, 0), (C.Y1 - C.Y0) * lz, eye)
        for fy in (-0.35, 0.0, 0.35):
            for fz in (-0.4, -0.2, 0.0, 0.2, 0.4):
                p = (C.LAMP_X[1] + 0.3, sy * C.YC + fy * (C.Y1 - C.Y0), zb + sum(C.LAMP_Z) / 2 + fz * lz); tot += 1
                clear += (seg(p, eye) ^ block).volume() < 1e-6
    vis["front_lamp"].append(r1(a)); vis["front_lamp_sight_lines_clear"].append("%d of %d" % (clear, tot))
N["light_seen_from_the_front"] = dict(eye="1000 in front of the can centre, 1600 above the floor, at 300 left, centre, 300 right", pickup_can_centre=r1(zb),
                                      lit_area_facing_the_eye_mm2=vis, note="Area of the lit faces times the cosine to the eye, both brackets. Concept bar: its top is under the crossarm; what faces the room is the 12 x 10 end and a thin slice of the long sides.")
ok = min(vis["front_lamp"]) >= 1000 and all(s.split(" of ")[0] == s.split(" of ")[1] for s in vis["front_lamp_sight_lines_clear"])
chk("pick-up light is seen by a person standing in front", ok,
    "eye 1000 in front, 1600 high, pick-up at %.0f. Concept light bar under the crossarm: %s mm2 facing the eye (left, centre, right), top hidden by the crossarm. Lamp moved to the front face of the cabin: %s mm2 (%.1f to %.1f times the concept; pass level 1000), sight lines clear of gondola, can and bracket: %s"
    % (zb, vis["concept_light_bar"], vis["front_lamp"], min(x / y for x, y in zip(vis["front_lamp"], vis["concept_light_bar"])), max(x / y for x, y in zip(vis["front_lamp"], vis["concept_light_bar"])), vis["front_lamp_sight_lines_clear"]))

# 11 owner change (b): white wall over the LEDs 0.6 to 0.8
chk("white wall over the LEDs is 0.6 to 0.8", 0.6 <= C.LAMP_FRONT <= 0.8 and C.LED_GAP >= 5,
    "lamp front wall %.1f white PLA (4 layers of 0.2); LED top to the wall %.1f; side walls %.1f; 3 LEDs at %.1f pitch on a %.0f strip" % (C.LAMP_FRONT, C.LED_GAP, C.LAMP_WALL, C.LED_PITCH, C.STRIP_LEN))

# 12 stiffness, estimate
E, Gm = 2000.0, 750.0; a_o, a_i = 14.0, 9.0; I = (a_o ** 4 - a_i ** 4) / 12; t = (a_o - a_i) / 2; am = (a_o - t) ** 2; J = 4 * am ** 2 * t / (4 * (a_o - t))
Lx = C.BX - C.ARM_X[1]; Ly = C.Y0 - (C.RHW + C.PAD_T); F = 10.0
dz = F * Lx ** 3 / (3 * E * I) + F * Lx * Ly / (Gm * J) * Lx + F * Ly ** 3 / (3 * E * I)
N["knock_10N_down_at_the_cabin"] = dict(deflection=r1(dz), basis="EST: beam formulas, E 2000 MPa, hollow 14 x 14 arm; pad and screw flex not included")
M = F * (C.BX - C.SLOT_X); fs = M / abs(C.M5_Z[0] - C.M5_Z[1])
N["knock_10N_screw_friction_needed_each"] = dict(newton=r1(fs), basis="EST: in-plane moment over the %.0f screw spacing; an M5 clamps far more" % abs(C.M5_Z[0] - C.M5_Z[1]))

R["passed"] = sum(c["result"] == "PASS" for c in R["checks"]); R["failed"] = sum(c["result"] == "FAIL" for c in R["checks"])
json.dump(R, open(C.HERE + "/check_sensor_bracket.json", "w"), indent=1)
print("passed %d failed %d" % (R["passed"], R["failed"]))
