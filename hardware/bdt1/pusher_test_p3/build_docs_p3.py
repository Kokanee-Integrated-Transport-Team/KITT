"""Writes fmea.csv and README.md for layout P3 from check_result_p3.json and slice_result_p3.json.  py build_docs_p3.py
The FMEA rows of layout P2 are read from ../pusher_test_p2/build_docs_p2.py (not changed) and a layout P3 column is added."""
import os, json, csv, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
J = json.load(open(os.path.join(HERE, "check_result_p3.json"))); N, CHK, PARTS = J["numbers"], J["checks"], J["parts"]
SL = json.load(open(os.path.join(HERE, "slice_result_p3.json")))
PD, P2D = os.path.join(os.path.dirname(HERE), "pusher_test_p"), os.path.join(os.path.dirname(HERE), "pusher_test_p2")
NP = json.load(open(os.path.join(PD, "check_result_p.json"))); SLP = json.load(open(os.path.join(PD, "slice_result_p.json")))
J2 = json.load(open(os.path.join(P2D, "check_result_p2.json"))); SL2 = json.load(open(os.path.join(P2D, "slice_result_p2.json")))
hm = lambda mn: "%d h %02d min" % (mn // 60, mn % 60)
a, st, fc, ml, sf, T_, s3, O = N["arrangements"], N["stiffness"], N["finger_cap"], N["margin_lift"], N["stall_full_current"], N["tolerance"], N["skew"], N["offset"]
UNIT = [s for s in SL if not s["optional"]]
g3, m3 = sum(sum(s["grams"]) for s in UNIT), sum(s["minutes"] for s in UNIT)
g2, m2 = sum(sum(s["grams"]) for s in SL2[:4]), sum(s["minutes"] for s in SL2[:4]); pg, pm = sum(sum(s["grams"]) for s in SLP[:4]), sum(s["minutes"] for s in SLP[:4])
npass, nall = sum(c["ok"] for c in CHK), len(CHK)
JA, JL = N["jam_approach_N"], N["jam_lift_N"]
inst, ov, by, fr, hh, fo = N["installed"], N["overall"], N["bay"], N["frame"], N["height_above_rail"], N["fence_open_length"]
og = N["overhead_can_gap"]

# ---------------- FMEA: layout P2 rows, evaluated with the layout P2 numbers ----------------
src = open(os.path.join(P2D, "build_docs_p2.py"), encoding="utf-8").read()
i0, i1 = src.index("F = [\n"), src.index("F = sorted(")
ns = dict(N=J2["numbers"], NP=NP, JA=J2["numbers"]["jam_approach_N"], JL=J2["numbers"]["jam_lift_N"])
n2 = J2["numbers"]; ns.update(a=n2["arrangements"], st=n2["stiffness"], fc=n2["finger_cap"], ml=n2["margin_lift"], sf=n2["stall_full_current"], T_=n2["tolerance"], s3=n2["skew"], O=n2["offset"])
exec(src[i0:i1], ns)
F2 = ns["F"]
SAME = "Same as P2: same plates, switches, beams and script logic"
# failure mode starts with -> (how P3 handles it, difference from P2, class, what remains)
CH = {
 "Wall plate lags": ("Each plate hangs on two 8 mm steel pins from its own carriage; both carriages run on the same two steel rods over the track and are geared at one pinion. %.4f mm per N at HOME, %.2f at a full current stall with the tower. Each plate has its own switches" % (st["total"], st["stall_lag_with_tower"]),
                     "Drive moved from under the board to over the track. The carriage is now %.0f above the plate edge, so the rods and bushings see a couple: about the same give as P2 (%.4f)" % (st["couple_arm"], st["layout_p2"]),
                     "Designed out", "Stiffness is computed. Ball bushing stiffness, bushing play (%.2f at the plate edge) and tooth give are estimates; the stall lag is only just under 0.5" % st["play_at_edge"]),
 "Plywood thickness": ("Nothing goes through the plywood. The plates sit on stands set from the rails and are clamped on the pins in that position", "No slots; plywood thickness no longer matters", "Reduced",
                       "0.75 over the strips is still thin: %.2f left with the plate 0.3 low and the tip drooped (est.)" % (0.75 - 0.3 - N["tip_droop"])),
 "Carriage binds": ("Tooth margin %.1f at a full current stall. A bind on the way in stalls at the low current and is reported; in the lift it is CAN STUCK" % sf["margins"]["tooth"], "The drive is above the board: it can be seen and cleared from the track side with the shell off", "Detected",
                    "Dust from the layout settles on the rods; wipe them. The shell must lift off"),
 "Heat from the motor": ("Motor off at HOME. The motor hangs under the tower deck in the air stream of the bay fan", "Motor is now inside the scenery shell instead of under the board; a fan and an air path are added", "Reduced",
                         "Not computed. Print the tower in PETG if the motor pad gets warm in the bench test. With JP3 changed the fan output runs all the time; the fan is not monitored"),
 "Can leaves other than": ("Cheeks on both plates, the wall plate tails, then the bench ramp fences or the gondola end walls. Behind the wall plate cheeks there is an open length of %.0f (bench) or %.0f (installed), less than the can radius. Room edge 3 higher and a back wall" % (fo["bench"], fo["installed"]),
                           "P2 had no open length: its wall plate tails reached the fences. P3 shortened the tails to clear the signal bridge legs", "Reduced", "Not tested with a real can. A can end can enter the open length by about 3.5 before the next fence lead-in"),
 "Overrun past": ("End blocks stop the housings 2 behind HOME. A steel collar on each rod stops them 1.5 past CLOSED; the two geared carriages meet the collar from both sides, so it works as a spacer even if its set screw is loose. Plate tips %.2f apart at the stop. The script never steps past 30.5" % N["tip_gap_hard_stop"],
                  "Hard stops are steel collars on the rods in place of printed pillars", "Designed out", "A collar left off at assembly: the plate tips would meet at about travel 32.7. Check both collars are on the rods"),
 "Wear and creep": ("Steel rods, ball bushings and steel pins take the guiding. Pin clamps are steel set screws in brass inserts, eight in the lugs and eight in the carriage bosses. The motor is off at HOME", "Pins 8 mm in place of 6 mm; the carriages hang on the rods, so the bushings see a steady small moment", "Reduced",
                    "Set screws can loosen; bushing press fits in PLA can relax. Paint-mark the screws and check them"),
 "Pinion slips": ("Steel set screw collar inside the pinion hub, its screw on the shaft flat, reached from the back of the tower above the deck. PLATE NOT FOLLOWING if HOME stays made; missing IN switches or CAN STUCK if it slips under load", "Pinion is hub down; the collar screw is reached without taking anything off", "Reduced; detected", "A small slip shows only as the steps-lost note on the way back"),
}
NEWROWS = [
 ("Train or load taller than the assumed outline meets the rods or the wall rack", "Outline 45 x 80 is an estimate; P3 has parts over the track", "Collision; derailment; bent rod", 5, 2,
  "Arch arms 96 above the rail", "Nothing over the track",
  "Lowest parts over the train outline with the plates at HOME: wall carriage housings %.0f above the rail, %.0f over the outline at its wall edge; rods %.0f, wall rack 93, tie bars 100.5" % (80.0 + N["outline_gaps"]["wall_carriage"], N["outline_gaps"]["wall_carriage"], hh["rods"] - 4.0),
  "New in P3", "Reduced", "The real stock is not measured. Run the outline gauge and the tallest car through by hand before power"),
 ("Rising can touches the racks or cross beams over it", "Larger can, parts printed low, rods bent", "Can pinched between the plates and the rack at the lift current", 3, 2,
  "Arch arms beside the can", "Nothing over the can",
  "Can top reaches %.1f; underside of the racks and beams 93: %.2f at the nearest, %.2f with 1.5 of tolerance. A can that does jam leaves beam 1 blocked: CAN STUCK, plates open" % (N["can_top_max"], og, og - 1.5),
  "New in P3", "Reduced; detected", "A can more than about 3.5 larger in diameter, or a bottle, is not covered"),
 ("Tower, post or rod knocked", "Hand, tool or derailed stock against the overhead frame", "Rods out of line; carriages bind; frame torn off the board", 3, 2,
  "Bracket and arms above the board", "Nothing tall above the board",
  "20 N knock and a one-plate stall computed: wood screw pull %.0f N of about 500 (est.), post %.1f MPa across the layers (margin %.0f), tower walls margin over 100. Two tie bars join the posts to the tower" % (fr["screw_pull_stall_N"], fr["post_knock_MPa"], fr["margins"]["post_knock"]),
  "New in P3", "Reduced", "A wall post without its rod is weak (%.1f MPa at 20 N): do not lean on a post before the rods are in. Wood screw pull-out is an estimate" % fr["post_alone_MPa"]),
 ("Wire sags from the overhead route into the train or the can path", "Six switch leads and two beam leads cross the track", "Wire caught by the train or a plate", 4, 2,
  "Wires on the room side only", "Wires on the board",
  "Wall side leads run along the two tie bars, %.1f above the rail, tied in notches every 25, then over the rod blocks into the bay" % 100.5,
  "New in P3", "Reduced", "Depends on every tie being fitted. A loose lead is not detected"),
 ("Light beam 1 read while a carriage pin crosses it", "The pins hang through the beam line between travel %.0f and %.0f" % tuple(N["beam1_cut_by_pins"]), "Can state read wrongly", 2, 2,
  "No beams", "Nothing crosses the beam",
  "The script reads beam 1 only with the plates at HOME or held closed; the nearest moving part is then clear of it. A note in the script header says so",
  "New in P3", "Designed out in the script", "A later change to the script that reads the beam inside a move would misread"),
 ("Fan stops or the bay gets hot", "Fan failure, dust, shell too tight", "Driver or board overheats; PLA softens", 2, 2,
  "Tray with slots, shell open to the wall", "No board mount",
  "Every opening on the air path is %.1f x the fan free area or more. Air goes in low and out high on the wall side, out of sight. The motor is off at HOME" % (min(by["areas"].values()) / by["fan_free_area"]),
  "New in P3", "Reduced", "Temperature is not computed and not sensed. Some air may go round inside the shell. Measure on the bench under a cardboard shell"),
 ("Screw or collar works loose over the track and falls", "Vibration; parts above the track", "Part on the rails", 3, 1,
  "Screws over the track in the arch", "Nothing over the track",
  "Over the track there are only the two rods, the racks, the cross beams and the tie bars. The collars cannot leave the rods. Rod lock screws and tie bar screws are at the towers, outside the train outline",
  "New in P3", "Reduced", "The boss set screws face the track; use thread lock"),
]
F = []
for r in F2:
    key = next((k for k in CH if r[0].startswith(k)), None)
    p3, diff, cls, rem = CH[key] if key else (r[6], SAME, r[7], r[8])
    if key is None:
        p3 = p3.replace("6 mm steel", "8 mm steel")
        if r[0].startswith("Motor cannot lift"): p3 = "Lift setting %.0f N: margin %.1f / %.1f / %.1f at friction 0.1 / 0.3 / 0.5. A stall in the lift leaves light beam 1 blocked: CAN STUCK, plates opened, train held" % (JL, ml["0.1"], ml["0.3"], ml["0.5"]); rem = "Motor torque is an estimate (0.59 N.m). Margin is %.2f with friction 0.5 at the can and at the lands together" % ml["0.5 at the can and at the lands"]
        if r[0].startswith("Car off centre"): p3 = "Same hold-down screws: tip stopped at %.2f (%.2f at the worst screw setting) for any offset to 3.0" % (fc["nominal"], fc["worst_setting"])
        if r[0].startswith("Power lost"): rem = "At friction 0.1 the model says the plates open by themselves (%.1f N against a detent of about %.1f N, est.). Not tested" % (N["power_loss"]["cases"]["0.1"]["net_opening_force_max_N"], N["power_loss"]["detent_force_N"])
    F.append((r[0], r[1], r[2], r[3], r[4], r[5], r[6], p3, diff, cls, rem))
F += NEWROWS
F = sorted(F, key=lambda r: (-r[3] * r[4], -r[3]))
with open(os.path.join(HERE, "fmea.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["rank", "failure mode", "cause", "effect", "severity 1 to 5 (est.)", "likelihood 1 to 5 before measures (est.)", "severity x likelihood", "how layout P handles it", "how layout P2 handles it", "how layout P3 handles it", "difference from P2", "class in P3", "residual risk in P3"])
    for i, r in enumerate(F, 1): w.writerow([i, r[0], r[1], r[2], r[3], r[4], r[3] * r[4], *r[5:]])

cell = lambda s: str(s).replace("|", "/")
fm = "\n".join("| %d | %s | %d x %d = %d | %s | %s | %s | %s |" % (i, cell(r[0]), r[3], r[4], r[3] * r[4], cell(r[7]), cell(r[8]), cell(r[9]), cell(r[10])) for i, r in enumerate(F, 1))
ncls = {}
for r in F: ncls[r[9]] = ncls.get(r[9], 0) + 1
clsline = ", ".join("%s: %d" % (k, v) for k, v in sorted(ncls.items(), key=lambda kv: -kv[1]))
chk = "\n".join("| %d | %s | %s | %s |" % (i, cell(c["name"]), "Pass" if c["ok"] else "FAIL", cell(c["note"])) for i, c in enumerate(CHK, 1))
fails = [c for c in CHK if not c["ok"]]
failtxt = "None." if not fails else "\n".join("%d. %s: %s" % (i, c["name"], c["note"]) for i, c in enumerate(fails, 1))
order = ["P", "P2", "a", "b", "p3", "c", "d", "e"]
arr = "\n".join("| %s | %.4f | %.2f | %.2f | %.2f | %.1f | %.0f | %d | %s | %s |" % (a[k]["name"], a[k]["wall_mm_per_N"], a[k]["wall_lag_working"], a[k]["wall_lag_jam_full"], a[k]["sync_error"], a[k]["sync_error_fault"], a[k]["height"], a[k]["slip_points"],
                                                                                   ("yes" if a[k]["fits"] else "no") + ("" if a[k]["above_board"] else ", under the board"), cell(a[k].get("note", ""))) for k in order)
plates = "\n".join("| %d | %s | %.0f g | %s |" % (s["plate"], s["name"], sum(s["grams"]), hm(s["minutes"])) for s in SL)
partrows = "\n".join("| %s | %s | %.0f x %.0f x %.0f | %.1f |" % (p["name"], p["how"], *p["size"], p["cm3"]) for p in PARTS)
ws = len(set(tuple(p) for p in N["wood_screws"]["positions"]))
HW = [("Steel rod 8 dia x 200, hardened and ground (linear shaft)", "2", "yes"), ("Linear ball bushing LM8LUU, 8 x 15 x 45", "4", "yes"),
      ("Steel dowel pin 8 dia x 90, hardened (or 90 cut from 8 mm linear shaft, ends chamfered)", "4", "no: P2 used 6 x 80"), ("Steel set screw collar, 8 bore, 8 wide, about 16 outside: CLOSED hard stops on the rods", "2", "no"),
      ("Ball bearing 625ZZ, 5 x 16 x 5", "2", "yes"), ("M5 x 25 screw and M5 washer for the two bearings (the screw cuts its own thread in the post)", "2 + 2", "yes"),
      ("Steel set screw collar, 5 bore, 10 outside, 6 wide, with an M3 x 8 screw in place of its own: pinion hub", "1", "yes"),
      ("M3 brass heat-set insert and M3 x 6 cup point set screw: pins in the plate lugs (8) and in the carriage bosses (8)", "16 + 16", "12 + 12 of them"), ("M3 x 10 set screw, flat point: hold-down fingers", "4", "yes"),
      ("M3 x 8 self tapping pan head: rod locks (4), tie bars (4), control boards (8)", "16", "4 of them"), ("M3 x 12 self tapping pan head: bay to tower (2), fan (4)", "6", "no"),
      ("M3 x 8 machine screw: motor to the tower deck", "4", "yes"), ("NEMA 17 motor, 5 mm D shaft (on hand)", "1", "yes"),
      ("Lever microswitch, KW11 or SS-5GL size, and M2 x 10 self tapping screws", "6 + 12", "yes"), ("IR break-beam pair, 3 mm, 5 V, open collector output", "2", "yes"),
      ("Fan 40 x 40 x 10, 5 V, on J7 (a second one is optional)", "1", "no"), ("Screw terminal strip up to 80 x 30 (optional)", "1", "no"),
      ("Wood screw 3.5 x 16: tower 4, room stand 4, wall stand 4, bay 3, bench ramp 4", str(ws), "12 of them"), ("Plywood about 480 x 300, any thickness, no cut, with a length of track, for the bench", "1", "the P2 board can be used; its slots are not needed"),
      ("Rev H control board with ESP32-S3-Zero and TMC2209 (the bay holds two)", "1", "yes")]
hw = "\n".join("| %s | %s | %s | unknown |" % h for h in HW)
ar = by["areas"]
areas = "\n".join("| %s | %.0f | %.1f |" % (k.replace("_", " "), v, v / by["fan_free_area"]) for k, v in ar.items())

R = f"""# Train lifter, layout P3

NOT VERIFIED: nothing printed, built or tested. Every force, stiffness, stress, speed, weight and time below is a model or slicer estimate. Numbers marked (est.) rest on a value that was assumed, not measured.

Date: 2026-12-21. Layout P3 is layout P2 (`../pusher_test_p2`) with the whole drive moved above the plywood. Nothing outside this folder was changed.

This design is not fail proof and this file does not claim it. The FMEA says for each failure whether it is designed out, detected and made safe, or only reduced, and what remains.

Model checks: {npass} of {nall} pass. Checks that do not pass:

{failtxt}

## Decision

Chosen: (b2), a gantry. Two 8 mm steel rods cross the track {hh["rods"]:.0f} above the rail, between a room tower and two wall posts. Two carriages run on those rods in ball bushings, one for each plate. Each carriage holds its plate on two 8 mm steel pins that hang down beyond the ends of the can. One motor hangs under the deck of the room tower with its shaft up; one pinion sits between two racks, one on each carriage, with a ball bearing behind each rack. It is the layout P2 drive turned upside down and lifted over the train. Nothing is under the plywood, nothing passes through it, and nothing is between the rails.

Wall plate give is in mm per N at the plate edge. Lag is the wall plate against the commanded position. "Out of step" is the difference between the two plates. Height is above the rail. Slip points are set screw or clamp joints between the motor and the plates whose slip would move one plate against the other. All (est.).

| Arrangement | Wall plate give | Lag at the working load {N["working_load_per_plate_N"]:.1f} N | Lag at a full current stall | Out of step, normal | Out of step after one fault | Height | Slip points | Fits {inst["track_from_wall"]:.0f} from the wall | Notes |
|---|---|---|---|---|---|---|---|---|---|
{arr}

Reasons for (b2):

1. It meets the stiffness target: {st["total"]:.4f} mm per N at the wall plate against a target of 0.02, and {st["stall_lag_with_tower"]:.2f} at a full current stall against 0.5 (the margin on the second figure is small and rests on estimates). Layout P was {st["layout_p_wall"]:.3f} mm per N.
2. The plates are in step by geometry: both racks are on one pinion, and a bearing behind each rack keeps the rack on the pinion.
3. Both plates have the same kind of load path, so they lag alike.
4. It is the lowest of the arrangements that fit and meet the stiffness target ((d) is about the same height but too soft): {hh["room_carriage"]:.0f} above the rail. (b) is the same mechanism with the motor over the track and is about {a["b"]["height"]:.0f} high.
5. (a) and (e) need low guides or a motor on the wall side. The wall side has {N["low_guides"]["available"]:.1f} between the train outline and the signal bridge legs and a low guide needs {N["low_guides"]["needed"]:.0f} along the travel; the track would have to be about {N["low_guides"]["track_needed"]:.0f} from the wall. They do not fit at {inst["track_from_wall"]:.0f}.
6. (c) puts three set screw joints between the two ends of a plate. (d) is soft and can jump a tooth. (e) can be a whole stroke out of step after one stall and needs a second driver board.

A lead screw was also looked at and set aside: a screw multiplies the motor force several times and its friction is uncertain, so the force at the plate is not known from the current. That defeats the two-stage force limit. No number was computed for it.

### How the permission for frames and tracks on both sides was used

The owner allowed a fixed frame and guide tracks on both sides of the track. P3 uses that: there is a frame on both sides (the room tower, and two posts on the wall stand), and each plate has its own carriage on the wall side or the room side. The guide tracks are the two steel rods, shared by both carriages, which run from one frame to the other over the track; each plate also rests on its own stand on its own side. Separate low guides for the wall plate on the wall side were checked and do not fit with the track {inst["track_from_wall"]:.0f} from the wall (item 5 above). If the track can move to about {N["low_guides"]["track_needed"]:.0f} from the wall, low guides on each side become possible and the rods over the track could go; that was not designed.

## Is the earlier test jig still usable

No. The layout P and P2 jigs are different mechanisms and must be replaced by P3. Part by part:

| Earlier part | Usable in P3 | Note |
|---|---|---|
| Setting gauge (layout A) | Yes | Unchanged |
| Train outline gauge (layout GK) | Yes | Unchanged |
| Pinion (layout P2) | Yes | Same part, now fitted hub down |
| Room stand (P2) | No, reprint | IN switch pedestal and two screw ears moved |
| Room plate, wall plate (P2) | No, reprint | 8 mm pin bores; wall plate shorter to clear the gondola |
| Chassis, two carriages, ramp stand (P2) | No | Replaced by the tower, two new carriages, the wall stand and the bench ramp |
| All layout P printed parts (base, bracket, keeper, pinion, ramp stand, plates, arch arms, yoke, rack sled, board tray) | No | Different stroke and drive |
| P2 bought parts: 2 rods, 4 bushings, 2 bearings, 5 mm collar, 6 switches, 2 beam pairs, inserts, screws, motor | Yes | See the bought parts table |
| P2 bought parts: four 6 x 80 pins | No | P3 uses 8 x 90 |
| P2 bench board with four slots | Yes | The slots are not needed |
| `lifter_test_p2.py` | Logic yes | Use `lifter_test_p3.py`; pins and logic are the same |

The P3 bench jig is the final unit. Every printed and bought part of the unit is fixed with wood screws from above and moves from the bench board to the train shelf with no reprint. The only bench-only part is the bench ramp ({[p for p in PARTS if p["part"] == "bench_ramp"][0]["cm3"]:.0f} cm3), which stands where the gondola is, with light beam 2 on its fences. On the shelf, beam 2 goes on the gondola.

## Files

| File | What it is |
|---|---|
| `TRAIN_LIFTER_P3_PRINT_THIS.3mf` | Print file, {len(SL)} plates (plate {len(SL) - 1} is the bench ramp, plate {len(SL)} the two gauges), open in Bambu Studio |
| `train_lifter_p3_concept.png` | Section at four travels, plan installed, electronics bay with the air path, changes from P2 in purple, numbers |
| `train_lifter_p3_3d.png` | Six shaded 3D views on the board with track, car and can, with and without a scenery shell |
| `train_lifter_p3_parts.png` | Plates, weight and time, parts list, bought parts |
| `train_lifter_p3_compare.png` | Table: layouts P, P2 and P3 |
| `lifter_p3_animation.gif` | One cycle, section and plan |
| `fmea.csv` | The FMEA table, ranked, with a column for the difference from P2 |
| `lifter_test_p3.py` | MicroPython state machine for the Rev H board. Syntax checked, and its logic run against a desktop mock. Not run on hardware |
| `sim_lifter_test_p3.py`, `sim_result_p3.txt` | The desktop mock (fake pins and a simple plant, 12 cases) and its output |
| `make_train_lifter_p3.py` | Generator: geometry, numbers, checks, STL, 3MF and slice. `py make_train_lifter_p3.py` |
| `lifter_model_p3.py` | Can, car and plate model: the P2 model with the wall plate shortened |
| `draw_train_lifter_p3.py`, `build_docs_p3.py` | Sheets, 3D views and animation; this file and `fmea.csv` |
| `check_result_p3.json`, `slice_result_p3.json`, `cycle_frames_p3.json` | Check results and numbers, slice figures, cycle frames |
| `stl/` | One STL per part, in print position |

## What is kept from layout P2

1. The plate geometry and kinematics: edge radius, room edge {N["edge_height_difference"]:.0f} higher, first touch at {N["touch_travel"]:.1f}, roll-over at {N["roll_over_travel"]:.2f}, stroke {N["stroke"]:.1f}, hard stops at {N["hard_stops"][0]:.1f} and {N["hard_stops"][1]:.1f}.
2. HOME, IN and loop switch on each plate (six), worked by cams on the plate lugs.
3. A hold-down screw at each end of each plate, set 0.5 over the car side rail.
4. Two light beams: beam 1 over the car, beam 2 at the ramp end.
5. The hard-wired TRAIN CLEAR loop and the TRAIN OK output.
6. Two-stage force: {JA:.0f} N until both IN switches close at travel {N["phase_switch_travel"]:.1f}, then {JL:.0f} N.
7. Hard stops and every printed part good for a full current stall ({sf["force_N"]:.1f} N) with a margin of 3 or more.
8. Fences, with one loss (see below).
9. Power-loss recovery and the script logic, unchanged.
10. Steel where plastic was the weak link: rods, ball bushings, pins, pinion collar. P3 adds steel collars as the CLOSED stops.

What is different from P2:

| Item | Layout P2 | Layout P3 | Why |
|---|---|---|---|
| Drive position | Under the plywood, four slots | On two rods over the track, motor in the room tower | Owner: keep it above board |
| Pins | 6 x 80 up through the plywood | 8 x 90 down from the carriages, beyond the can ends | Longer free length ({N["pin"]["free"]:.0f}), so thicker |
| Hard stop at CLOSED | Printed pillars | Steel collar on each rod | The rods are bare over the track |
| Wall plate | Rear {59.1:.1f} from the track centre | Shortened; land end {-(inst["land_to_platform"] + 60.9):.1f} from the track centre | The P2 plate would meet the gondola with the track {inst["track_from_wall"]:.0f} from the wall |
| Wall plate tails | Reached the ramp fences | Shortened to 10.5 | To clear the signal bridge legs. Cost: an open length of {fo["bench"]:.0f} (bench) or {fo["installed"]:.0f} (installed) in the fence line |
| IN switches | Body ahead of the lever tip | Body behind the lever tip | The body stays outside a can riding past |
| Light beam 1 | Free at every travel | The carriage pins cross it between travel {N["beam1_cut_by_pins"][0]:.0f} and {N["beam1_cut_by_pins"][1]:.0f} | Read only at HOME and at CLOSED, as the script already did |
| Control board | No mount | Electronics bay for two boards, fan, terminal strip | Owner: room for boards and fans, vents out of sight |
| Ramp | Part of the ramp stand | Separate bench ramp | On the shelf the gondola stands there |
| Height above the rail | {45:.0f} plates, 62 beam posts | {hh["room_carriage"]:.0f} | Drive over the train outline |

## How it works

1. Each plate rests on its stand (room stand ribs, wall stand land) at a height set from the rails. Two steel pins come down from the plate's carriage into the plate's end lugs. Set screws clamp the pins in the carriage bosses and in the lugs.
2. The two carriages run on two 8 mm rods in four LM8LUU ball bushings. Each has a printed rack in its top half. The motor hangs under the tower deck, shaft up; one 14 tooth pinion sits between the two racks. A 625 bearing behind each rack takes the tooth separating force. The wall rack is long: it reaches over the track to the pinion and passes through a tunnel in the room carriage.
3. Closing: both plates move in by the same travel. Both edges meet a centred can at {N["touch_travel"]:.1f}, lift it {N["lift"]:.1f} at most (top of the can {N["can_top_max"]:.1f} above the rail, {og:.1f} under the racks), and at {N["roll_over_travel"]:.2f} the centre passes the lower wall edge and the can rolls down the wall plate and the land, into the gondola (or down the bench ramp to its stop).
4. A finger at each end of each plate holds an M3 steel set screw, tip set 0.5 above the car side rail. If one edge touches first, the car can tip only until the side rail meets that screw.

## Numbers

| Item | Value | Basis |
|---|---|---|
| Edges above the rail | wall {N["wall_edge_top"]:.2f}, room {N["room_edge_top"]:.2f} | Room edge {N["edge_height_difference"]:.0f} higher |
| Roll-over | travel {N["roll_over_travel"]:.2f}, half gap {N["roll_over_half_gap"]:.2f} | Geometry; same for friction 0.1 to 0.5 |
| Peak force at the pinion | {N["force"][0]["rack_force"]:.2f} / {N["force"][1]["rack_force"]:.2f} / {N["force"][2]["rack_force"]:.2f} N at friction 0.1 / 0.3 / 0.5 (est.) | Can on both edges, plates sliding on the lands, ball bushings |
| Lift current setting | {JL:.0f} N at stall, about {100 * N["current_fraction"]["lift"]:.0f} % of rated current (est.) | Usable force taken as half the stall force; margin {ml["0.1"]:.1f} / {ml["0.3"]:.1f} / {ml["0.5"]:.1f} |
| Approach current setting | {JA:.0f} N at stall, about {100 * N["current_fraction"]["approach"]:.0f} % (est.) | One edge first needs {N["one_edge_force_N"]:.2f} N at most: margin {N["margin_one_edge"]:.1f} |
| Full current stall | {sf["force_N"]:.1f} N (est.) | 0.59 N.m holding torque (est.) at 10.5 pitch radius |
| Wall plate give | {st["total"]:.4f} mm per N at HOME: pins {st["pins"]:.4f}, rods under the carriage couple {st["rod_tilt_home"]:.4f}, bushings {st["bushings"]:.4f}, cross beam {st["beam_wall"]:.4f}, rack {st["rack_wall"]:.4f}, teeth {st["tooth"]:.4f} (est.) | Beam theory; printed parts at 85 % of solid stiffness. P: {st["layout_p_wall"]:.3f}. P2: {st["layout_p2"]:.4f} |
| Lag at a full current stall | {st["stall_lag"]:.2f}; {st["stall_lag_with_tower"]:.2f} with the tower bending | Past the IN switches, {st["total_at_in"]:.4f} mm per N. P2: {J2["numbers"]["arrangements"]["a"]["wall_lag_jam_full"]:.2f} |
| Bushing play at the plate edge | {st["play_at_edge"]:.2f} (est.) | 0.01 radial play, ball sets 22 apart, {st["couple_arm"]:.0f} lever |
| Weakest printed part at a full current stall | rack or pinion tooth, {sf["rack_or_pinion_tooth_MPa"]:.1f} MPa, margin {sf["margins"]["tooth"]:.1f} | PLA 45 MPa in the layer plane (est.), face 10 |
| Steel at a full current stall | pin {sf["steel_pin_one_pin_MPa"]:.0f} MPa (margin {sf["margins"]["steel_pin"]:.1f}), rod {sf["rod_MPa"]:.0f} MPa ({sf["margins"]["rod"]:.1f}), bushing moment {sf["bushing_moment_Nm"]:.2f} of {sf["bushing_moment_allowed_Nm"]:.1f} N.m ({sf["margins"]["bushing_moment"]:.1f}) | 450 MPa yield and bushing moment rating are (est.) |
| Wall rack as a strut | buckling load {sf["rack_buckling_N"]:.0f} N, margin {sf["margins"]["rack_buckling"]:.0f} | Pinned ends, no help from the bearing |
| Tower at a one-plate stall | top moves {fr["tower_defl_stall"]:.3f}; pull on each front wood screw {fr["screw_pull_stall_N"]:.0f} N | Pull-out about 500 N (est.) |
| Wheel lift, car 1.5 / 3.0 off | {O[-2]["wheel_lift"]:.2f} / {O[-1]["wheel_lift"]:.2f}; without the screws {O[-2]["wheel_lift_free"]:.2f} / {O[-1]["wheel_lift_free"]:.2f} | Flange 0.64 (est.) |
| Travel per turn, steps per mm | {N["travel_per_rev_mm"]:.2f} mm, {N["steps_per_mm"]:.2f} at 1/16 step | 14 teeth, module 1.5 |
| Times | close {N["times_s"]["close"]:.2f} s, open {N["times_s"]["open"]:.2f} s | 20 and 40 mm/s |
| Smallest gap to the train outline / to a can riding past | {N["smallest_outline_gap"]:.2f} / {N["smallest_can_riding_gap"]:.2f} (3 off centre), {N["can_riding_gap_skew"]:.2f} (turned 3 degrees) | Outline 45 x 80 (est.) |
| Height above the rail | room carriage and bay {hh["room_carriage"]:.0f}, wall carriage, posts and tower blocks {hh["wall_carriage"]:.0f}, rod centres {hh["rods"]:.0f}, tower deck {hh["tower_deck"]:.0f} | Layout P 96; P2 62 |
| Overall size above the board | {ov["size"][0]:.0f} wall to room x {ov["size"][1]:.0f} along the track x {ov["size"][2]:.0f} high | Bench ramp not counted |
| Scenery shell, inside | {ov["shell_inside"][0]:.0f} x {ov["shell_inside"][1]:.0f} x {ov["shell_inside"][2]:.0f} | 4 clear of every part; layout P was 250 x 210 x 120 |

## Fit on the train shelf

Track centre {inst["track_from_wall"]:.0f} from the wall, gondola at its top stop with 6 of over-travel, top signal bridge with its legs, heads and sensor housings, all from `../sensor_housings/housings.py`.

| Gap to | Smallest over the whole travel |
|---|---|
| Gondola | {inst["gaps"]["gondola"]:.2f} |
| Signal bridge legs | {inst["gaps"]["bridge_legs"]:.2f} |
| Sensor housings and other bridge parts | {inst["gaps"]["bridge_other"]:.2f} |
| Signal heads | {inst["gaps"]["signal_heads"]:.1f} |
| Bridge girder | {inst["gaps"]["bridge_girder"]:.1f} |
| Land end to the gondola platform | {inst["land_to_platform"]:.1f} across, land {inst["land_above_platform"]:.1f} above the platform edge |

The wall edge of the shell is {ov["shell_to_bridge_legs"]:.1f} from the bridge legs before its own wall thickness. The shelf is taken as notched at the gondola (est.).

## Electronics bay and ventilation

The bay is one print that stands behind the room tower, under the shell, open toward the room. Inside it is {by["inside"][0]:.0f} deep, {by["inside"][1]:.0f} along the track and {by["inside"][2]:.0f} high.

1. Boards: two Rev H boards ({by["board"][0]:.0f} x {by["board"][1]:.0f}, parts taken as {by["board"][2]:.0f} tall, est.; size from the layout P README), each flat on its own shelf on four posts. One is used; the second place is spare.
2. Other boards: {by["grid_points"]} M3 pilot holes on a {by["grid_pitch"]:.0f} grid in the two shelves and the floor.
3. Fan: 40 x 40 x 10, 5 V, low in the panel between the tower and the bay. A second fan place beside it is closed by a 0.8 skin; cut it out to use it. Plug the fan into J7: with JP3 changed for IN5 that output runs all the time.
4. Terminal strip: {by["terminal_space"][0]:.0f} x {by["terminal_space"][1]:.0f} on the floor. Slack wire lies on the floor and in the two rising spaces at the ends.
5. Access: lift the shell (or take a panel off its room face). Each board comes out toward the room after four screws; the USB plug space is at the free end of each board. The mechanism is not touched. Board 2 has to be out to reach the two inner screws of board 1.
6. Wires: the motor lead comes through the window in the tower back wall. The switch and beam leads from the wall side run along the two tie bars, over the rod blocks and through the two notches in the top of the panel.

Air path. No opening is added in the room face or the top of the shell. The wall side of the shell is open to the gondola and the track runs through it; the air uses those openings.

| Section of the path, in order | Free area mm2 | Times the fan free area ({by["fan_free_area"]:.0f}) |
|---|---|---|
{areas}

Air goes in low on the wall side and at the two track openings, into the open front and the side windows of the tower, past the motor, through the fan into the bay, under shelf 1, up at one end, along board 1, up at the other end, along board 2, out through the panel above the tower deck, and back over the carriages to the open wall side, high. The two shelves and a lip under shelf 1 stand between the fan opening and both boards: no straight line from the fan opening reaches a board (check), so board lights do not show in the tunnel. Not verified: the temperature rise, and how much air goes round inside the shell instead of leaving.

## FMEA

Severity and likelihood are 1 to 5 and are estimates; likelihood is before any measure. Ranked by the product. {len(F)} rows: the {len(F2)} of layout P2 and {len(NEWROWS)} that are new because the drive is now over the track and inside a shell. Classes in P3: {clsline}. `fmea.csv` also has the cause, the effect and the layout P and P2 columns.

| Rank | Failure mode | S x L | Layout P3 | Difference from P2 | Class | What remains |
|---|---|---|---|---|---|---|
{fm}

## Control logic

`lifter_test_p3.py` is the layout P2 script with a new header. Pins: HOME room IN1 (GP13), HOME wall IN2 (GP12), IN room IN3 (GP11), IN wall IN5 (GP9), light beam 1 IN4 (GP10), light beam 2 IN6 (GP8), STOP (GP44, low stops), TRAIN OK on LED2 (GP3). All switches normally open to ground. The state diagram is in the layout P2 README and is unchanged: BOOT, RECOVER (opens slowly, never closes), IDLE, CHECK, APPROACH at the low current to both IN switches, LIFT by step count, DWELL, OPEN, VERIFY, FAULT.

Rev H facts used (from the Rev H README and `board.py`, not from a built board): the TMC2209 UART is write only and there is no DIAG net, so StallGuard is not used. IN5 shares GP9 with the fan output: JP3 must be cut 1-2 and bridged 2-3, and the fan output then runs all the time.

Light beam 1 is read in RECOVER, CHECK and VERIFY (plates at HOME) and in DWELL (plates held closed). The carriage pins cross the beam only between those positions.

Desktop simulation, 12 cases (`sim_result_p3.txt`): normal and boot in mid travel deliver; no can, jam, tall can, loose pinion, slipped wall plate, stuck HOME switch, IN wire off, dead beam 2, stuck can and lost can each end in the named fault or refusal with the plates HOME and the motor off.

## Bought parts

| Part | Qty | Already in the P2 list | Price |
|---|---|---|---|
{hw}

## Print

PLA, 0.4 nozzle, 0.24 layer, 4 walls, 30 % infill, 4 top and bottom layers, no supports. Sliced with the Bambu Studio command line for the X1C preset; the 3MF is saved unsliced so that Bambu Studio slices it for the printer in use.

| Plate | Parts | Weight | Time |
|---|---|---|---|
{plates}

The unit (plates 1 to {len(UNIT)}): {g3:.0f} g, {hm(m3)}. Layout P2 was {g2:.0f} g, {hm(m2)}; layout P {pg:.0f} g, {hm(pm)} at 2 walls and 10 % infill.

| Part | Printed | Size | Solid cm3 |
|---|---|---|---|
{partrows}

Orientation: the carriages print top face down, so the rack tooth outline, the cross beam and the bushing housings are in the layer plane and the pin bosses stand up from them. The tower prints on its back, so the deck and the rod bores are upright and the side walls are in the layer plane for the stall load. The bay prints panel down with its shelves upright. The wall stand prints as used; its posts are loaded across the layers by a knock, which is why the rods and tie bars share that load. If the motor pad gets warm in the bench test, print the tower in PETG.

## Assembly

1. Press two LM8LUU bushings into each carriage. Melt the M3 inserts into the carriage bosses (8) and the plate lugs (8).
2. Screw the room stand and the wall stand to the board with the layout A setting gauge on the rails. On the bench, screw the bench ramp behind the wall stand. Fit the six switches and the break-beam pairs.
3. Put both plates on their stands (they go in under the level of the rod blocks).
4. Fit the two 625 bearings on their posts and the motor under the tower deck. Lower the tower over the room plate and screw it down through the holes in the deck.
5. Hold the room carriage and the wall carriage in place, the wall rack through the tunnel of the room carriage. Push each rod in from the back of the tower: through the tower block, the room carriage, a collar, the wall carriage and into the wall post. Lock each rod with an M3 screw from above at both ends. Fit the two tie bars. Both carriages must slide freely end to end by hand.
6. Push both carriages back to their end blocks (HOME). Put the steel collar in the pinion hub, lower the pinion hub down onto the shaft between the two racks, and tighten the collar screw on the shaft flat from the back of the tower. Check with a rule that both carriages are the same distance from the track centre within 0.3.
7. Drop the four pins through the carriage bosses into the plate lugs. With the carriages at HOME and each plate at its HOME position (room plate tip {N["home_room_tip"]:.1f} and wall plate tip {abs(N["home_wall_tip"]):.1f} from the track centre: outline gauge and a 3.0 spacer at the fingers), tighten the eight boss set screws and the eight lug set screws.
8. Push the plates closed by hand to {N["hard_stops"][1]:.1f}: slide each collar against the housings and tighten it. The plate tips must be {N["tip_gap_hard_stop"]:.1f} apart.
9. With a car at the station, set each of the four hold-down screws 0.5 above the car side rail with a feeler.
10. Screw the bay behind the tower (two M3 into the tower, three wood screws). Fit the fan, the board and the terminal strip. Tie the wall side leads along the tie bars at every notch.
11. Wire as the table in the script header. Run `switches()` and work every switch and beam by hand before the motor is plugged in.

Moving to the train shelf: unplug, push the plates closed by hand to reach the wall stand screws, take out the {ws - 4} wood screws of the unit, and lift it in two pieces if needed (the rods pull out from the back of the tower after the bay is off). Set it on the shelf with the setting gauge again.

## Bench test plan: try to make it fail

The bench jig is this unit on a flat board with a length of track and the bench ramp. Do these in order. Each names the failure it tries to cause and what must happen. Stop at the first surprise.

1. Outline. Outline gauge and the tallest and widest stock through the station by hand, plates at HOME: nothing may touch the rods, racks, tie bars, pins or switches.
2. Switch map. Motor unplugged. Move the plates by hand through the stroke. HOME must open by about 1.0 and IN must close by about 8.5 on the same plate only. Pull each connector in turn: the input must read not made.
3. Free running. Carriages by hand end to end with the pinion off: no tight spot. A tight spot means the rods are not parallel: loosen the wall stand, let it settle, tighten.
4. Direction. `first_run()` with no can and no car. Then swap `FORWARD` on purpose and run `recover()` from mid travel: it must report WRONG DIRECTION or PLATES NOT HOME, not close.
5. Current, by scale. `close_to(6, IRUN_APPROACH)` with a kitchen scale edge-on between the plate tips at travel 5: expect about {JA:.0f} N ({JA / 9.81:.1f} kgf). Repeat with `IRUN_LIFT` after travel 9: set the Vref trimmer until it reads about {JL:.0f} N. If both readings are the same the UART write is not arriving.
6. Stall at full current on both hard stops, 10 s each, trimmer at maximum: no cracked part, no slipped pin or collar, pinion still tight, tower screws still tight. Then set the trimmer back.
7. Loose collar. Loosen one rod collar and run to the hard stop: the plates must still stop {N["tip_gap_hard_stop"]:.1f} apart. Retighten.
8. Loose pinion. Back the pinion collar screw off. `deliver()` must report PLATE NOT FOLLOWING. Retighten.
9. Out of step. Refit the pinion with one rack a tooth off (4.7) on purpose: `recover()` or `deliver()` must report PLATES OUT OF STEP or PLATES NOT HOME. Put it back and check with a rule.
10. Stuck switch. Tape each HOME switch closed in turn: PLATE NOT FOLLOWING. Tape each IN switch closed: SWITCH FAULT at rest. Unplug each IN switch: PLATES OUT OF STEP at the low current.
11. Knock. Push the top of the tower and of each wall post along the track and across it with a 2 kg spring scale: no movement at the screws, and the carriages still run free.
12. Give. Block one plate with a wood block at travel 20, dial gauge or feeler on the plate edge, stall at the lift current: the edge should move less than about {st["total_lift"] * JL:.2f}; at full current less than 0.5. This is the figure the model is least sure of.
13. Overhead clearance. Lift a full can slowly (`close_to(27)`) and look under the racks: about {og:.0f} should be clear. Repeat with the largest can to be used.
14. Car off centre. Move both stands together 1.0, 2.0 and 3.0 off the track centre each way and reset the plates. Watch the wheels: none may leave the rail.
15. Skewed can: 3 degrees and then 5. Car 6 and then 10 out along the track. Watch the can ends at the open length behind the wall plate cheeks.
16. Cans: full, empty, half full, wet, dented on the side, one with a ring pull standing up. 20 cycles each.
17. Tall can and no can. Tall: LIFTER JAM at the low current, can undamaged. No can: nothing moves.
18. Objects: a pencil across the rails between the plates, a derailed car leaning on a plate, a rag. Each must end with the plates HOME and a fault, with nothing broken.
19. Hand: a rolled towel in place of a finger between a plate edge and the can during the lift, and between a carriage and a collar. Judge the squeeze at {JL:.0f} N before trusting it near hands.
20. Power loss: pull the 24 V at travel 12, 18, 24 and 27 with a full can, then with a wet can. The can must stay up or settle back on the car. Power up: `recover()` must open and report.
21. Reset in mid lift. Measure the TRAIN OK pin during reset. Interlock: with a meter on the hard-wired loop, move each plate 1.5 in by hand: the loop must be open.
22. Beams: leave a can at the stop and call `deliver()`: nothing moves. Block and unblock each beam with a card during a cycle. Confirm beam 1 reads clear with the plates at HOME and at CLOSED and no can.
23. STOP during the approach, the lift and the opening.
24. Heat: put a cardboard box the size of the shell over the unit, open on the wall side only. 50 cycles back to back with the fan on, a thermometer at board 1 and at the motor pad. Repeat with the fan unplugged.
25. Endurance: 500 cycles, then check every set screw mark, both collars, and the play of each plate.
26. Light: in a dark room with the board powered, look into both track openings and at the room face of the box: no board light should show.

## Checks

{npass} of {nall} pass. Layout P2: {sum(c["ok"] for c in J2["checks"])} of {len(J2["checks"])}. Layout P: {sum(c["ok"] for c in NP["checks"])} of {len(NP["checks"])}. The P2 checks are reused; the checks on slots and on depth under the board are replaced, and the checks on the frame, the fit on the shelf, the shell and the electronics bay are new.

| # | Check | Result | Detail |
|---|---|---|---|
{chk}

## Residual risks

1. A train taller than the assumed 45 x 80 outline would meet the wall carriage housings ({80.0 + N["outline_gaps"]["wall_carriage"]:.0f} above the rail at the wall edge of the outline) or the rods ({hh["rods"] - 4:.0f}). The outline is an estimate.
2. The stall lag ({st["stall_lag_with_tower"]:.2f}) is only just inside 0.5 and depends on estimated bushing and tooth stiffness.
3. The can passes {og:.1f} under the racks ({og - 1.5:.1f} with tolerance). A larger can is not covered.
4. There is an open length of {fo["bench"]:.0f} (bench) or {fo["installed"]:.0f} (installed) in the fence line behind the wall plate cheeks. P2 did not have it.
5. A hand between the plates is limited to {JA:.0f} N up to travel {N["phase_switch_travel"]:.1f} and {JL:.0f} N in the lift. P3 adds pinch points over the track: between each carriage and its collar, and at the pinion. The shell covers them in use; on the bench they are open.
6. The gap to the gondola is {inst["gaps"]["gondola"]:.1f} and to the signal bridge legs {inst["gaps"]["bridge_legs"]:.1f}: small, and they depend on the track being {inst["track_from_wall"]:.0f} from the wall.
7. The lug set screws of the wall plate are {82.8 - 65.0:.0f} from the bridge legs when installed: short key only.
8. The fan is not monitored and the bay temperature is not sensed.
9. Everything listed in the FMEA column "What remains".

## What is still not verified

1. Nothing is printed, built or run. A pass above is a model result.
2. Estimates the result depends on: flange height 0.64, wheel and axle play, car and side rail sizes, strip height, train outline 45 x 80, motor holding torque 0.59 N.m and detent torque, friction 0.3, PLA strength 45 and 22 MPa, steel 450 MPa, ball bushing stiffness 5000 N per mm for each ball set, bushing play 0.01, bushing moment rating, tooth give 0.002 mm per N, wood screw pull-out 500 N, motor length 40, tall can 157, empty can 15 g, board part height 22, USB plug space 35, fan hub.
3. The gondola and signal bridge geometry is read from `../sensor_housings/housings.py` as it is today; the shelf notch at the gondola is assumed.
4. Switch geometry: cam height 3.5 and 0.7 between cam and switch body come from the layout A switch model. The IN switches are now worked from the hinge end of the lever; the travel at which a real switch makes will differ and the pedestal holes may need slotting.
5. Rev H board: not built. Pin facts are from its README and `board.py`. Not checked: UART1 on GP43 while the console may also use that pin; TRAIN OK level during reset; 5 V supply for the second break-beam pair; break-beam output polarity; the JP3 change; where the USB socket and the tall parts are on the board.
6. The current settings in newtons are estimates from the holding torque.
7. Bushing press fit in PLA, heat-set inserts and set screws holding on hardened pins: sizes are nominal. A ground flat on each pin under the set screws would hold better.
8. Rod alignment: the two rods are held by two separate prints (tower and wall stand) on plywood. Parallelism depends on the setting and on a flat board; the model takes it as exact.
9. Stresses are static. No fatigue or creep calculation was made. No heat calculation was made.
10. The scenery shell is not designed: only its inside size and the rule for its openings. The shell in the 3D views is a stand-in shape.
11. Beam 2 on the gondola, and the train controller side of the interlock, are not designed here.
12. Slim cans, bottles and cans more than 3 degrees or 3.0 out of position are outside what was checked.

## Questions for the owner

1. Is {hh["room_carriage"]:.0f} above the rail acceptable under the mountain, and a shell about {ov["shell_inside"][0] + 6:.0f} x {ov["shell_inside"][1] + 6:.0f} x {ov["shell_inside"][2] + 3:.0f} outside (layout P was 250 x 210 x 120)?
2. What is the tallest and widest stock on the layout? The lowest part over the outline is {80.0 + N["outline_gaps"]["wall_carriage"]:.0f} above the rail and the rods are {hh["rods"] - 4:.0f}.
3. Can the shell lift off, or should it have a loose panel on the room face for the bay?
4. Can the track move to about {N["low_guides"]["track_needed"]:.0f} from the wall? That would allow low guides on each side and nothing over the track.
5. Rev H board: where are the USB socket and the tallest parts, and how tall are they with the modules in their sockets?
6. What will hold the train: can the train controller take a dry contact loop and a 5 V TRAIN OK signal, and require both?
7. Is the fan output running all the time (JP3 change for IN5) acceptable for the bay fan?
8. Motor data sheet: rated current, holding and detent torque, length.
9. Measured flange height and side rail size of the real car.
10. Which cans must it take: 355 mL only, or tall and slim cans as well?
"""
bad = [w for w in ("\u2014", "\u2013", "carry", "carri", "fail proof design") if w in R.replace("carriage", "").replace("Carriage", "")]
assert not bad, bad
R = R.replace("(EST)", "(est.)").replace(" EST)", " est.)").replace("EST hub", "est. hub")
open(os.path.join(HERE, "README.md"), "w", encoding="utf-8").write(R)
print("README.md %d lines, fmea.csv %d rows" % (R.count("\n"), len(F)))
