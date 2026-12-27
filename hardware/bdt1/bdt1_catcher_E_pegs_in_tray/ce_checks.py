"""Pass / fail table for option E with the pegs printed in the tray. Collects the figures the other scripts produced and applies the limits
written here, once. No limit is adjusted to make a row pass. EST = estimate. Model only: nothing printed, nothing tested.
Run after:  py -B ce_model.py ; py -B ce_build.py ; py -B ce_handoff_check.py
Run:        py -B ce_checks.py      writes check_table.json in this folder."""
import sys, os, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
sys.path.insert(0, HERE)
import ce_model as E
N = json.load(open(HERE + "/ce_numbers.json")); B = json.load(open(HERE + "/build_result.json")); H = json.load(open(HERE + "/check_handoff_E_gondola.json"))
rows = []
def row(group, name, ok, value, note, how="run on the solids"):
    res = ok if isinstance(ok, str) else ("pass" if ok else "FAIL"); rows.append(dict(group=group, check=name, result=res, value=value, note=note, basis=how))
    print("%-7s %-12s %s: %s" % (res, group, name, value))
r = lambda v, n=2: round(float(v), n)
S = N["solids"]; C2G = S["catcher_to_draft_gondola"]; lo, hi = N["setting"]["low_limit"], N["setting"]["high_limit"]

# ---------------------------------------------------------------- 1 catcher against the gondola. Limit: no overlap and at least 2.5 clear
G1 = "1 catcher to gondola"
for k in ("riding, 40 above", "first touch", "can tips over the lip", "bottom stop", "switch trip", "hard stop"):
    d = C2G[k]; row(G1, "%s (cart %+.1f)" % (k, d["cart_above_stop"]), d["overlap_mm3"] == 0 and d["whole_catcher_to_cart"] >= 2.5, dict(least_gap=d["whole_catcher_to_cart"], pegs_to_cart=d["pegs_to_cart"], overlap_mm3=d["overlap_mm3"]),
                    "draft gondola with pad, hanger and cart plate against the whole print. Limit: no overlap, 2.5 clear")
L = S["at_the_setting_limits"]; worst = min(v["gap"] for d in L.values() for v in d.values())
row(G1, "catcher set at the ends of its range (%+.1f and %+.1f), bottom stop to hard stop" % (lo, hi), all(v["overlap_mm3"] == 0 for d in L.values() for v in d.values()) and worst >= 2.5, dict(least_gap=worst), "limit: no overlap, 2.5 clear")
row(G1, "peg cone stays under the cart floor at the hard stop", N["cone_under_floor"]["clear"] >= 1.0, N["cone_under_floor"]["clear"], "cone top to the floor underside over it. Limit 1.0", "geometry")
row(G1, "cross plate clear of the belly at the hard stop", N["cross_plate"]["clear_of_belly"]["hard stop"] >= 5.0, N["cross_plate"]["clear_of_belly"], "limit 5.0", "geometry")
LB = N["lift_bottom_end"]
if isinstance(LB, dict):
    ov = {k: v["overlap_mm3"] for k, v in LB.items() if isinstance(v, dict)}
    row(G1, "catcher clear of the bottom end of the lift (bottom mount, motor, cover, switch, stop pads, rail)", all(v == 0 for v in ov.values()), {k: v["gap"] for k, v in LB.items() if isinstance(v, dict)},
        "gap to each part of ../wall_lift_v2. 0.0 at the rail is the clamp block on the C-beam side face, as intended. The clamp pad of the earlier concept would have cut %.0f mm3 into the bottom mount; the block here stops short of it" % LB["earlier_concept_clamp_pad_overlap_with_bottom_mount_mm3"])
else: row(G1, "catcher clear of the bottom end of the lift", "NOT RUN", None, str(LB))
row(G1, "the present gondola (no openings for pegs) on this catcher", "info", dict(overlap_mm3=S["present_gondola_would_hit_mm3"]), "the pegs hit the present floor and belly. The draft gondola is needed")

# ---------------------------------------------------------------- 2 the can
G2 = "2 can out of the cart"
P = N["peg"]; row(G2, "pegs put the can centre over the lip before the bottom stop", P["spare_over_the_tip"] >= 1.0, dict(tips_with_cart_above_stop=P["spare_over_the_tip"], peg_top=P["top_above_seat_cart_on_bottom_stop"], needed=P["tips_the_can_at"]), "limit: 1.0 of travel left when the can tips", "2D, EST")
F = N["push"]["peg_force_both_N"]; row(G2, "push needed is far below the stall force", F["friction 0.5"] * 5 <= E.F_STALL and N["push"]["lever_left_at_friction_0p5"] > 5.0, dict(F, stall_N=E.F_STALL, lever_left_at_friction_0p5=N["push"]["lever_left_at_friction_0p5"]),
                                   "both pegs together. Limit: 5 times under stall at friction 0.5, and a lever of more than 5 left (no wedging)", "2D statics, EST")
CP = S["can_while_pushed"]; row(G2, "can passes through nothing on the cart while the pegs move it (three settings)", all(v["largest_overlap_can_to_cart_mm3"] < 0.5 for v in CP.values()), CP, "can on its 2D path, checked on the solids every 0.5 of cart travel, can radius 0.2 small. Also the least gap from the moving can to the arms and plate")
RO = N["roll_out_EST"]; row(G2, "can runs from the lip to the tray seat by gravity, with no uphill and no stop on the way (three settings, liquid still and turning)",
                            all(v["largest_uphill_on_the_way"] < 0.05 and v["stops_short_at_x"] is None and v["step_down_at_the_tray_entry"] >= 0.5 for v in RO.values()),
                            {k: dict(centre_falls=v["centre_falls"], seconds=v["time_to_the_tray_seat_s"], speed_at_the_stop=v["speed_at_the_stop_m_s"], step_down_at_entry=v["step_down_at_the_tray_entry"]) for k, v in RO.items()}, "rolling circle over the ledge, the 3 gap and the tray. No bounce, no skew", "2D energy model, EST")
T = N["cart_reaches_stop_before_can_leaves"]; row(G2, "cart is on its stop before the can reaches the cart front edge", all(v["cart_needs_s"] < v["can_needs_s_to_the_front_edge"] for v in T.values()), T, "at 30 mm/s. If not, the step at the tray entry would still be moving", "2D, EST")
row(G2, "can seated in the tray is clear of the cart at every height", min(N["tray"]["seated_can_to_cart"].values()) >= 5.0, N["tray"]["seated_can_to_cart"], "limit 5.0")
row(G2, "can skewed or off centre on two pegs 26 apart", "NOT RUN", None, "the pegs are 26 apart under a can 123 long. A can lying off centre is lifted off centre and may turn as it tips. Not modelled; needs a test print", "not modelled")

# ---------------------------------------------------------------- 3 top hand-off on the draft gondola
G3 = "3 top hand-off, draft gondola"
for q in H["checks"]:
    v = q["value"]
    if isinstance(v, dict) and "cases" in v: v = {k: x for k, x in v.items() if k != "cases"}
    row(G3, q["name"], q["result"], v, q["note"], "re-run, method of handoff_check")

# ---------------------------------------------------------------- 4 full tray: the owner has not taken the last can, and another arrives
G4 = "4 full tray"
FT2 = N["full_tray_2D"]["h +0.0"]; FTS = N["full_tray_solids"]
row(G4, "second can stays in the cart, behind the lip", FT2["behind_the_lip_top_by"] > 2.0, dict(centre=FT2["second_can_centre"], behind_the_lip_by=FT2["behind_the_lip_top_by"], on_the_pegs_N=FT2["on_the_pegs_N"], leans_on_first_can_N=FT2["leans_on_first_can_N"]),
    "it is lifted by the pegs until it meets the can in the tray, then rests on both. Forces are its own weight only", "2D statics, EST")
for k in ("bottom stop", "switch trip", "hard stop"):
    d = {"%s, %s" % (h, c): FTS[h][c][k] for h in FTS for c in FTS[h]}
    nom = [FTS["h +0.0"][c][k] for c in FTS["h +0.0"]]
    row(G4, "cart reaches the %s without squeezing the second can (catcher at nominal, can centred and 8 off)" % k, all(v["overlap_mm3"] < 0.5 for v in nom), dict(nominal={c: FTS["h +0.0"][c][k] for c in FTS["h +0.0"]}, all_settings=d),
        "second can held on the pegs and the first can, against the roof, end walls and tub of the descending gondola")
meet = {"%s, %s" % (h, c): FTS[h][c]["cart_meets_the_can_at_cart_height"] for h in FTS for c in FTS[h]}
row(G4, "where the cart meets the waiting can", "info", meet, "cart height above the bottom stop at first overlap; none = not down to the hard stop. Negative = below the bottom stop, which is reached only if the bottom stop is overrun")
Ld = N["loads_EST"]
row(G4, "if the cart does drive onto the waiting can: cart moment at stall against the seller's figure (limit taken 70 %)", Ld["stall_moment_share_of_seller_figure"] <= 0.7, dict(Nm=Ld["stall_moment_on_cart_Nm"], share=Ld["stall_moment_share_of_seller_figure"]),
    "108 N on the pegs, %.0f from the wheel plane. The motor stalls; the can is pinched between the pegs and the roof" % (E.XP - E.X_WHEEL), "hand calculation, EST")
row(G4, "if it does: clamp on the C-beam does not slip", E.F_STALL * 3 <= Ld["clamp_slip_capacity_N"], dict(stall_N=E.F_STALL, capacity_N=Ld["clamp_slip_capacity_N"]), Ld["clamp_note"] + ". Limit: 3 times under", "hand calculation, EST")
row(G4, "firmware rule covers it: no descent of the last 15 with the tray beam blocked", "NOT RUN", dict(first_touch_cart_above_stop=P["first_touch_cart_above_stop"]), "the pegs first touch the can %.1f above the stop, so a hold at 15 is before any lifting. Rule is written in the README. No firmware was written or run; the tray beam sensor is not chosen" % P["first_touch_cart_above_stop"], "not run")

# ---------------------------------------------------------------- 5 hand
G5 = "5 hand in the tray"
tub = E.TUB_E; front_low = (tub ^ E.box(75.5, 77.1, -40, 40, -60, 10)).bounding_box()[2]; front_top = E.ZE
hold_for_25 = E.Z0T - front_low + 25.0
row(G5, "hand lying in the tray seat is outside the path of the cart", N["tray"]["seated_can_to_cart"]["bottom stop"] >= 5.0 and E.TRAY_X0 > E.X1, dict(cart_front_edge_x=E.X1, tray_from_x=E.TRAY_X0, seat_centre_x=E.XS), "the cart comes down behind the tray, not over it. Nothing closes on the seat")
row(G5, "fingers over the tray entry edge, toward the wall", False, dict(gap_between_cart_front_and_tray_edge=r(E.TRAY_X0 - E.X1, 1), cart_front_face_height=[r(front_low, 1), r(front_top, 1)], tray_edge_height=r(E.Z0T, 2), closes_with_cart_above_stop=r(E.Z0T - front_low, 1),
    hold_height_that_leaves_25_open=r(hold_for_25, 0)), "the cart front face comes down 3 in front of the tray edge: a shear gap of 3 at up to 108 N. Limit taken: 25 open or a stop (own figure, not from a standard). The 15 hold does NOT cover it: the gap is already closed at %.0f above the stop" % (E.Z0T - front_low))
row(G5, "hand under the cart, between the pegs and the cross plate", False, N["pinch"], "pegs stand up into the cart path and the cart comes down onto them. Belly to cross plate 14 at the bottom stop. Reach is from above, past the cart, or from the two ends over the arms. No guard in this draft")
row(G5, "firmware: tray beam blocked by a hand holds the cart", "NOT RUN", dict(rule_height=15, height_needed_for_the_tray_edge=r(hold_for_25, 0)), "see the two rows above. A hold at about %.0f above the stop would be needed to keep the tray edge gap open; that is an open question for the owner" % hold_for_25, "not run")

# ---------------------------------------------------------------- 6 printed peg
G6 = "6 printed peg strength"
ST = N["strength_EST"]["cases"]; cmp_ = ST["compare"]
for k, v in ST.items():
    if k == "compare": continue
    row(G6, k, v["within_limit"], dict(vertical_N=v["vertical_N"], sideways_N=v["sideways_N"], worst_MPa=v["worst_MPa"], limit_MPa=v["limit_MPa"], share_of_strength=v["share_of_strength"]), "bending plus compression at the top of the cone and at the root. Layers lie across the peg. " + N["strength_EST"]["material"]["note"], "hand calculation, EST")
row(G6, "printed peg against the M5 bolt version, sideways load at the top", cmp_["printed_16_cone_base_breaks_at_N"] >= 3 * cmp_["m5_bolt_starts_to_bend_at_N"], cmp_, "limit taken: the printed peg breaks at no less than 3 times the load that starts to bend the bolt, because it breaks without warning. An 8 printed peg does not meet it; 16 on a cone does", "hand calculation, EST")
row(G6, "cross plate under the pegs at stall", Ld["cross_plate_bending_MPa"] <= 50.0 / 3.0, dict(bending_MPa=Ld["cross_plate_bending_MPa"], limit_MPa=r(50.0 / 3.0, 1)), "plate %d wide, %d thick, spanning between the arms, stall at the middle. Along the layers" % (E.TRAY_X0 - E.XM_X0, E.XM_T), "hand calculation, EST")
row(G6, "creep, fatigue and impact of the pegs", "NOT RUN", None, "the pegs see only the can weight in normal use (about 4 N). Long-term behaviour of PLA under a jam left standing is not assessed", "not assessed")

# ---------------------------------------------------------------- 7 print files
G7 = "7 print files"
for c in B["checks"]: row(G7, c["check"], {"PASS": "pass", "FAIL": "FAIL"}.get(c["result"], c["result"]), None, c["detail"], "mesh checks; no slicer")

n = lambda s: sum(q["result"] == s for q in rows)
pre = [q["check"] for q in rows if q["result"] == "FAIL" and q["check"].startswith("cart moment while the can rolls in")]
out = dict(note="Option E with the pegs printed in the tray. Model only: nothing printed, sliced or tested. EST rows are estimates. Limits are written in each row.",
           counts={"pass": n("pass"), "FAIL": n("FAIL"), "NOT RUN": n("NOT RUN"), "info": n("info"), "rows": len(rows)},
           failed=[dict(group=q["group"], check=q["check"]) for q in rows if q["result"] == "FAIL"], not_run=[dict(group=q["group"], check=q["check"]) for q in rows if q["result"] == "NOT RUN"],
           failed_before_this_work=pre, checks=rows)
json.dump(out, open(HERE + "/check_table.json", "w"), indent=1, default=float)
print(out["counts"]); print("FAILED:"); [print("  ", q["group"], "|", q["check"]) for q in out["failed"]]; print("NOT RUN:"); [print("  ", q["group"], "|", q["check"]) for q in out["not_run"]]
