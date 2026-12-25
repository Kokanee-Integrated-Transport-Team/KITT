"""Existing sensor brackets checked against wall lift v2 and the current cart mount (gondola, hanger with magnet bosses).
Run: py -B check_vs_wall_lift_v2.py    Writes check_vs_wall_lift_v2.json in this folder. Reads the other folders only.
All solids are put in the lift rail frame: x from the wall, y along the track, s up from the rail bottom end (floor height = 973 + s)."""
import sys, json
sys.dont_write_bytecode = True
import cb_model as C                                   # brackets
HERE = C.HERE
sys.path += [HERE + "/../wall_lift_v2", HERE + "/../gondola_cart_mount"]
import wl2_model as W
import cm_model as M
from manifold3d import Manifold
box, rod_y, rod_x = W.box, W.rod_y, W.rod_x
R = dict(note="Computed on the model solids. Nothing printed or tested. mm.", checks=[], numbers={}); N = R["numbers"]
def chk(name, ok, detail):
    R["checks"].append(dict(check=name, result="PASS" if ok else "FAIL", detail=detail)); print(("PASS  " if ok else "FAIL  ") + name + ": " + detail)
r2 = lambda v: round(float(v), 2)
def union(ms):
    u = Manifold()
    for m in ms: u += m
    return u
def to_rail(m, s_pc): return m.translate([W.X_HANGER_FACE, 0, s_pc - M.ZC])
def plan(m, s0=-100, s1=1700): return m.project().extrude(s1 - s0).translate([0, 0, s0])

# ---- stops: the lift v2 can centre against the bracket beam height
G = M.G; can = G.can_at(); cb = can.bounding_box()
STOP = dict(top=(W.S_PC_TOP, C.ZB_TOP - W.Z_RAIL_BOT), pick=(W.S_PC_PICK, C.ZB_BOT - W.Z_RAIL_BOT))
BR = {}
for k, (spc, sb) in STOP.items():
    parts = {}
    for p in C.station(C.ZB_TOP if k == "top" else C.ZB_BOT, kind=k):
        if p["grp"] == "beam": continue
        parts[p["name"]] = parts.get(p["name"], Manifold()) + p["m"].translate([0, 0, -W.Z_RAIL_BOT])
    BR[k] = parts
ALL = {k: union(v.values()) for k, v in BR.items()}

# ---- fixed parts of lift v2
SWT, LVT = W.switch(W.S_SW_TOP, True); SWB, LVB = W.switch(W.S_SW_BOT, False)
sl = Manifold()                                        # switches anywhere in their 3 mm slots
for d in (-3, 0, 3): sl += (SWT + LVT + SWB + LVB).translate([0, 0, d])
cs1, cn1 = W.catch_screw(None); cs2, cn2 = W.catch_screw(W.S_PC_TOP + W.OVER)
FIX = dict(top_mount_with_catch_nose=W.TOP, bottom_mount=W.BOTTOM, motor_cover=W.COVER_M, motor=W.motor(), switches_and_levers=sl, stop_pads=W.pads(), catch_screw=cs1 + cn1 + cs2 + cn2,
           wall_brackets=W.wall_brackets(), end_mount_screw_heads=W.cheek_screws(), collar_bearings_coupler=W.collar() + W.bearings() + W.coupler())
for k in BR:
    d = {}; ov = 0.0
    for fn, fm in FIX.items():
        ov = max(ov, (ALL[k] ^ fm).volume()); g = ALL[k].min_gap(fm, 100); d[fn] = r2(g) if g < 99.9 else "over 100"
    N["gap_fixed_" + k] = d
    chk("%s brackets: no overlap with any fixed part of lift v2" % k, ov < 1e-3, "largest overlap %.3f mm3. Gaps: %s" % (ov, ", ".join("%s %s" % (a, b) for a, b in d.items())))
    chk("%s brackets: pad sits on the rail side face" % k, (ALL[k] ^ W.rail()).volume() < 1e-3, "overlap with the rail %.3f mm3" % (ALL[k] ^ W.rail()).volume())
    s_pads = [STOP[k][1] + v for v in C.PAD_Z]; N["pad_" + k] = [r2(v) for v in s_pads]
r_up = W.CHEEK_TOP[0] - N["pad_top"][1]; r_dn = N["pad_pick"][0] - W.CHEEK_BOT[1]
N["slide_room"] = dict(top_pair_up=r2(r_up), top_pair_down_to_wall_bracket=r2(N["pad_top"][0] - (W.BRKT_S[3] + 8.5)), pick_pair_up_to_wall_bracket=r2(W.BRKT_S[0] - 8.5 - N["pad_pick"][1]), pick_pair_down=r2(r_dn))

# ---- moving parts: plan sweep over the whole rail, and the solids at the four positions
WH, SP, WHN = M.wheels(); NB, NBS = M.nut_block(); HD, SH = M.fixing_screws()
CART = dict(plate=M.plate_solid(), wheels_and_nut_block=WH + SP + WHN + NB + NBS, hanger_with_magnet_bosses=M.HANGER + HD + M.magnet(-1), gondola=M.gondola_all(), can=can)
for k in BR:
    d = {}; per = {}
    for cn, cm in CART.items():
        sw = plan(to_rail(cm, 0.0)); d[cn] = r2(ALL[k].min_gap(sw, 100))
        for pn, pm in BR[k].items(): per[pn] = min(per.get(pn, 999.0), r2(pm.min_gap(sw, 100)))
    N["gap_sweep_" + k] = d; N["gap_sweep_by_part_" + k] = per
    chk("%s brackets clear the cart plate, hanger, gondola and can over the full travel and both hard stops (rule 3.0)" % k, min(d.values()) >= C.CLEAR, "plan outline swept along the whole rail. By moving part: %s. By bracket part: %s" % (d, per))

# ---- beam and can at each stop
gond = M.gondola_all(); cx, cz = (cb[0] + cb[3]) / 2 + W.X_HANGER_FACE, (cb[2] + cb[5]) / 2
for k, (spc, sb) in STOP.items():
    sc = spc - M.ZC + cz; g = to_rail(gond, spc)
    # how far the stop height can be off before the beam (3 wide) touches the gondola or misses the can
    def clear(dz, dx=0.0, wide=1.5): return (rod_y(wide, C.BX + dx, sb + dz, -C.LED_TIP, C.LED_TIP) ^ g).volume() < 1e-4
    def lim(axis):
        out = []
        for sgn in (1, -1):
            v = 0.0
            while v < 40 and clear(*( (sgn * (v + 0.25), 0.0) if axis == "z" else (0.0, sgn * (v + 0.25)))): v += 0.25
            out.append(v)
        return out
    z, x = lim("z"), lim("x"); hit = (rod_y(0.05, C.BX, sb, -C.LED_TIP, C.LED_TIP) ^ to_rail(can, spc)).bounding_box()
    N["beam_" + k] = dict(beam_x=r2(C.BX), can_x=r2(cx), beam_s=r2(sb), can_s=r2(sc), beam_above_floor=r2(sb + W.Z_RAIL_BOT), length_inside_can=r2(hit[4] - hit[1]),
                          empty_gondola_clear_beam_may_be_high_low=z, beam_may_be_out_in=x, can_radius=r2(G.R), nearest_gondola_part=r2(rod_y(0.05, C.BX, sb, -C.LED_TIP, C.LED_TIP).min_gap(g, 60)))
    chk("%s beam: on the can axis, clear with an empty gondola" % k, abs(cx - C.BX) < 1 and abs(sc - sb) < 1 and clear(0) and hit[4] - hit[1] > 120,
        "beam x %.2f, can axis x %.2f; beam s %.2f, can axis s %.2f; %.0f of beam inside the can. With an empty gondola a 3 wide beam stays clear with the bracket %.2f high, %.2f low, %.2f out, %.2f in" % (C.BX, cx, sb, sc, hit[4] - hit[1], z[0], z[1], x[0], x[1]))

# ---- tool access: hex keys along the track (y) onto the end mount and sensor bracket screws; M2 switch screws along x
def keypath(m, s, x, dia=8.0): return min(rod_y(dia / 2, x, s, y0, y1).min_gap(m, 60) for y0, y1 in ((49, 260), (-260, -49)))
acc = dict(top_mount_screws=min(keypath(ALL["top"], W.RAIL - 10, x) for x in W.SLOT_X), bottom_mount_screws=min(keypath(ALL["pick"], 11.0, x) for x in W.SLOT_X))
fixed_all = union(FIX.values())
for k, (spc, sb) in STOP.items():
    acc["%s_bracket_screws" % k] = min(rod_y(4.0, C.SLOT_X, sb + z, y0, y1).min_gap(fixed_all, 60) for z in C.M5_Z for y0, y1 in ((49, 260), (-260, -49)))
ys = W.SW_Y0 + W.SW_H - W.SW_HOLE[1]
for k, sb_ in (("top", W.S_SW_TOP), ("pick", W.S_SW_BOT)):
    acc["%s_switch_nuts_from_behind" % k] = min(rod_x(3.5, ys, sum(sb_) / 2 + d, 0.5, 37.3).min_gap(ALL[k], 60) for d in (-4.75, 4.75))
N["access_gap"] = {a: r2(b) for a, b in acc.items()}
chk("tool access: end mount screws and sensor bracket screws can be reached with everything fitted", min(v for a, v in acc.items() if a.endswith("screws")) > 0.5, "gap from an 8 wide straight hex key path to the nearest part: %s. The switch nut figures are for a 7 wide driver from the wall side; 0 means fit the switch before the sensor bracket" % N["access_gap"])

# ---- sensor lead run for the top switch: from below the switch, down the front part of the rail side face, past the pad
lead = box(23.0, 27.0, 40.0, 42.0, N["pad_top"][0] - 20, W.S_SW_TOP[0] - 7)
N["top_switch_lead_past_pad"] = dict(gap_to_bracket=r2(lead.min_gap(ALL["top"], 60)), gap_to_sweep=r2(min(lead.min_gap(plan(to_rail(m, 0.0)), 60) for m in CART.values())))
chk("top switch lead has a way past the top bracket pad", (lead ^ (ALL["top"] + W.TOP)).volume() < 1e-3, "4 x 2 lead flat on the rail side face at x 23 to 27: %s. The 1.2 slit between the pad and the cheek is too small for a wire, so the lead enters the rear slot below the pad" % N["top_switch_lead_past_pad"])
R["passed"] = sum(c["result"] == "PASS" for c in R["checks"]); R["failed"] = sum(c["result"] == "FAIL" for c in R["checks"])
print(json.dumps(N, indent=0)); json.dump(R, open(HERE + "/check_vs_wall_lift_v2.json", "w"), indent=1); print(R["passed"], R["failed"])
