"""Pass / fail table for option E, slim tray with M5 screw pegs. Collects the figures the other scripts produced and applies the limits
written here, once. No limit is adjusted to make a row pass. EST = estimate. Model only: nothing printed, sliced or tested.
Run after:  py -B es_model.py ; py -B es_build.py ; py -B es_handoff_check.py
Run:        py -B es_checks.py      writes check_table.json in this folder."""
import sys, os, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
sys.path.insert(0, HERE)
import es_model as E
N = json.load(open(HERE + "/es_numbers.json")); B = json.load(open(HERE + "/build_result.json")); H = json.load(open(HERE + "/check_handoff_E_gondola.json"))
rows = []
def row(group, name, ok, value, note, how="run on the solids"):
    res = ok if isinstance(ok, str) else ("pass" if ok else "FAIL"); rows.append(dict(group=group, check=name, result=res, value=value, note=note, basis=how))
    print("%-7s %-12s %s: %s" % (res, group, name, str(value)[:150]))
r = lambda v, n=2: round(float(v), n)
S = N["solids"]; C2G = S["catcher_to_draft_gondola"]; P = N["peg"]

G1 = "1 catcher to gondola"
for k in ("riding, 40 above", "first touch", "can tips over the lip", "bottom stop", "switch trip", "hard stop"):
    d = C2G[k]; row(G1, "%s (cart %+.1f)" % (k, d["cart_above_stop"]), d["overlap_mm3"] == 0 and min(d["print_to_cart"], d["screws_and_nuts_to_cart"]) >= 2.5, dict(print_to_cart=d["print_to_cart"], screws_and_nuts_to_cart=d["screws_and_nuts_to_cart"], overlap_mm3=d["overlap_mm3"]),
                    "draft gondola with pad, hanger and cart plate against the print, the two screws, the nuts and the light bar. Limit: no overlap, 2.5 clear")
L = S["at_the_setting_limits"]; vals = [v for d in L.values() for v in d.values() if isinstance(v, dict)]; worst = min(v["gap"] for v in vals)
row(G1, "catcher at the ends of its height range (%+.1f, %+.1f) and screws at the ends of theirs (peg top %.1f, %.1f)" % (E.H_LO, E.H_HI, E.P_LO, E.P_HI), all(v["overlap_mm3"] == 0 for v in vals) and worst >= 2.5, dict(least_gap=worst), "riding, bottom stop, switch trip, hard stop. Limit: no overlap, 2.5 clear")
row(G1, "strap and jam nut clear of the belly at the hard stop", N["strap"]["jam_nut_top_clear_of_belly_at_hard_stop"] >= 2.5, dict(strap=N["strap"]["clear_of_belly"], jam_nut_at_hard_stop=N["strap"]["jam_nut_top_clear_of_belly_at_hard_stop"]), "limit 2.5 over the jam nut", "geometry")
W = S["wheels"]
if isinstance(W, dict): row(G1, "catcher clear of the cart wheels", all(v["overlap_mm3"] == 0 and v["gap"] >= 2.5 for v in W.values()), {k: v["gap"] for k, v in W.items()}, "limit: no overlap, 2.5 clear")
else: row(G1, "catcher clear of the cart wheels", "NOT RUN", None, W)
LB = N["lift_bottom_end"]
if isinstance(LB, dict): row(G1, "catcher clear of the bottom end of the lift (bottom mount, motor, cover, switch, stop pads, rail)", all(v["overlap_mm3"] <= 0.001 for v in LB.values()), {k: v["gap"] for k, v in LB.items()},
                             "gap to each part of ../wall_lift_v2. 0.0 at the rail is the clamp plate on the C-beam side face, as intended. Limit: no overlap. The bottom mount is 1.9 away; the real mount was not measured (UNVERIFIED)")
else: row(G1, "catcher clear of the bottom end of the lift", "NOT RUN", None, str(LB))
row(G1, "the present gondola (no holes for the screws) on this catcher", "info", dict(overlap_mm3=S["present_gondola_would_hit_mm3"]), "the screws hit the present floor and belly. The draft gondola (two 14 holes, turned ledge) is needed")

G2 = "2 can out of the cart"
row(G2, "screw pegs put the can centre over the lip before the bottom stop", P["spare_over_the_tip"] >= 1.0, dict(tips_with_cart_above_stop=P["spare_over_the_tip"], peg_top=P["top_above_seat_cart_on_bottom_stop"], needed=P["tips_the_can_at"], adjust_range=P["adjust_range_peg_top_above_seat"]), "limit: 1.0 of travel left when the can tips", "2D, EST")
F = N["push"]["peg_force_both_N"]; row(G2, "push needed is far below the stall force", F["friction 0.5"] * 5 <= E.F_STALL and N["push"]["lever_left_at_friction_0p5"] > 5.0, dict(F, stall_N=E.F_STALL, lever_left_at_friction_0p5=N["push"]["lever_left_at_friction_0p5"]),
                                   "both pegs together. Limit: 5 times under stall at friction 0.5, and a lever of more than 5 left (no wedging)", "2D statics, EST")
CP = S["can_while_pushed"]; row(G2, "can passes through nothing on the cart while the pegs move it (three screw settings)", all(v["largest_overlap_can_to_cart_mm3"] < 0.5 for v in CP.values()), CP, "can on its 2D path, checked on the solids every 0.5 of cart travel, can radius 0.2 small. Also the least gap from the moving can to the print")
RO = N["roll_out_EST"]; row(G2, "can runs from the lip to the tray seat by gravity, with no uphill and no stop on the way (catcher -2, 0, +2; peg top %.1f, %.1f, %.1f; liquid still and turning)" % (E.P_LO, E.SET, E.P_HI),
                            all(v["largest_uphill_on_the_way"] < 0.05 and v["stops_short_at_x"] is None and v["step_down_at_the_tray_entry"] >= 0.5 for v in RO.values()),
                            {k: dict(centre_falls=v["centre_falls"], seconds=v["time_to_the_tray_seat_s"], speed_at_the_stop=v["speed_at_the_stop_m_s"], step_down_at_entry=v["step_down_at_the_tray_entry"]) for k, v in RO.items()}, "rolling circle over the ledge, the 3 gap and the tray. No bounce, no skew", "2D energy model, EST")
T = N["cart_reaches_stop_before_can_leaves"]; row(G2, "cart is on its stop before the can reaches the cart front edge", all(v["cart_needs_s"] < v["can_needs_s_to_the_front_edge"] for v in T.values()), T, "at 30 mm/s", "2D, EST")
row(G2, "can seated in the tray is clear of the cart at every height and does not cut the print", min(N["tray"]["seated_can_to_cart"].values()) >= 5.0 and N["tray"]["seated_can_to_print_overlap_mm3"] < 0.5, dict(N["tray"]["seated_can_to_cart"], overlap_with_print_mm3=N["tray"]["seated_can_to_print_overlap_mm3"]), "limit 5.0 to the cart")
row(G2, "can ends stay inside the two arms while it rolls (arms 158 apart, can 123 long)", (2 * E.YA0 - E.LCAN) / 2 >= 10.0, dict(each_side=(2 * E.YA0 - E.LCAN) / 2), "a can up to 17.5 off centre still enters the tray. Limit taken 10 each side", "geometry")
row(G2, "can skewed or off centre on two pegs %d apart" % (2 * E.YP), "NOT RUN", None, "the pegs are %d apart under a can 123 long (26 in the printed-peg draft). A can lying off centre is lifted off centre and may turn as it tips. Not modelled; needs a test" % (2 * E.YP), "not modelled")

G3 = "3 top hand-off, draft gondola"
for q in H["checks"]:
    v = q["value"]
    if isinstance(v, dict) and "cases" in v: v = {k: x for k, x in v.items() if k != "cases"}
    row(G3, q["name"], q["result"], v, q["note"], "re-run, method of handoff_check")

G4 = "4 full tray"
FT2 = N["full_tray_2D"]; FTS = N["full_tray_solids"]
row(G4, "second can stays in the cart, behind the lip", FT2["behind_the_lip_top_by"] > 2.0, FT2, "it is lifted by the dome nuts until it meets the can in the tray, then rests on both. Forces are its own weight only", "2D statics, EST")
for k in ("bottom stop", "switch trip", "hard stop"):
    row(G4, "cart reaches the %s without squeezing the second can (can centred and 8 off)" % k, all(FTS[c][k]["overlap_mm3"] < 0.5 for c in FTS), {c: FTS[c][k] for c in FTS}, "second can held on the dome nuts and the first can, against the roof, end walls and tub of the descending gondola")
row(G4, "where the cart meets the waiting can", "info", {c: FTS[c]["cart_meets_the_can_at_cart_height"] for c in FTS}, "cart height above the bottom stop at first overlap. Negative = below the bottom stop, reached only if the bottom stop is overrun")
Ld = N["loads_EST"]
row(G4, "if the cart does drive onto the waiting can: cart moment at stall against the seller's figure (limit taken 70 %)", Ld["stall_moment_share_of_seller_figure"] <= 0.7, dict(Nm=Ld["stall_moment_on_cart_Nm"], share=Ld["stall_moment_share_of_seller_figure"]),
    "108 N on the screws, %.0f from the wheel plane" % (E.XP - E.X_WHEEL), "hand calculation, EST")
row(G4, "if it does: clamp on the C-beam does not slip", E.F_STALL * 3 <= Ld["clamp_slip_capacity_N"], dict(stall_N=E.F_STALL, capacity_N=Ld["clamp_slip_capacity_N"], moment_at_clamp_Nm=Ld["stall_moment_at_clamp_Nm"]), Ld["clamp_note"] + ". Limit: 3 times under. The turning moment on the clamp is not checked", "hand calculation, EST")
row(G4, "firmware rule (owner decision): no descent is started while the tray beam sees a can", "NOT RUN", dict(first_touch_cart_above_stop=P["first_touch_cart_above_stop"]),
    "with this rule the three squeeze rows above and the stall rows are not reached in normal use. Rule is recorded in the README. No firmware was written or run; the tray beam sensor is not chosen", "not run")

G5 = "5 hand in the tray"
pin = N["pinch"]; hold25 = pin["tray_edge_gap_closed_from_cart_height"] + 25.0
row(G5, "hand lying in the tray seat is outside the path of the cart", N["tray"]["seated_can_to_cart"]["bottom stop"] >= 5.0 and E.TRAY_X0 > E.X1, dict(cart_front_edge_x=E.X1, tray_from_x=E.TRAY_X0, seat_centre_x=r(E.XS, 1)), "the cart comes down behind the tray, not over it. Nothing closes on the seat")
row(G5, "hand in the tray blocks the tray beam", "NOT RUN", dict(beam_above_tray_floor=N["tray"]["tray_beam_above_tray_floor"]), "the beam is at the can centre line, %.1f above the tray floor. A flat hand on the tray floor passes under it. Inferred from geometry; no sensor chosen" % N["tray"]["tray_beam_above_tray_floor"], "inferred")
row(G5, "fingers over the tray entry edge, toward the wall", False, dict(pin, hold_height_that_leaves_25_open=r(hold25, 0)),
    "the cart front face comes down 3 in front of the tray edge: a shear gap of 3 at up to 108 N, closed from %.1f above the stop. Limit taken: 25 open or a stop (own figure, not from a standard). No guard in this pass" % pin["tray_edge_gap_closed_from_cart_height"])
row(G5, "hand under the cart, at the two screws and the strap", False, dict(dome_top_to_belly_cart_40_above=pin["dome_top_to_belly_cart_40_above"], belly_to_strap=pin["belly_to_strap"]),
    "the screws stand 49 above the strap in the cart path and the cart comes down over them. Reach is from above past the cart, or from the ends over the arms. No guard in this pass")
row(G5, "nothing small and breakable where hands go", True, dict(thinnest_printed_part_at_the_tray="cradle sheet %.1f, between two arms %.0f thick, front flange 2.4 x 17, bead under the entry edge" % (E.T_CR, E.YA1 - E.YA0), sensor_ears="14 wide, 4 thick, part of the arms"),
    "judged from the drawing: no printed pin, tab or clip. The two screws are steel. Not a test", "judged")

G6 = "6 screws, strap and arms"
ST = N["strength_EST"]["cases"]
for k, v in ST.items():
    if k == "stiffness": continue
    if k.startswith("screw"): row(G6, k, v["within_limit"], dict(vertical_N=v["vertical_N"], sideways_N=v["sideways_N"], lever=v["lever"], stress_MPa=v["stress_MPa"], limit_MPa=v["limit_MPa"], tip_moves=v["tip_moves"]), "M5 screw standing %.0f free above the jam nut, bending at the jam nut. %s" % (P["screw"]["free_above_jam_nut"], N["strength_EST"]["bolt"]["note"]), "hand calculation, EST")
    else: row(G6, k, v["within_limit"], {a: b for a, b in v.items() if a not in ("within_limit", "note")}, N["strength_EST"]["material"]["note"], "hand calculation, EST")
SF = ST["stiffness"]
row(G6, "strap and arms stiff enough: peg height under the weight of one can", SF["peg_drop_under_one_can"] <= 0.3, dict(peg_drop_under_one_can=SF["peg_drop_under_one_can"], spare_over_the_tip=P["spare_over_the_tip"]), "limit taken 0.3, against 1.8 of spare peg height. " + SF["note"], "hand calculation, EST")
row(G6, "strap and arms at the 108 N stall: how far the pegs give", "info", SF, "no limit set. The pegs go down about 1.5 and the cart is stopped by the motor current limit. " + SF["note"], "hand calculation, EST")
row(G6, "captive nut pocket holds the nut and the screw keeps its height after adjustment", "NOT RUN", dict(pocket_across_flats=E.NUT_AF, pocket_depth=E.NUT_H), "fit of a printed hex pocket and the hold of the jam nut are not known until printed", "not tested")
row(G6, "creep and fatigue of the strap", "NOT RUN", None, "the strap sees only the can weight in normal use (about 4 N). PLA under a jam left standing is not assessed", "not assessed")

G7 = "7 print files"
for c in B["checks"]: row(G7, c["check"], {"PASS": "pass", "FAIL": "FAIL"}.get(c["result"], c["result"]), None, c["detail"], "mesh checks; no slicer")

n = lambda s: sum(q["result"] == s for q in rows)
out = dict(note="Option E, slim tray with M5 screw pegs. Model only: nothing printed, sliced or tested. EST rows are estimates. Limits are written in each row.",
           counts={"pass": n("pass"), "FAIL": n("FAIL"), "NOT RUN": n("NOT RUN"), "info": n("info"), "rows": len(rows)},
           failed=[dict(group=q["group"], check=q["check"]) for q in rows if q["result"] == "FAIL"], not_run=[dict(group=q["group"], check=q["check"]) for q in rows if q["result"] == "NOT RUN"],
           failed_before_this_work=[q["check"] for q in rows if q["result"] == "FAIL" and q["check"].startswith("cart moment while the can rolls in")], checks=rows)
json.dump(out, open(HERE + "/check_table.json", "w"), indent=1, default=float)
print(out["counts"]); print("FAILED:"); [print("  ", q["group"], "|", q["check"]) for q in out["failed"]]; print("NOT RUN:"); [print("  ", q["group"], "|", q["check"]) for q in out["not_run"]]
