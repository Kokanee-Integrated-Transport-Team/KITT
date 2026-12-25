"""Checks for wall lift v2. Writes check_wall_lift_v2.json.   Run: py wl2_check.py
Reads ../gondola_cart_mount/cm_model.py for the cart, hanger and gondola solids (not edited)."""
import sys, os, json, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
sys.path.insert(0, HERE); sys.path.append(HERE + "/../gondola_cart_mount")
import wl2_model as W
import cm_model as M
from manifold3d import Manifold

OUT = []
def add(name, ok, detail, basis="computed"):
    OUT.append(dict(check=name, result=("PASS" if ok else "FAIL") if ok is not None else "INFO", detail=detail, basis=basis))
    print("%-5s %s: %s" % (OUT[-1]["result"], name, detail))


def to_rail(m, s_pc):
    """cart mount local frame (x from the hanger face, z from the gondola floor) to the rail frame, plate centre at s_pc"""
    return m.translate([W.X_HANGER_FACE, 0.0, s_pc - M.ZC])


def union(ms):
    u = Manifold()
    for m in ms: u += m
    return u


WH, SP, WHN = M.wheels(); NB, NBS = M.nut_block(); HD, SH = M.fixing_screws()
CART = dict(plate=M.plate_solid(), wheels=WH, spacers_nuts=SP + WHN + NBS, nut_block=NB, hanger=M.HANGER + HD, gondola=M.gondola_all(),
            catch_magnet=W.catch_magnet(0.0).translate([-W.X_HANGER_FACE, 0.0, M.ZC]))
SWT, LVT = W.switch(W.S_SW_TOP, True); SWB, LVB = W.switch(W.S_SW_BOT, False)
FIXED = dict(top_mount=W.TOP, bottom_mount=W.BOTTOM, motor_cover=W.COVER_M, rail=W.rail(), bearings=W.bearings(), collar=W.collar(), coupler=W.coupler(),
             motor=W.motor(), top_switch=SWT, bottom_switch=SWB, wall_brackets=W.wall_brackets(), cheek_screws=W.cheek_screws())
POS = {"top hard stop": W.S_PC_TOP + W.OVER, "top": W.S_PC_TOP, "pick-up": W.S_PC_PICK, "bottom hard stop": W.S_PC_PICK - W.OVER}

# ---- 1 chains
chain = [("pad", W.PAD), ("over-travel", W.OVER), ("plate", W.PLATE), ("travel", W.TRAVEL), ("over-travel", W.OVER), ("pad", W.PAD), ("stop posts on the bottom mount", W.POST_TOP)]
tot = sum(v for _, v in chain)
add("travel chain adds up to the 1500 rail", abs(tot - W.RAIL) < 1e-6, " + ".join("%s %.2f" % c for c in chain) + " = %.2f" % tot)
free_top = W.RAIL; free_bot = W.S_BOSS[1] + 2.0                       # the cart can use the channel from 2 above the tower to the rail top end
max_travel = (free_top - W.PAD - W.OVER) - (free_bot + W.PAD + W.OVER) - W.PLATE
max_travel_wheels = (free_top - W.PAD - W.OVER) - (free_bot + W.OVER) - W.PLATE
add("travel available with the standard plate and mini wheels", max_travel >= W.TRAVEL,
    "used %.0f. Largest possible with these end mounts and a 1500 screw: %.1f (stop posts cut down to 2 above the bearing tower at s %.0f; same pads and over-travel). "
    "With the bottom mount fully below the rail end (needs a screw about 1550 long): %.1f. v1 end blocks in the channel gave 1332.8" % (
        W.TRAVEL, max_travel, W.S_BOSS[1], W.RAIL - W.PLATE - 2 * (W.PAD + W.OVER)))

sc = [("above the rail top end: top mount %.0f, flange %.0f, shim %.0f, collar %.0f, proud 0.5" % (W.T_TOP, W.BRG[4], W.SHIM, W.COLLAR_H), W.S_SCREW_TOP - W.RAIL),
      ("inside the rail", W.RAIL - W.S_SCREW_BOT)]
add("screw length for the 1500 rail", abs(sum(v for _, v in sc) - W.SCREW_LEN) < 1e-6,
    "%s = %.1f; inside the rail %.1f; total %.1f. Screw bottom end %.1f above the rail bottom end, %.2f into the coupler; motor shaft %.2f into the coupler; %.1f between them. "
    "Any length 1495 to 1505 works (the coupler takes the difference). With the 14 x 7 collar the top end stands 1.5 proud" % (
        sc[0][0], sc[0][1], sc[1][1], W.SCREW_LEN, W.S_SCREW_BOT, W.INS, W.INS, W.SHAFT_GAP))

# ---- 2 overlap and gaps at the four positions
gaps = {}; hits = {}
for pn, spc in POS.items():
    for cn, cm in CART.items():
        mv = to_rail(cm, spc)
        for fn, fm in FIXED.items():
            if (cn, fn) in (("wheels", "rail"), ("spacers_nuts", "rail")): continue      # wheels run in the rail; the wheel screw ends touch the channel floor by 0.1 in the cart model (cart mount README, measure item 7)
            v = (mv ^ fm).volume()
            g = mv.min_gap(fm, 12.0)
            key = "%s to %s" % (cn, fn)
            if key not in gaps or g < gaps[key][0]: gaps[key] = (round(g, 2), pn)
            if v > 0.05: hits.setdefault(pn, []).append("%s into %s %.1f mm3" % (cn, fn, v))
tight = sorted(((v[0], k, v[1]) for k, v in gaps.items() if v[0] < 11.9))[:14]
add("cart, hanger and gondola: no overlap with the end mounts, switches, rail, bearings, coupler, motor, cover or wall brackets at top hard stop, top, pick-up and bottom hard stop",
    not hits, ("overlaps: %s. " % hits if hits else "largest overlap 0. ") + "Tightest gaps: " + "; ".join("%s %.2f (%s)" % (k, g, p) for g, k, p in tight))

# wheels stay in the channel and clear of the tower
w_top = POS["top hard stop"] + W.WHEEL_U + W.WHEEL_OD / 2; w_bot = POS["bottom hard stop"] - W.WHEEL_U - W.WHEEL_OD / 2
add("wheels stay inside the rail and clear of the bearing tower at both hard stops", w_top <= W.RAIL and w_bot >= W.S_BOSS[1] + 2,
    "top wheels reach s %.2f (rail end 1500, %.2f inside); bottom wheels reach s %.2f (tower top %.1f, %.2f clear); nut block bottom %.2f" % (
        w_top, W.RAIL - w_top, w_bot, W.S_BOSS[1], w_bot - W.S_BOSS[1], POS["bottom hard stop"] + W.NUT_U[0]))

# gondola comes off at the top and at the pick-up (lift 8, pull out 30)
bad = 0.0
for pn in ("top", "pick-up"):
    for dz, dx in ((4, 0), (8, 0), (8, 15), (8, 30)):
        g = to_rail(CART["gondola"], POS[pn]).translate([dx, 0, dz])
        for fn, fm in FIXED.items(): bad = max(bad, (g ^ fm).volume())
add("gondola still comes off with the cart on the rail (lift 8, pull out) at the top and at the pick-up", bad < 0.05, "largest overlap with any fixed part %.3f mm3" % bad)

# stops: symmetric about the screw, on the plate edge, behind the hanger
add("stop pads meet the plate edge only, both sides of the screw, behind the hanger", W.X_FRONT <= W.X_PF and W.STOP_Y[1] <= W.PLATE / 2,
    "pads x %.1f to %.1f (plate %.1f to %.1f, hanger back %.1f), y +/-%.0f to +/-%.0f (plate half width %.2f). Pad faces at s %.2f and %.2f = %.2f and %.2f above the floor in the models. "
    "The hanger tail (%.2f below the plate edge) and the gondola foot pass in front of the bottom posts" % (
        W.X_PB, W.X_FRONT, W.X_PB, W.X_PF, W.X_PF, W.STOP_Y[0], W.STOP_Y[1], W.PLATE / 2, W.S_PAD_TOP, W.S_PAD_BOT, W.Z_RAIL_BOT + W.S_PAD_TOP, W.Z_RAIL_BOT + W.S_PAD_BOT, W.TAIL_BELOW))

# switches: wiped by the plate side edge
add("switches are beside the plate path and are wiped by the plate side edge, so over-travel cannot crush them", W.SW_Y0 > W.PLATE / 2,
    "switch body lever face at y %.2f, plate side edge %.2f, gap %.2f (operating point about 1.5 from the body, EST). Body x %.1f to %.1f, inside the plate thickness. "
    "Top switch body s %.1f to %.1f, hinge end down; bottom switch body s %.1f to %.1f, hinge end up. Each slides +/-%.0f in slots: set the trip point %.0f past the working position by test. "
    "v1 pressed the switch head-on with the plate edge: a hinge lever has only about 1.2 of over-travel, so the plate would have reached the switch body before the pad" % (
        W.SW_Y0, W.PLATE / 2, W.SW_GAP, W.RAIL_D, W.RAIL_D + W.SW_T, W.S_SW_TOP[0], W.S_SW_TOP[1], W.S_SW_BOT[0], W.S_SW_BOT[1], W.SW_SLOT, W.BACKOFF), "computed; switch travel figures EST")

# sensor brackets (pads x 1 to 20, y 40 to 45, -46 to +7.5 about the can centre; can centre 2444.34 at the top, 1094.34 at the pick-up)
pad_top = (2444.34 - 46 - W.Z_RAIL_BOT, 2444.34 + 7.5 - W.Z_RAIL_BOT); pad_pick = (pad_top[0] - 1350, pad_top[1] - 1350)
add("end mounts clear the sensor bracket pads in the rear side slot", W.CHEEK_TOP[0] > pad_top[1] and True,
    "top bracket pad s %.1f to %.1f, x 1 to 20: top cheeks start at s %.0f (%.1f above); the switch ear is at x %.1f to %.1f. Pick-up bracket pad s %.1f to %.1f: bottom cheeks end at s %.0f; "
    "the long +y cheek (to s %.1f) is at x 22 to 40, 2 in front of the pad. A bracket that has to slide up more than 1.2 at the top meets the cheek" % (
        pad_top[0], pad_top[1], W.CHEEK_TOP[0], W.CHEEK_TOP[0] - pad_top[1], W.EAR_X[0], W.EAR_X[1], pad_pick[0], pad_pick[1], W.CHEEK_BOT[1], W.S_SW_BOT[1] + 6))

# ---- 3 screw calculations (design: lead 8; alternative: lead 4)
def clean(d): return {k: (round(v, 3) if isinstance(v, float) and math.isfinite(v) else (v if not isinstance(v, float) else "no back-drive")) for k, v in d.items()}
J = dict(screws={})
for L in (2, 4, 8, 10, 12, 14):
    J["screws"]["lead_%d" % L] = {("mu_%.2f" % mu): clean(W.screw(L, mu)) for mu in W.MU_RANGE}
ncr = W.critical_rpm(); ncr2 = W.critical_rpm(d=W.D2); n80 = 0.8 * ncr
add("whip: run speed is at most 80 percent of the critical speed", W.RPM <= n80,
    "longest free screw %.0f (nut at the top to the bottom bearing). Critical %.0f rpm on the root diameter %.1f, both ends simply held (EST; %.0f on the pitch diameter). Run %.0f rpm = %.0f percent. "
    "Limit 80 percent = %.0f rpm" % (W.SPAN_MAX, ncr, W.D3, ncr2, W.RPM, 100 * W.RPM / ncr, n80), "hand calculation, EST")
REC, ALT, I_RUN, I_HOME, I_HOLD = 8, 4, 0.5, 0.3, 0.15
r = W.screw(REC, 0.15, i_run=I_RUN); rl = W.screw(REC, 0.20, i_run=I_RUN); rh = W.screw(REC, 0.10, i_run=I_RUN)
add("lift torque margin, lead %d at %.2f A RMS" % (REC, I_RUN), min(r["margin"], rl["margin"]) >= 2.0,
    "moving mass %.2f kg with a full can (EST; brief 0.6). Torque to lift %.1f mN.m plus %.0f friction (EST) = %.1f; usable %.0f (half of the holding torque at that current, EST): margin %.1f (%.1f at mu 0.20). "
    "%.0f rpm = %.1f mm/s, %.0f s for %.0f. %.0f steps per mm at 1/16, %.0f steps per second" % (
        W.M_TOTAL, r["t_raise"], 1000 * W.T_FRICTION, r["t_run"], r["usable"], r["margin"], rl["margin"], W.RPM, r["speed"], r["time"], W.TRAVEL, r["steps_per_mm"], r["step_rate"]), "hand calculation, EST")
t_hold = 1000 * W.MOTOR_HOLD * I_HOLD * math.sqrt(2) / W.MOTOR_I
add("driver on, can aboard: hold current %.2f A RMS holds a full can" % I_HOLD, t_hold / rh["t_back"] >= 3,
    "lead 8 is not self-locking (lead angle %.2f deg; friction angle %.2f / %.2f / %.2f deg at mu 0.10 / 0.15 / 0.20, EST; self-locking would need mu %.2f). Back-drive torque with a full can %.2f mN.m at mu 0.10, %.2f at 0.15. "
    "Holding torque at %.2f A RMS %.0f mN.m: margin %.0f and %.0f before friction and detent are counted. Currents for lead 8: run %.2f A RMS, homing %.2f, hold %.2f (TMC2209 standstill 9 of 31 with the trimmer at 0.5 A, as the test script has it). "
    "Keep the driver on at the hold current whenever a can is aboard" % (
        r["lead_angle"], rh["friction_angle"], r["friction_angle"], rl["friction_angle"], r["mu_needed"], rh["t_back"], r["t_back"], I_HOLD, t_hold, t_hold / rh["t_back"], t_hold / r["t_back"], I_RUN, I_HOME, I_HOLD),
    "hand calculation, EST")
e = W.screw(REC, 0.15, mass=W.M_EMPTY); eh = W.screw(REC, 0.10, mass=W.M_EMPTY)
add("motor off, EMPTY gondola at the top, no magnet: holds on friction plus detent", eh["hold_margin_detent"] >= 2.0,
    "moving mass without the can %.2f kg (EST), weight %.2f N. Back-drive torque %.2f mN.m at mu 0.10, %.2f at 0.15. Against %.0f mN.m friction plus %.0f mN.m detent (both EST): margin %.1f and %.1f. On friction alone: %.1f and %.1f. "
    "With a full can and the motor off (not the parked case): %.1f and %.1f with detent, %.1f and %.1f on friction alone" % (
        W.M_EMPTY, W.M_EMPTY * W.G, eh["t_back"], e["t_back"], 1000 * W.T_FRICTION, 1000 * W.MOTOR_DETENT, eh["hold_margin_detent"], e["hold_margin_detent"], eh["hold_margin_friction_only"], e["hold_margin_friction_only"],
        rh["hold_margin_detent"], r["hold_margin_detent"], rh["hold_margin_friction_only"], r["hold_margin_friction_only"]), "hand calculation, EST friction and detent")
# magnet catch
w_empty = W.M_EMPTY * W.G; w_full = W.M_TOTAL * W.G
f_lo, f_hi = W.MAG_SHARE * W.MAG_PULL[0], W.MAG_SHARE * W.MAG_PULL[1]
hm = W.screw(REC, 0.15, i_run=I_HOME)
mag_gaps = {}
for pn, spc in POS.items():
    mg = W.catch_magnet(spc); scr, nut = W.catch_screw(spc)
    mag_gaps[pn] = dict(magnet_to_top_mount=round(mg.min_gap(W.TOP, 12.0), 2), magnet_into_top_mount=round((mg ^ W.TOP).volume(), 3), screw_into_top_mount=round((scr ^ W.TOP).volume(), 3),
                        screw_lift=round(max(0.0, spc + W.PLATE / 2 - W.HANGER_TOP_BELOW + W.MAG_T - W.S_HEAD_REST), 2),
                        head_top=round(max(W.S_HEAD_REST, spc + W.PLATE / 2 - W.HANGER_TOP_BELOW + W.MAG_T) + W.CATCH_HEAD[1], 2))
gond_nose = min(to_rail(CART["gondola"], spc).min_gap(W.TOP, 12.0) for spc in (POS["top hard stop"], POS["top"], POS["top"] - 40))
ok_geo = all(v["magnet_into_top_mount"] < 0.01 and v["screw_into_top_mount"] < 0.01 for v in mag_gaps.values()) and mag_gaps["top hard stop"]["head_top"] <= W.RAIL + W.CATCH_CBORE[1]
add("magnet catch: holds the empty gondola by itself, and the motor pulls free at the homing current", f_lo >= 1.5 * w_empty and hm["stall_N"] >= 3 * W.MAG_PULL[1] and ok_geo,
    "8 x 3 neodymium disc glued on the top face of the hanger (left ear, x %.1f, y %.0f), facing the head of a loose M4 x 20 socket cap screw that hangs through a nose on the top mount (nyloc nut on top). "
    "Rated pull of an 8 x 3 disc on thick steel %.0f to %.0f N (N35 to N42, seller figures, EST); on the 7 x 4 screw head taken as %.0f percent: %.1f to %.1f N (EST, measure with a kitchen scale). "
    "Empty gondola weighs %.2f N: margin %.1f to %.1f with no help from the screw or the motor. Full can %.2f N: the magnet takes %.0f to %.0f percent of it. "
    "Pull free: thrust at the %.2f A homing current %.0f N (EST), %.1f times the full rated pull; the weight also helps on the way down. "
    "Geometry: at the top position the magnet top is at s %.1f and lifts the screw %.1f; at the switch trip point %.1f; at the hard stop %.1f, head top s %.1f inside the %.1f deep counterbore (to s %.1f). "
    "Magnet to the top mount at the hard stop %.2f. Nose front x %.1f, gondola back wall 55.1: gap %.2f. The screw is loose, so the catch cannot stop the plate reaching the pads. It is clear of the wheels, nut block, switch (other side) and pads" % (
        W.CATCH_X, W.CATCH_Y, W.MAG_PULL[0], W.MAG_PULL[1], 100 * W.MAG_SHARE, f_lo, f_hi, w_empty, f_lo / w_empty, f_hi / w_empty, w_full, 100 * f_lo / w_full, 100 * f_hi / w_full,
        I_HOME, hm["stall_N"], hm["stall_N"] / W.MAG_PULL[1], W.S_MAG_TOP_AT_TOP, mag_gaps["top"]["screw_lift"], mag_gaps["top"]["screw_lift"] + W.BACKOFF, mag_gaps["top hard stop"]["screw_lift"],
        mag_gaps["top hard stop"]["head_top"], W.CATCH_CBORE[1], W.RAIL + W.CATCH_CBORE[1], mag_gaps["top hard stop"]["magnet_to_top_mount"], W.NOSE[1], gond_nose), "computed geometry; magnet force EST")
CATCH = dict(magnet="8 x 3 neodymium disc, N35 or stronger", target="M4 x 20 socket cap screw, head down, loose in a 4.6 hole, M4 nyloc nut and washer on top", axis_x=W.CATCH_X, axis_y=W.CATCH_Y,
             rated_pull_N=W.MAG_PULL, share_on_screw_head_EST=W.MAG_SHARE, force_N=[round(f_lo, 1), round(f_hi, 1)], empty_mass_kg=round(W.M_EMPTY, 3), empty_weight_N=round(w_empty, 2),
             margin_on_empty_weight=[round(f_lo / w_empty, 2), round(f_hi / w_empty, 2)], homing_thrust_N=round(hm["stall_N"], 1), positions=mag_gaps, gondola_to_nose=round(gond_nose, 2),
             needs="magnet glued on the hanger top face (no change to the hanger print; a 0.5 deep locating recess in gondola_cart_mount would help)")
# power loss with a full can part way down
Jrot = W.MOTOR_ROTOR_J if hasattr(W, "MOTOR_ROTOR_J") else 82e-7
Jscrew = W.RHO_STEEL * 1.5 * math.pi * (W.D2 / 1000) ** 4 / 32; Jtot = Jrot + Jscrew + 1e-6 + W.M_TOTAL * (REC / 1000 / (2 * math.pi)) ** 2
net = (rh["t_back"] - 1000 * W.T_FRICTION) / 1000                      # worst case: mu 0.10, no detent at all, 5 mN.m friction
om = math.sqrt(2 * net / Jtot * (W.TRAVEL / REC * 2 * math.pi)) if net > 0 else 0.0
v_bound = om * REC / (2 * math.pi)
def land(v):
    w_ = v / (REC / (2 * math.pi)); E = 0.5 * Jtot * w_ ** 2; return E, 2 * E / 0.001              # energy J; force N if stopped in 1 mm of pad and structure (EST)
E30, F30 = land(30.0); E100, F100 = land(100.0); Eb, Fb = land(v_bound)
PLOSS = dict(expected="does not move: back-drive %.1f to %.1f mN.m against %.0f friction plus detent (EST), margin %.1f to %.1f" % (r["t_back"], rh["t_back"], 1000 * (W.T_FRICTION + W.MOTOR_DETENT), rh["hold_margin_detent"], r["hold_margin_detent"]),
             inertia_kg_m2=Jtot, bound_no_detent_no_braking=dict(net_torque_mNm=round(1000 * net, 2), speed_mm_s=round(v_bound), rpm=round(om * 60 / (2 * math.pi)), energy_J=round(Eb, 2), force_N=round(Fb)),
             landing_at_30_mm_s=dict(energy_J=round(E30, 4), force_N=round(F30)), landing_at_100_mm_s=dict(energy_J=round(E100, 3), force_N=round(F100)))
add("power loss part way down with a full can", None,
    "expected: it stops and stays (back-drive %.1f to %.1f mN.m against about %.0f mN.m friction plus detent, EST, margin %.1f to %.1f). If the detent is much lower than assumed it creeps down. "
    "Nearly all the energy is in the spinning rotor and screw (inertia %.1e kg.m2), not in the falling mass. Landing on the pads at 30 mm/s (normal speed): %.1f mJ, about %.0f N if stopped in 1 mm (EST): less than a motor stall. "
    "At 100 mm/s: %.0f mJ, about %.0f N: about the same as a stall at run current, acceptable for the pads, posts and cart. "
    "Upper bound with no detent, mu 0.10, no electrical braking, falling the whole 1350: %.0f mm/s (%.0f rpm, far above the whip speed), %.1f J, over 1 kN on the pads: NOT acceptable for the nut, the posts or the cart. "
    "That bound is not expected (the unpowered driver also brakes the motor through its diodes; not calculated), but it is why the drop test with the supply pulled is needed before a full can is trusted to the lift with the power off" % (
        r["t_back"], rh["t_back"], 1000 * (W.T_FRICTION + W.MOTOR_DETENT), rh["hold_margin_detent"], r["hold_margin_detent"], Jtot, 1000 * E30, F30, 1000 * E100, F100, v_bound, om * 60 / (2 * math.pi), Eb), "hand calculation, EST")
# faster than 45 s
FASTER = {}
for L in (8, 10, 12, 14):
    q = W.screw(L, 0.15); ql = W.screw(L, 0.10); qe = W.screw(L, 0.10, mass=W.M_EMPTY)
    FASTER["lead_%d" % L] = dict(lead_angle=round(q["lead_angle"], 1), time_at_225_rpm_s=round(W.TRAVEL / (L * W.RPM / 60), 1), time_at_80_percent_s=round(W.TRAVEL / (L * n80 / 60), 1),
                                 speed_at_80_percent_mm_s=round(L * n80 / 60, 1), torque_margin_0p5A=round(min(q["margin"], W.screw(L, 0.20)["margin"]), 1), back_drive_full_mNm=[round(ql["t_back"], 1), round(q["t_back"], 1)],
                                 hold_full_can_detent=[round(ql["hold_margin_detent"], 1), round(q["hold_margin_detent"], 1)], hold_empty_detent=round(qe["hold_margin_detent"], 1),
                                 hold_empty_friction_only=round(qe["hold_margin_friction_only"], 1), stall_N_0p5A=round(q["stall_N"]), steps_per_mm=q["steps_per_mm"])
add("can it go faster than 45 s", None,
    "the limit is whip, not torque. 80 percent of the critical speed is %.0f rpm. " % n80 + " ".join(
        "Lead %s: %.1f s at 225 rpm, %.1f s at %.0f rpm (%.1f mm/s); torque margin %.1f at 0.5 A; full can held with the motor off by detent with margin %.1f to %.1f; empty %.1f (friction alone %.1f)." % (
            k.split("_")[1], v["time_at_225_rpm_s"], v["time_at_80_percent_s"], n80, v["speed_at_80_percent_mm_s"], v["torque_margin_0p5A"], v["hold_full_can_detent"][0], v["hold_full_can_detent"][1],
            v["hold_empty_detent"], v["hold_empty_friction_only"]) for k, v in FASTER.items())
    + " Leads 10, 12 and 14 assume 2 mm pitch (not stated on the DIYCNC page). Ramps add about 1.5 s to every time", "hand calculation, EST")
a4 = W.screw(ALT, 0.15, i_run=0.35); a4h = W.screw(ALT, 0.10, i_run=0.35)
add("alternative lead %d" % ALT, None,
    "lead angle %.2f deg. Full can with the motor off: back-drive %.2f mN.m at mu 0.10, %.2f at 0.15; margin on friction alone %.1f and %.1f. %.1f mm/s, %.0f s. Torque margin %.1f at 0.35 A RMS. Needs the 4 mm nut block. "
    "Lead 2: self-locking, 180 s" % (a4["lead_angle"], a4h["t_back"], a4["t_back"], a4h["hold_margin_friction_only"], a4["hold_margin_friction_only"], a4["speed"], a4["time"], a4["margin"]), "hand calculation, EST")
arm = (W.X_PB + W.X_FRONT) / 2 - W.X_AXIS
add("stall on a stop: force and moment on the cart, lead %d" % REC, r["stall_N"] * arm / 1000 <= 0.5 * 5.338,
    "stall force %.0f N at %.2f A RMS run current, %.0f N at %.2f A homing current (EST; about 306 N at the full 2 A, so the current limit matters). The pads are %.1f in front of the screw axis: "
    "pitch moment on the cart %.2f N.m at run current, %.2f at homing current, against the seller's 5.338 static figure (axis not stated). "
    "The screw hangs on the top collar and is pulled in a stall at either end (the coupler catches under the bottom bearing after %.1f of lift), so it does not buckle; its Euler load is only %.0f N. "
    "Top stall: collar and pads are on the same printed part. Bottom stall: bottom bearing and posts are on the same printed part" % (
        r["stall_N"], I_RUN, hm["stall_N"], I_HOME, arm, r["stall_N"] * arm / 1000, hm["stall_N"] * arm / 1000, W.LIFT_GAP, W.euler_N()), "hand calculation, EST")
dT = 10.0; grow = (23e-6 - 17e-6) * 1500 * dT
add("screw free to grow at the bottom", W.LIFT_GAP >= grow, "aluminium rail grows %.2f more than the stainless screw per %.0f K over 1500; the gap under the bottom bearing is %.1f" % (grow, dT, W.LIFT_GAP), "hand calculation")

# ---- 4 motor, heights, wall
add("motor clears the wall", W.X_AXIS - W.MOTOR_SQ / 2 > 5, "%.2f behind the motor; motor front %.2f from the wall, cover front %.1f (hanger face %.1f, gondola front about 139)" % (
    W.X_AXIS - W.MOTOR_SQ / 2, W.X_AXIS + W.MOTOR_SQ / 2, W.COVER["x1"], W.X_HANGER_FACE))
zt = W.Z_RAIL_BOT + W.S_SCREW_TOP; zb = W.Z_RAIL_BOT + W.COVER["s0"]
add("highest and lowest point (models: rail 973 to 2473, track 2400)", None,
    "screw top end %.1f above the floor = %.1f above the track rail top (v1: 2483). The gondola arm reaches 2521.2 at the top hard stop, so the gondola is still the highest thing. "
    "Motor %.1f to %.1f; cover bottom %.1f (v1 motor bottom 880.5). Pick-up: gondola floor 1061, can centre 1094" % (zt, zt - W.Z_TRACK, W.Z_RAIL_BOT + W.S_MOTOR_BOT, W.Z_RAIL_BOT + W.S_MOTOR_FACE, zb))
ct = W.S_COLLAR0 + W.COLLAR_H + 2.0; mt_face = ct + W.COUPLER_L - W.INS + W.SHAFT_GAP + W.INS - W.COUPLER_L + W.COUPLER_L - W.INS + W.MOTOR_SHAFT - (W.COUPLER_L - W.INS)
mt_face = (ct + W.INS) + W.SHAFT_GAP + W.MOTOR_SHAFT          # screw top end is INS into the coupler; shaft tip SHAFT_GAP above it; motor face one shaft length higher
add("motor on top instead (not chosen)", None,
    "the top mount gets a cage about %.0f high and a motor plate above the collar; the bottom mount keeps the tower, posts and switch and loses the motor base and cover. "
    "Motor face %.0f and motor top %.0f above the rail top end = %.0f above the floor in the models, %.0f above the track rail top (ceiling not known; the gondola reaches 2521). "
    "A 1500 screw still reaches: its bottom end moves up to s %.0f and the bottom bearing tower grows by about %.0f, still below the wheels. Motor lead about 1.5 m shorter. Holding is the same" % (
        mt_face - W.S_TOP_FACE, mt_face - W.RAIL, mt_face + W.MOTOR_L - W.RAIL, W.Z_RAIL_BOT + mt_face + W.MOTOR_L, W.Z_RAIL_BOT + mt_face + W.MOTOR_L - W.Z_TRACK,
        ct + W.INS - W.SCREW_LEN, ct + W.INS - W.SCREW_LEN - W.S_SCREW_BOT), "estimate from this layout")

# ---- 5 printed parts
import numpy as np
parts = []
for k, (name, m, _, how) in W.PRINT.items():
    p = W.print_pose(k); b = p.bounding_box(); ext = [round(b[3] - b[0], 1), round(b[4] - b[1], 1), round(b[5] - b[2], 1)]
    parts.append(dict(part=k, name=name, how=how, size=ext, cm3=round(p.volume() / 1000, 1), solid_grams=round(p.volume() / 1000 * W.RHO_ASA, 1), pieces=len(p.decompose()), status=str(p.status())))
add("printed parts: one solid each, fit the X1 bed (250 used)", all(p["pieces"] == 1 and max(p["size"]) <= 250 and p["status"].endswith("NoError") for p in parts),
    "; ".join("%s %s, %.1f cm3" % (p["part"], " x ".join("%.1f" % v for v in p["size"]), p["cm3"]) for p in parts))
ov = {}
for a_, b_ in (("top_mount", "rail"), ("bottom_mount", "rail"), ("bottom_mount", "coupler"), ("bottom_mount", "motor"), ("bottom_mount", "bearings"), ("top_mount", "bearings"), ("top_mount", "collar"),
               ("motor_cover", "motor"), ("motor_cover", "bottom_mount"), ("top_mount", "top_switch"), ("bottom_mount", "bottom_switch"), ("top_mount", "cheek_screws"), ("bottom_mount", "cheek_screws")):
    v = (FIXED[a_] ^ FIXED[b_]).volume(); ov["%s / %s" % (a_, b_)] = round(v, 2)
scr = W.lead_screw()
ov["screw / top_mount"] = round((scr ^ W.TOP).volume(), 2); ov["screw / bottom_mount"] = round((scr ^ W.BOTTOM).volume(), 2)
okv = all(v < 0.6 for k, v in ov.items() if "bearings" not in k)
add("fixed parts do not overlap each other", okv, "overlap volumes mm3 (bearings sit in bores 0.16 larger, expected 0): " + "; ".join("%s %.2f" % kv for kv in ov.items()))

J.update(note="Wall lift v2. Nothing printed, built or tested. Bought part sizes are from seller pages or standard drawings, not measured. Friction, detent, current and mass figures are estimates.",
         units="mm, N, mN.m, rpm", checks=OUT, passed=sum(c["result"] == "PASS" for c in OUT), failed=sum(c["result"] == "FAIL" for c in OUT), reported=sum(c["result"] == "INFO" for c in OUT),
         tight_gaps=[dict(pair=k, gap=g, position=p) for g, k, p in tight], print_parts=parts,
         numbers=dict(rail=W.RAIL, travel=W.TRAVEL, max_travel_this_layout=round(max_travel, 2), max_travel_mount_below_rail=round(W.RAIL - W.PLATE - 2 * (W.PAD + W.OVER), 2),
                      plate_top_edge_top=W.S_TOP_EDGE, plate_bottom_edge_pickup=W.S_BOT_EDGE_PICK, top_pad_face=W.S_PAD_TOP, bottom_pad_face=W.S_PAD_BOT,
                      screw_length=W.SCREW_LEN, screw_top=W.S_SCREW_TOP, screw_bottom=W.S_SCREW_BOT, coupler=W.S_COUPLER, motor_face=W.S_MOTOR_FACE, motor_bottom=W.S_MOTOR_BOT,
                      critical_rpm_root=round(ncr), critical_rpm_pitch_dia=round(ncr2), run_rpm=W.RPM, free_span=W.SPAN_MAX, euler_N=round(W.euler_N(), 1), moving_mass=W.M_MOVING, moving_mass_total=round(W.M_TOTAL, 3),
                      wall_chain=dict(beam=W.RAIL_D, standoff_EST=W.STANDOFF, plate=W.PLATE_T, hanger=W.HANGER_T, hanger_face=W.X_HANGER_FACE),
                      height_above_floor_of_s0=W.Z_RAIL_BOT),
         test_script_values=dict(lead_8=dict(LEAD_MM=8, steps_per_mm=400, run_mm_s=30, step_rate=12000, homing_mm_s=10, slow_mm_s=8, start_mm_s=2, speed_limit_mm_s=34, travel=1350, soft_limits=[0, 1351],
                                             top_switch_trip=-3, bottom_switch_trip=1353, pads=[-6, 1356], time_limit_down_s=62, time_limit_up_s=64, time_limit_homing_s=160.7, ramp_mm_s2=40,
                                             run_current_A=0.5, homing_current_A=0.3, hold_current_A=0.15, note="all as the script has them now"),
                                 lead_4_alternative=dict(LEAD_MM=4, steps_per_mm=800, run_mm_s=15, step_rate=12000, homing_mm_s=5, slow_mm_s=4, start_mm_s=1, speed_limit_mm_s=17,
                                             time_limit_down_s=116, time_limit_up_s=118, time_limit_homing_s=311.4, ramp_mm_s2=20, run_current_A=0.35, homing_current_A=0.25)),
         catch=CATCH, faster=FASTER, power_loss=PLOSS)
json.dump(J, open(HERE + "/check_wall_lift_v2.json", "w"), indent=1)
print("passed %d failed %d reported %d" % (J["passed"], J["failed"], J["reported"]))
