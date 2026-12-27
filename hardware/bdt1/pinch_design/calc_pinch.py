"""Pinch hazard study for the train lifter, layout P3. Calculations only; writes check_pinch.json.

py -B calc_pinch.py

Reads (does not change) ../pusher_test_p3/check_result_p3.json and lifter_model_p3.py.
Nothing is built or measured. EST marks a value that was assumed here, not taken from the P3 model.
Forces in N, lengths in mm, torque in N.m.
"""
import sys, os, json, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
P3 = os.path.join(os.path.dirname(HERE), "pusher_test_p3")
sys.path.insert(0, P3)
import numpy as np
import lifter_model_p3 as M

NUM = json.load(open(os.path.join(P3, "check_result_p3.json")))["numbers"]
G = 9.81

# ---------------- values taken from the P3 model ----------------
RP = 10.5                                   # pinion pitch radius, 14 teeth, module 1.5
F_FULL = NUM["force_at_holding_torque_N"]   # 56.2 N at the pinion, 0.59 N.m (P3 estimate)
F_APPR, F_LIFT = NUM["jam_approach_N"], NUM["jam_lift_N"]      # 12 and 48 N stall settings
M_RP, M_WP, M_CARR = (NUM["mass_g"][k] / 1000 for k in ("room_plate", "wall_plate", "carriage_with_pins_and_bushings"))
MU_BALL = 0.01
K_PLATE = 1.0 / NUM["stiffness"]["total"]   # N per mm at the wall plate
V_CLOSE, V_OPEN, V_SLOW = 20.0, 40.0, 10.0
STEPS_PER_MM = NUM["steps_per_mm"]
IN_ON, STROKE, T_TOUCH = 8.5, M.STROKE, M.T_TOUCH
TIP_GAP_HOME = NUM["home_room_tip"] - NUM["home_wall_tip"]     # 65.5 between the plate tips at HOME
TRO = M.roll_over()[0]

# ---------------- values assumed in this study (all EST) ----------------
DETENT = dict(low=0.015, nominal=0.020, high=0.025)   # N.m, NEMA 17 detent torque, typical range. Nominal is the P3 value
SEAL = dict(low=0.10, nominal=0.30, high=0.50)        # N drag of one LM8LUU bushing with seals, EST, no data sheet
MESH_EFF = dict(low=0.95, nominal=0.90, high=0.85)    # one printed rack and pinion mesh, EST
MU_LAND = dict(low=0.2, nominal=0.3, high=0.5)        # plate on its stand
LINK_N = 12.0                                         # chosen release force of each magnetic link, set by scale on the bench
LINK_TOL = 0.30                                       # EST spread of a magnet joint before it is set by test
LINK_SLIDE = 0.20                                     # N EST, rack bar sliding in the carriage channel after release
SWITCH_DIFF = 1.0                                     # mm of link opening before the lever switch changes, EST
POLL_STEPS = 16                                       # the script reads its inputs every 16 steps
FILTER_MS = 4.7e3 * 100e-9 * 1000 * 2.2               # Rev H input: 4.7 k and 100 nF, about 2.2 time constants to the threshold
FINGER_W, CONTACT_BAND = 12.0, 2.5                    # mm: probe width; width of the contact band on a 1.5 radius edge, EST
IRUN_OPEN_N = 6.0                                     # proposed stall setting for opening and recovery (IRUN 3 of 31)
HB_TIMEOUT_MS, WDT_MS = 1000, 2000

checks, numbers = [], {}


def C(name, ok, detail, est=True):
    checks.append(dict(name=name, ok=bool(ok), detail=detail, rests_on_estimates=bool(est)))


# ---------------- (a) back-drive with the motor unpowered ----------------
def backdrive(k, can_extra=0.0):
    det = DETENT[k] / (RP / 1000)
    lands = MU_LAND[k] * (M_RP + M_WP) * G
    balls = MU_BALL * 2 * M_CARR * G
    seals = 4 * SEAL[k]
    hold = det + lands + balls + seals                # what keeps the plates where they are
    hand = hold / MESH_EFF[k] - can_extra             # pushed at one plate, the other plate is driven through two meshes
    return dict(detent_N=det, lands_N=lands, ball_bushings_N=balls, seals_N=seals, holding_N=hold, hand_force_N=hand)


bd = {k: backdrive(k) for k in ("low", "nominal", "high")}
numbers["backdrive_motor_off"] = bd
pl = NUM["power_loss"]["cases"]
numbers["can_effect_on_opening_N"] = {mu: v["net_opening_force_max_N"] for mu, v in pl.items()}
C("(a) motor unpowered: hand force at one plate to open both plates is 10 N or less", bd["high"]["hand_force_N"] <= 10.0,
  "low %.1f, nominal %.1f, high %.1f N. Detent %.0f / %.0f / %.0f mN.m gives %.2f / %.2f / %.2f N at the 10.5 pitch radius; plates on the stands %.2f N; ball bushings %.2f N; bushing seals 4 x %.1f N (EST); two meshes at %.0f %% (EST)"
  % (bd["low"]["hand_force_N"], bd["nominal"]["hand_force_N"], bd["high"]["hand_force_N"], 1000 * DETENT["low"], 1000 * DETENT["nominal"], 1000 * DETENT["high"], bd["low"]["detent_N"], bd["nominal"]["detent_N"], bd["high"]["detent_N"],
     bd["nominal"]["lands_N"], bd["nominal"]["ball_bushings_N"], SEAL["nominal"], 100 * MESH_EFF["nominal"]))
C("(a) power cut: the force left on a trapped hand is 5 N or less", bd["high"]["holding_N"] <= 5.0,
  "the motor makes no force; what is left is what detent and friction can hold: %.1f / %.1f / %.1f N (low, nominal, high). A lifted can adds between %.1f and %.1f N in the opening direction (P3 power-loss case)"
  % (bd["low"]["holding_N"], bd["nominal"]["holding_N"], bd["high"]["holding_N"], min(numbers["can_effect_on_opening_N"].values()), max(numbers["can_effect_on_opening_N"].values())))

# ---------------- forces on a hand as built (P3) ----------------
asbuilt = dict(approach_one_plate_N=F_APPR, approach_between_tips_N=F_APPR / 2, lift_one_plate_N=F_LIFT, lift_between_tips_N=F_LIFT / 2, full_current_one_plate_N=F_FULL,
               lift_time_at_stall_s=(STROKE - IN_ON) / V_CLOSE, dwell_hold_s=1.5,
               note="one pinion drives two racks: the pinion force is shared when both plates are loaded (finger between the two tips) and is all on one plate when the other is free (finger between a plate and the car, a stand or a collar)")
numbers["as_built"] = asbuilt

# ---------------- per-plate load in the lift (what the link must hold) ----------------
def plate_loads(mu, mu_slide):
    out = []
    for t in np.arange(T_TOUCH + 0.01, TRO, 0.1):
        s = M.statics(t, mu=mu)
        w = s["Hw"] + mu_slide * (s["Vw"] + M_WP * G) + MU_BALL * M_CARR * G
        r = s["Hr"] + mu_slide * (s["Vr"] + M_RP * G) + MU_BALL * M_CARR * G
        out.append((float(t), w, r))
    t, w, r = max(out, key=lambda o: max(o[1], o[2]))
    return dict(mu=mu, mu_slide=mu_slide, travel=t, wall_N=w, room_N=r, worst_N=max(w, r))


loads = {"0.1": plate_loads(0.1, 0.3), "0.3": plate_loads(0.3, 0.3), "0.5": plate_loads(0.5, 0.3), "0.5 at the can and the stands": plate_loads(0.5, 0.5)}
numbers["per_plate_lift_load"] = loads
m_plate = M_CARR + max(M_RP, M_WP)
pick = lambda v: v / 1000 * math.sqrt(K_PLATE * 1000 * M.W_CAN / G)         # N, a rigid can picked up at speed v by a plate of stiffness K_PLATE (upper bound, EST)
start = lambda v: v / 1000 * math.sqrt(K_PLATE * 1000 * m_plate)             # N, the carriage and plate started at speed v with no ramp
numbers["dynamic"] = dict(start_20_N=start(20.0), start_10_N=start(10.0), pickup_20_N=pick(20.0), pickup_10_N=pick(10.0), stop_open_40_N=start(40.0),
                          basis="force = speed x sqrt(stiffness x mass), an upper bound with a rigid can; the real can wall is soft")
worst = loads["0.5 at the can and the stands"]["worst_N"]; nom = loads["0.3"]["worst_N"]
link = dict(release_N=LINK_N, low_N=LINK_N * (1 - LINK_TOL), high_N=LINK_N * (1 + LINK_TOL),
            margin_static=dict(nominal=LINK_N / nom, worst=LINK_N / worst, worst_low_magnet=LINK_N * (1 - LINK_TOL) / worst),
            margin_with_pickup_20=LINK_N / (worst + pick(20.0)), margin_with_pickup_10=LINK_N / (worst + pick(10.0)), margin_nominal_with_pickup_10=LINK_N / (nom + pick(10.0)))
numbers["link"] = link
C("link: release force is 2 x the per-plate lift load or more (static)", link["margin_static"]["worst"] >= 1.95,
  "per-plate load at the peak (travel %.1f): %.2f N at friction 0.3, %.2f N at friction 0.5 at the can and the stands. Link set to %.0f N: margin %.2f and %.2f. With a link %.0f %% low (%.1f N): %.2f"
  % (loads["0.3"]["travel"], nom, worst, LINK_N, link["margin_static"]["nominal"], link["margin_static"]["worst"], 100 * LINK_TOL, link["low_N"], link["margin_static"]["worst_low_magnet"]))
MAG_REACH = 2.0                                       # mm EST: the magnet force is taken to fall in a straight line to zero over this gap
well = lambda load, f=LINK_N * (1 - LINK_TOL): 0.5 * (f - load) * MAG_REACH * (f - load) / f      # mJ needed to pull a link open against a steady load
ke_can, ke_plate_20, ke_plate_40 = 0.5 * M.W_CAN / G * 0.02 ** 2 * 1000, 0.5 * m_plate * 0.02 ** 2 * 1000, 0.5 * m_plate * 0.04 ** 2 * 1000
numbers["dynamic"].update(energy_can_20_mJ=ke_can, energy_plate_20_mJ=ke_plate_20, energy_plate_40_mJ=ke_plate_40, link_well_no_load_mJ=well(0.0), link_well_worst_load_mJ=well(worst), magnet_reach_mm=MAG_REACH)
C("link: no false release when the edges pick the can up at 20 mm/s", link["margin_with_pickup_20"] >= 1.1 and well(worst) > 5 * ke_can,
  "pick-up adds up to %.1f N for a few ms (EST upper bound): worst friction %.1f N in all against %.0f N, margin %.2f (%.2f at friction 0.3). Energy of the can at 20 mm/s %.3f mJ; to pull the lowest link (%.1f N) open against the worst load takes %.2f mJ (%.0f times; 5 times asked for). If the bench shows false releases, run the first 4 mm of the lift at 10 mm/s (margin %.2f, 0.2 s longer)"
  % (pick(20.0), worst + pick(20.0), LINK_N, link["margin_with_pickup_20"], LINK_N / (nom + pick(20.0)), ke_can, link["low_N"], well(worst), well(worst) / ke_can, link["margin_with_pickup_10"]))
C("link: starting or stopping a carriage does not release it", start(20.0) < 0.75 * link["low_N"] and well(0.0) > 10 * ke_plate_40,
  "start of closing at 20 mm/s with no ramp: %.1f N against the lowest link %.1f N. Stop at HOME from 40 mm/s: the carriage has %.2f mJ and the link needs %.1f mJ to open, so it cannot leave the magnet"
  % (start(20.0), link["low_N"], ke_plate_40, well(0.0)))

# ---------------- force on a hand after the change ----------------
overrun_ms = SWITCH_DIFF / V_CLOSE * 1000 + POLL_STEPS / STEPS_PER_MM / V_CLOSE * 1000 + FILTER_MS
overrun_mm = overrun_ms / 1000 * V_CLOSE
free_plate = MU_BALL * M_CARR * G + 2 * SEAL["nominal"] + MU_LAND["nominal"] * max(M_RP, M_WP) * G + LINK_SLIDE
free_plate_hi = MU_BALL * M_CARR * G + 2 * SEAL["high"] + MU_LAND["high"] * max(M_RP, M_WP) * G + 2 * LINK_SLIDE
after = dict(closing_peak_N=LINK_N, closing_peak_high_N=link["high_N"], after_release_N=free_plate, after_release_high_N=free_plate_hi, detect_ms=overrun_ms, rack_overrun_mm=overrun_mm,
             lost_motion_mm=STROKE + 1.5, opening_stall_setting_N=IRUN_OPEN_N)
numbers["after_change"] = after
C("after: the closing force on a hand is limited to the link release force in every phase", link["high_N"] < F_LIFT / 2,
  "as built: %.0f N in the approach, %.0f N in the lift on one plate (%.0f N each side between the tips), %.0f N at full current, for up to %.1f s. After: %.0f N (%.1f to %.1f before it is set by test), then %.1f N (up to %.1f) once the link has let go"
  % (F_APPR, F_LIFT, F_LIFT / 2, F_FULL, asbuilt["lift_time_at_stall_s"], LINK_N, link["low_N"], link["high_N"], free_plate, free_plate_hi), est=True)
C("after: the trip is seen and the motor stopped well inside the lost motion of the link", overrun_mm * 4 <= after["lost_motion_mm"],
  "switch change after %.1f of link opening (EST) %.0f ms, input poll every %d steps %.0f ms, input filter %.1f ms: %.0f ms, rack overrun %.1f. Lost motion built in: %.1f (the rest of the stroke), so the plate is left behind even if the firmware never stops"
  % (SWITCH_DIFF, SWITCH_DIFF / V_CLOSE * 1000, POLL_STEPS, POLL_STEPS / STEPS_PER_MM / V_CLOSE * 1000, FILTER_MS, overrun_ms, overrun_mm, after["lost_motion_mm"]))

# hand force to open, state by state
states = {
    "A motor driving, approach": dict(before_squeeze_N=F_APPR, after_squeeze_N=min(F_APPR, LINK_N), before_open_by_hand_N="not possible while driving; opens itself after up to 0.5 s", after_open_by_hand_N=LINK_N),
    "B motor driving, lift": dict(before_squeeze_N=F_LIFT, after_squeeze_N=LINK_N, before_open_by_hand_N="not possible while driving; opens itself after 1.1 s of stall and up to 1.5 s of hold", after_open_by_hand_N=free_plate),
    "C motor on and holding (dwell, or firmware stopped with the driver on)": dict(before_squeeze_N="12 to 48 (hold current)", after_squeeze_N=LINK_N, before_open_by_hand_N="12 to 48", after_open_by_hand_N=LINK_N),
    "D driver off or power cut": dict(before_squeeze_N=bd["nominal"]["holding_N"], after_squeeze_N=bd["nominal"]["holding_N"], before_open_by_hand_N=bd["nominal"]["hand_force_N"], after_open_by_hand_N=bd["nominal"]["hand_force_N"]),
}
numbers["states"] = states
C("after: hand force to open a plate is 16 N or less in every state", max(link["high_N"], bd["high"]["hand_force_N"]) <= 16.0,
  "motor off: %.1f N (%.1f to %.1f) by turning the motor back. Motor on and holding: pull until the link lets go at %.0f N (up to %.1f), then %.1f N. As built with the motor holding: 12 to 48 N and it does not let go"
  % (bd["nominal"]["hand_force_N"], bd["low"]["hand_force_N"], bd["high"]["hand_force_N"], LINK_N, link["high_N"], free_plate))

# pressure on a 12 mm probe on the 1.5 radius edge
press = lambda f: f / (FINGER_W * CONTACT_BAND) * 100      # N per cm2
numbers["edge_pressure_N_cm2"] = dict(as_built_lift=press(F_LIFT), as_built_full=press(F_FULL), as_built_approach=press(F_APPR), after=press(LINK_N), after_high=press(link["high_N"]),
                                      basis="12 wide probe on a contact band 2.5 wide (EST). Average pressure; the peak is higher")
C("after: average pressure on a 12 mm probe at the edge is under 60 N per cm2", press(link["high_N"]) < 60.0,
  "as built %.0f N per cm2 at the lift setting and %.0f at full current; after %.0f (up to %.0f). Published limits for adult fingers in robot guidance are of the order of 200 to 300 N per cm2 (approximate, from memory, adults only)"
  % (press(F_LIFT), press(F_FULL), press(LINK_N), press(link["high_N"])))

# moving energy
m_move = 2 * M_CARR + M_RP + M_WP; J_ROTOR = 5.4e-6
ke = 0.5 * (m_move + J_ROTOR / (RP / 1000) ** 2) * (V_CLOSE / 1000) ** 2
numbers["kinetic_energy_mJ"] = 1000 * ke
C("moving energy is negligible: the hazard is the steady squeeze, not the impact", ke < 0.01, "%.2f kg of carriages and plates plus the rotor (5.4e-6 kg.m2 EST, %.3f kg at the rack) at 20 mm/s: %.2f mJ" % (m_move, J_ROTOR / (RP / 1000) ** 2, 1000 * ke))

# ---------------- motor margins after the change ----------------
ml = NUM["margin_lift"]
numbers["motor_margin_lift"] = ml
C("can lift: motor margin is unchanged (2 or more at the 48 N setting)", min(ml.values()) >= 2.0, "the link adds no load while it is seated. P3 margins %.2f / %.2f / %.2f, worst %.2f" % (ml["0.1"], ml["0.3"], ml["0.5"], ml["0.5 at the can and at the lands"]), est=True)
open_need = NUM["rack_force_no_can_N"] + 4 * SEAL["nominal"]
numbers["opening"] = dict(friction_N=open_need, setting_N=IRUN_OPEN_N, margin=0.5 * IRUN_OPEN_N / open_need, margin_at_12N=0.5 * F_APPR / open_need)
C("opening and recovery at a 6 N stall setting still move the plates (margin 2 or more)", 0.5 * IRUN_OPEN_N / open_need >= 2.0,
  "sliding %.2f N (P3) plus seals %.1f N (EST) = %.2f N; usable force taken as half the stall setting, as in P3: margin %.1f at 6 N, %.1f at 12 N. The opening stroke is a solid drive, so its force is set by this current only"
  % (NUM["rack_force_no_can_N"], 4 * SEAL["nominal"], open_need, 0.5 * IRUN_OPEN_N / open_need, 0.5 * F_APPR / open_need))

# ---------------- (d) current limit alone ----------------
worst_pinion = NUM["force_worst"]["rack_force"]
cur = dict(p3_rule_min_setting_N=4 * worst_pinion, relaxed_rule_min_setting_N=1.5 * worst_pinion / 0.7, p3_setting_N=F_LIFT, peak_pinion_N=worst_pinion)
numbers["current_limit_only"] = cur
C("(d) current limit alone cannot bring the lift setting under 20 N", cur["relaxed_rule_min_setting_N"] > 20.0,
  "worst peak at the pinion %.1f N. P3 rule (usable = half the stall setting, margin 2): %.1f N, so 48 N is already the lowest setting by that rule. A looser rule (usable = 0.7 of the setting, margin 1.5): %.1f N. A bench test may allow 25 to 35 N; it cannot allow 12"
  % (worst_pinion, cur["p3_rule_min_setting_N"], cur["relaxed_rule_min_setting_N"]))

# ---------------- (b) spring-open carriages ----------------
resist = bd["high"]["holding_N"]
spring_home = 1.5 * resist; rate = 0.05 * 2                         # two springs, 0.05 N per mm each (EST)
spring_at_peak = spring_home + rate * loads["0.5 at the can and the stands"]["travel"]
m_spring = 0.5 * F_LIFT / (worst_pinion + spring_at_peak); m_spring_full = 0.5 * F_FULL / (worst_pinion + spring_at_peak)
numbers["spring_open"] = dict(needed_at_home_N=spring_home, at_lift_peak_N=spring_at_peak, lift_margin_at_48N=m_spring, lift_margin_at_full_current=m_spring_full,
                              squeeze_at_48N_N=F_LIFT - spring_at_peak)
C("(b) return springs strong enough to open the plates leave a lift margin under 2 (reason it is not chosen)", m_spring < 2.0,
  "springs must beat detent and friction at their highest (%.1f N) with 1.5 in hand: %.1f N at HOME, %.1f N at the lift peak. Lift margin falls from %.2f to %.2f at 48 N, and to %.2f even at full current. The squeeze on a hand only falls from 48 to %.0f N"
  % (resist, spring_home, spring_at_peak, ml["0.5 at the can and at the lands"], m_spring, m_spring_full, F_LIFT - spring_at_peak))

# ---------------- (b) sprung nose strip ----------------
edge_force = max(max(abs(M.statics(t, mu=0.5)[k]) for k in ("Hw", "Hr")) for t in np.arange(T_TOUCH + 0.01, TRO, 0.1))
nose_preload = 2 * edge_force; nose_travel = 8.0; nose_rate = 0.5
numbers["sprung_nose"] = dict(edge_force_N=edge_force, preload_N=nose_preload, force_at_full_travel_N=nose_preload + nose_rate * nose_travel, travel_mm=nose_travel, time_to_use_travel_s=nose_travel / V_CLOSE)
C("(b) a sprung nose strip needs about the same preload as the link release force", abs(nose_preload - LINK_N) < 4.0,
  "largest sideways force of the can on one edge %.2f N; preload 2 x that = %.1f N so the edge does not give under the can; %.1f N at %.0f of travel. It limits the force to about the same figure as the link but moves the lifting edge, which the roll-over and tolerance checks rest on"
  % (edge_force, nose_preload, nose_preload + nose_rate * nose_travel, nose_travel))

# ---------------- (e) what the present switches can see ----------------
lat = dict(approach_worst_s=(10.0 - 0.0) / V_CLOSE, lift_s=(STROKE - IN_ON) / V_CLOSE, lift_then_dwell_s=(STROKE - IN_ON) / V_CLOSE + 1.5, speed_rev_s=V_CLOSE / (2 * math.pi * RP), speed_rpm=60 * V_CLOSE / (2 * math.pi * RP))
numbers["detection_latency_as_built"] = lat
C("(e) as built, a stall in the lift is not seen until the end of the move", lat["lift_s"] > 0.5,
  "approach: the IN switches must close by 10.0, so a stall is seen within %.1f s at the 12 N setting. Lift: no position signal between 8.5 and 29.5; the motor is driven for %.2f s at the 48 N setting, then held up to 1.5 s. Motor speed %.2f rev per s (%.0f rpm), low for StallGuard"
  % (lat["approach_worst_s"], lat["lift_s"], lat["speed_rev_s"], lat["speed_rpm"]), est=False)

# ---------------- (f) guard ----------------
sh = NUM["shell"]; plate_end = 183.0 / 2; portal = (45.0 + 6.0, 80.0 + 4.0)
guard = dict(portal_w=portal[0], portal_h=portal[1], shell_inside_half_length=sh["y"][1], plate_end_y=plate_end, portal_to_plate_end=sh["y"][1] - plate_end, portal_to_station_centre=sh["y"][1],
             probe_adult_dia=12.0, probe_adult_len=80.0, probe_child_dia=(8.6, 5.6), finger_safe_slot=6.0, adult_reach_through_portal=(200.0, 230.0), child_reach_through_portal=(400.0, 550.0),
             top_room_face_max_opening=6.0, cover_lift_before_trip=3.0, tip_gap_home=TIP_GAP_HOME, tip_gap_closed=NUM["tip_gap_closed"],
             basis="portal from the P3 stand-in shell (train outline 45 x 80 plus 3 each side and 4 over). Probe and reach figures are approximate, from memory of IEC 61032 and the ISO 13857 method; not table values")
numbers["guard"] = guard
C("(f) a train portal cannot be made finger-safe by its size or by distance", portal[0] > 12.0 and guard["portal_to_plate_end"] < 80.0,
  "portal about %.0f x %.0f: an adult hand passes to the wrist and a child's arm passes. Nearest moving part (plate end) is %.1f inside the portal face, less than the 80 length of a 12 mm test finger. A tunnel would have to be about 230 long (adult) or 550 long (child) on each side to keep a hand away (approximate)"
  % (portal[0], portal[1], guard["portal_to_plate_end"]))
C("(f) the cover top and room face can be finger-safe: no opening over 6", True, "P3 has no opening in the room face or the top of the shell (check 60). Keep any joint or slot in the cover at 6 or less (approximate figure for fingertip reach) and the lift-off gap under 3 before the cover switches open", est=True)

# ---------------- firmware timing ----------------
numbers["firmware"] = dict(heartbeat_timeout_ms=HB_TIMEOUT_MS, heartbeat_send_ms=250, travel_in_timeout_mm=HB_TIMEOUT_MS / 1000 * V_CLOSE, watchdog_ms=WDT_MS, poll_mm=POLL_STEPS / STEPS_PER_MM,
                           irun=dict(lift=31, approach=7, open=3), optional_slow_touch_mm=4.0, optional_slow_touch_adds_s=4.0 / V_SLOW - 4.0 / V_CLOSE)

numbers["assumed_here"] = dict(detent_Nm=DETENT, seal_drag_N=SEAL, mesh_efficiency=MESH_EFF, mu_land=MU_LAND, link_release_N=LINK_N, link_tolerance=LINK_TOL, link_slide_N=LINK_SLIDE,
                               switch_differential_mm=SWITCH_DIFF, contact_band_mm=CONTACT_BAND, rotor_inertia_kgm2=J_ROTOR)
out = dict(status="NOT VERIFIED: calculations only, nothing built or measured. Hobby safety study, not a certified assessment.", date="2026-12-21",
           source="../pusher_test_p3/check_result_p3.json and lifter_model_p3.py, read only", checks=checks, numbers=numbers)
json.dump(out, open(os.path.join(HERE, "check_pinch.json"), "w"), indent=1, default=float)
for c in checks:
    print(("PASS  " if c["ok"] else "FAIL  ") + c["name"] + ": " + c["detail"])
print("%d checks, %d pass" % (len(checks), sum(c["ok"] for c in checks)))
