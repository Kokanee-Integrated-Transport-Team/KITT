"""Checks for the wall basket lift. Prints pass or fail and writes check_result_lift.json.
Run: py check_lift.py
Every figure is a calculation from lift_design.py. Nothing is measured or tested."""
import json
import os
import lift_design as L

HERE = os.path.dirname(os.path.abspath(__file__))
n = L.numbers()
res = []


def chk(name, ok, value, limit, note=""):
    res.append(dict(check=name, result="PASS" if ok else "FAIL", value=value, limit=limit, note=note))
    print("%-4s %-58s %s  (limit %s) %s" % ("PASS" if ok else "FAIL", name, value, limit, note))


# 1 travel in the rail length
need = L.PLATE + L.TRAVEL + 2 * (L.BACKOFF + L.SW_TRIP) + 2 * L.PAD
chk("Travel fits one 1500 rail", need <= L.RAIL_LEN, "%.0f needed of %.0f, spare %.0f" % (need, L.RAIL_LEN, L.RAIL_LEN - need),
    "needed <= rail length", "plate 125 + travel 1350 + 6 over-travel each end + 2 pad each end; the spare is the bottom stop bar")
chk("Plate travel between the stop pads", n["plate_travel_available"] >= n["plate_travel_needed"],
    "%.0f available, %.0f needed" % (n["plate_travel_available"], n["plate_travel_needed"]), "available >= needed")
chk("One 1500 screw reaches from coupler to top collar", n["screw_needed"] <= L.SCREW_LEN, "%.1f needed" % n["screw_needed"], "<= 1500",
    "bearings are inside the rail ends, not on end plates")
chk("Wheels stay on the rail at both hard stops",
    (L.STOP_TOP - L.PLATE / 2 + L.WHEEL_Z + L.WHEEL_OD / 2 <= L.ZT) and (L.STOP_BOT + L.PLATE / 2 - L.WHEEL_Z - L.WHEEL_OD / 2 >= L.ZB),
    "top wheel edge %.1f, rail end %.1f; bottom wheel edge %.1f, rail end %.1f" % (
        L.STOP_TOP - L.PLATE / 2 + L.WHEEL_Z + L.WHEEL_OD / 2, L.ZT, L.STOP_BOT + L.PLATE / 2 - L.WHEEL_Z - L.WHEEL_OD / 2, L.ZB), "inside the rail ends")
chk("Motor clears the wall with the rail on the wall face", L.X_AXIS - L.MOTOR_SQ / 2 > 3, "%.1f gap" % (L.X_AXIS - L.MOTOR_SQ / 2), "> 3")
chk("Pick-up height", abs(n["pick_floor"] - L.PICKUP_NOM) <= 25, "basket floor %.0f, can centre %.0f" % (n["pick_floor"], n["pick_can_centre"]), "floor within 25 of 1050")

# 2 wheel loads
chk("Wheel load from the basket overhang", n["wheel_axial_margin"] >= 4,
    "%.2f N.m, %.1f N along each axle, margin %.0f" % (n["M_overhang"], n["F_wheel_axial"], n["wheel_axial_margin"]),
    "margin >= 4 on %.0f N static axial rating" % L.WHEEL_AXIAL_N, "rating is for the polycarbonate wheel; POM wheel rating not verified; wheel rows 100 apart (est.)")

# 3 critical speed
chk("Screw running speed against critical speed", n["speed_ratio"] <= 0.8,
    "%.0f rpm run, %.0f rpm critical, ratio %.2f" % (L.RPM, n["crit_rpm"], n["speed_ratio"]), "ratio <= 0.80",
    "both ends simply held in one bearing, %.0f between bearings, root diameter %.1f (est.)" % (n["L_between_bearings"], L.SCREW_D3))

# 4 torque
chk("Lift torque against motor torque at the run current", n["torque_margin"] >= 2,
    "%.0f mN.m needed, %.0f mN.m usable at %.1f A RMS, margin %.1f" % (n["T_lift"] * 1000, n["T_usable"] * 1000, L.I_RUN, n["torque_margin"]),
    "margin >= 2", "usable = half of the holding torque at that current (est.); friction 0.15 (est.)")

# 5 back-drive
chk("Back-drive against detent torque, power off", n["detent_margin"] >= 1.5,
    "%.1f mN.m back-drive, %.0f mN.m detent plus %.0f friction, margin %.1f" % (n["T_backdrive"] * 1000, L.MOTOR_DETENT * 1000, L.T_FRICTION * 1000, n["detent_margin"]),
    "margin >= 1.5", "detent torque is an assumed 15 mN.m, not on the motor drawing: NOT VERIFIED, bench test needed")

# 6 stall on a hard stop
chk("Stall force on a hard stop at the run current", n["F_stall_run"] <= 300,
    "%.0f N at %.1f A, %.0f N at %.1f A homing, %.0f N at full current" % (n["F_stall_run"], L.I_RUN, n["F_stall_home"], L.I_HOME, n["F_stall_full"]),
    "<= 300 N (two M5 T-nuts, friction grip, est.)", "screw is in tension for a stall at either end (collars outside both bearings)")

# 7 printed parts on the bed
for name, mat, size, mass in L.PRINTED:
    s = sorted(size)
    chk("Bed fit: " + name.split(" (")[0], s[2] <= L.BED and s[1] <= L.BED, "%g x %g x %g" % size, "256 x 256", "%s, about %d g (est.)" % (mat, mass))

# 8 overlap at five positions
positions = [("top working", L.ZC_TOP), ("top hard stop", L.STOP_TOP - L.PLATE / 2), ("mid travel", (L.ZC_TOP + L.ZC_BOT) / 2),
             ("bottom working", L.ZC_BOT), ("bottom hard stop", L.STOP_BOT + L.PLATE / 2)]
tight = {}
for pname, zc in positions:
    B = L.boxes(zc)
    bad = []
    for i in range(len(B)):
        for j in range(i + 1, len(B)):
            a, b = B[i], B[j]
            if a[1] == "fixed" and b[1] == "fixed" and pname != "top working":
                continue
            if L.allowed(a[0], b[0]):
                continue
            ov = [min(a[k][1], b[k][1]) - max(a[k][0], b[k][0]) for k in (3, 4, 5)]
            if min(ov) > 0.01:
                bad.append("%s / %s (%.1f)" % (a[0], b[0], min(ov)))
            elif a[1] != b[1]:
                # gap between a fixed part and a cart part that overlap in the other two directions
                pos = [o for o in ov if o > 0.01]
                if len(pos) == 2:
                    gap = -min(ov)
                    key = "%s / %s" % (a[0], b[0])
                    if gap < 8 and (key not in tight or gap < tight[key][0]):
                        tight[key] = (round(gap, 2), pname)
    for name, grp, kind, x, y, z in B:
        if x[0] < -0.01:
            bad.append("%s is inside the wall" % name)
    chk("No overlap at " + pname, not bad, "none" if not bad else "; ".join(bad[:6]), "no overlap", "%d parts as boxes" % len(B))

print("\nTightest gaps between a fixed part and a cart part (under 8):")
for k, v in sorted(tight.items(), key=lambda kv: kv[1][0]):
    print("  %5.2f  %-52s at %s" % (v[0], k, v[1]))

page, rng, est, tot = L.parts_total()
out = dict(
    status="NOT VERIFIED: calculation only, nothing built or tested",
    checks=res, passed=sum(r["result"] == "PASS" for r in res), failed=sum(r["result"] == "FAIL" for r in res),
    numbers={k: round(v, 4) for k, v in n.items()},
    heights=dict(rail_bottom=L.ZB, rail_top=L.ZT, top_of_lift=L.ZT + 10, motor_bottom=L.Z_MOTOR_BOT, plate_centre_top=L.ZC_TOP,
                 plate_centre_bottom=L.ZC_BOT, stop_top=L.STOP_TOP, stop_bottom=L.STOP_BOT),
    tightest_gaps={k: dict(gap=v[0], at=v[1]) for k, v in tight.items()},
    parts_total_cad=dict(prices_read_on_a_page=round(page, 2), top_of_a_page_price_range=round(rng, 2), estimates=round(est, 2), total=round(tot, 2)),
    track_centre_from_wall=L.XT_NEW,
    assumptions=[
        "Motor on hand is the 59 N.cm, 2.0 A, 48 long type (StepperOnline 17HS19-2004S1 drawing). Detent torque 15 mN.m assumed.",
        "C-beam pocket 40 wide x 20 deep, slots 6 x 6, wheel columns 100.6 apart, wheel rows 100 apart: standard parts, not verified from a drawing.",
        "Screw root diameter 5.5 from the ISO 2904 formula. Both ends simply held.",
        "Friction 0.15 steel on POM. Other friction 5 mN.m.",
        "Usable torque at speed is half the holding torque at the set current.",
        "Masses: basket 0.25, hanger 0.04, wheels 0.05, cart hardware 0.05, nut 0.03 kg (est.); plate 0.232 kg (seller page); can 0.39 kg.",
        "Switch trips 3 before the stop pad; working position is 3 before the trip point.",
        "Parts are checked as boxes. Fasteners, wiring, the wheel V shape and the guard sides are not in the overlap check.",
    ])
with open(os.path.join(HERE, "check_result_lift.json"), "w") as f:
    json.dump(out, f, indent=1)
print("\n%d passed, %d failed. Parts total $%.2f CAD (page $%.2f, range $%.2f, estimates $%.2f)" % (out["passed"], out["failed"], tot, page, rng, est))
