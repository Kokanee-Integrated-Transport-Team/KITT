"""Facts for the assembly guide, read from the copied P3 model (_src). Writes measure.json in this folder only.
Run: py -B measure.py"""
import sys, os, io, json, math, contextlib
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
for p in ("pusher_test_p3", "pusher_test", "pusher_test_g", "pusher_test_gk", "sensor_housings"): sys.path.insert(0, HERE + "/_src/" + p)
with contextlib.redirect_stdout(io.StringIO()):
    import make_train_lifter_p3 as P
A, M = P.A, P.M
box, rod_x, rod_z, gap, vol = P.box, P.rod_x, P.rod_z, P.gap, P.vol
out = {}
def R(k, v, note=""):
    out[k] = dict(value=v, note=note); print("%-44s %s   %s" % (k, v, note))

bb = lambda m: [round(float(v), 2) for v in m.bounding_box()]
R("board_top_z", P.TABLE, "rail top is z = 0; track height is an estimate in the model")
R("rod_x", list(P.ROD_X), "x of the two ends")
R("rod_length", P.ROD_X[1] - P.ROD_X[0])
R("rod_y", [-P.ROD_Y, P.ROD_Y], "spacing %.0f centre to centre" % (2 * P.ROD_Y))
R("rod_z_above_rail", P.ZROD, "above the board %.0f" % (P.ZROD - P.TABLE))
R("tower_block_x", list(P.TBLK_X), "rod inside the block from %.0f to %.0f = %.0f; rod end %.0f inside the back face" % (P.TBLK_X[0], P.ROD_X[1], P.ROD_X[1] - P.TBLK_X[0], P.TBLK_X[1] - P.ROD_X[1]))
R("wall_post_x", list(P.WP_X), "blind bore from %.0f; rod in the post %.0f; wall left behind the rod end %.0f" % (P.WP_X[0] + 2, P.WP_X[1] - P.ROD_X[0], P.ROD_X[0] - P.WP_X[0]))
R("free_span_between_supports", P.TBLK_X[0] - P.WP_X[1])
R("lock_screw_x", [P.TBLK_X[0] + 8.0, (P.WP_X[0] + P.WP_X[1]) / 2], "M3 from above, hole 2.5, from the block top z %.0f down to the rod" % P.HOUS_Z[1])
R("room_housing_x_home", list(P.HR_X)); R("wall_housing_x_home", list(P.HW_X))
R("collar_x", list(P.COLLAR_X), "8 wide, outside %.0f" % (2 * P.COLLAR_RO))
R("bushing_bore_dia", 2 * (P.BRG_R + 0.1), "LM8LUU is 15 outside, 45 long; housing 45 long")
R("rod_bore_dia", 2 * (P.ROD_R + 0.1))
R("tmax_tmin", [P.TMAX, P.TMIN], "hard stops: travel from HOME")
# rods: do they touch anything they should not, at HOME and CLOSED
for t in (0.0, P.STROKE):
    fixed = P.TOWER + P.WALL_STAND + P.ROOM_STAND + P.TIES
    R("rod_overlap_fixed_t%.0f" % t, round(vol(P.RODS, fixed), 3), "mm3 shared with tower, stands, tie bars")
    R("rod_overlap_carriages_t%.0f" % t, round(vol(P.RODS, P.r_at(t, P.CARR_R) + P.w_at(t, P.CARR_W)), 3))
    R("collar_gap_room_housing_t%.1f" % t, round(gap(P.COLLARS, P.r_at(t, P.CARR_R)), 2)); R("collar_gap_wall_housing_t%.1f" % t, round(gap(P.COLLARS, P.w_at(t, P.CARR_W)), 2))
# rod sticks out of the envelope of the printed parts?
R("tower_bbox", bb(P.TOWER)); R("wall_stand_bbox", bb(P.WALL_STAND)); R("room_stand_bbox", bb(P.ROOM_STAND)); R("carr_r_bbox", bb(P.CARR_R)); R("carr_w_bbox", bb(P.CARR_W))
R("room_plate_bbox", bb(P.ROOM_PLATE)); R("wall_plate_bbox", bb(P.WALL_PLATE)); R("tie_bbox", bb(P.TIE)); R("ramp_bbox", bb(P.BENCH_RAMP)); R("pinion_bbox", bb(P.PINION)); R("motor_bbox", bb(P.MOTOR))
R("rollers_bbox", bb(P.ROLLERS)); R("pins_room_bbox", bb(P.pins(1))); R("gauge_bbox", bb(P.GAUGE)); R("ogauge_bbox", bb(P.OGAUGE))
# pinion
hub = rod_z(9.0, P.XP, 0, P.RACK_Z[0] - 8.0, P.RACK_Z[0])           # hub below the gear, as pinion_local (radius 9, 8 tall)
racks = P.CARR_R + P.CARR_W
R("pinion_hub_z", [P.RACK_Z[0] - 8.0, P.RACK_Z[0]], "gear z %.0f to %.0f; motor pad top %.0f; shaft top %.0f" % (P.RACK_Z[0], P.RACK_Z[0] + P.FACE, P.ZPAD, P.ZD0 + P.SHAFT_L))
hub_pass = rod_z(9.0, P.XP, 0, P.RACK_Z[0], P.RACK_Z[1])            # the hub while it is lowered past the racks
R("hub_passing_racks_overlap_mm3", round(vol(hub_pass, racks), 3), "hub 18 dia lowered between the rack teeth at HOME")
R("hub_passing_racks_gap", round(gap(hub_pass, racks, 10), 3))
R("rack_tip_y", P.RACK_Y[0], "tooth tips of each rack from the pinion axis; hub radius 9.0")
R("pinion_overlap_racks_home", round(vol(P.pinion(0), racks), 3))
R("collar_pocket", dict(depth=P.COLLAR_W + 0.2, dia=2 * (P.COLLAR_R + 0.15), screw_hole_from_hub_end=P.COLLAR_W / 2 + 0.2, screw_hole_dia=3.2), "pinion hub, hub end faces the motor")
R("hub_end_to_motor_pad", P.RACK_Z[0] - 8.0 - P.ZPAD)
R("roller_y", P.YROLL, "625 bearing axis from the pinion axis, z %.1f to %.1f, post top %.1f" % (P.ROLL_Z[0], P.ROLL_Z[1], P.ROLL_Z[0] - 0.3))
R("roller_gap_racks", [round(gap(P.ROLLERS, P.CARR_R), 3), round(gap(P.ROLLERS, P.CARR_W), 3)])
# carriages lowered from above: do they clear the fixed parts and the plates on the way down (no rods, no pinion)
fixed0 = P.TOWER + P.WALL_STAND + P.ROOM_STAND + P.ROLLERS + P.MOTOR + P.ROOM_PLATE + P.WALL_PLATE
for nm, c in (("wall", P.CARR_W), ("room", P.CARR_R)):
    worst = max(vol(c.translate((0, 0, float(dz))), fixed0) for dz in range(0, 61, 4))
    R("lower_%s_carriage_overlap_mm3" % nm, round(worst, 3), "largest overlap while lowered 60 straight down to place, with both plates, bearings and motor fitted")
worst = max(vol(P.CARR_R.translate((0, 0, float(dz))), P.CARR_W) for dz in range(0, 61, 4))
R("lower_room_over_wall_overlap_mm3", round(worst, 3), "room carriage lowered over the wall rack (tunnel open below)")
worst = max(vol(P.CARR_W.translate((0, 0, float(dz))), P.CARR_R) for dz in range(0, 61, 4))
R("lower_wall_after_room_overlap_mm3", round(worst, 3), "wall carriage lowered with the room carriage already in place")
R("tunnel", dict(y=list(P.TUN_Y), z_top=P.RACK_Z[1] + 1.0, beam_top=P.BEAMR_Z[1]), "tunnel in the room carriage beam, open below")
R("room_housing_under_z", P.HOUS_Z[0], "tower deck top %.0f: packer %.0f under each room housing" % (P.ZD1, P.HOUS_Z[0] - P.ZD1))
# tower lowered over the room plate and stand
worst = max(vol(P.TOWER.translate((0, 0, float(dz))), P.ROOM_STAND + P.ROOM_PLATE) for dz in range(0, 101, 5))
R("lower_tower_overlap_mm3", round(worst, 3), "tower lowered straight down over the room stand and room plate")
R("tower_overlap_motor", round(vol(P.TOWER, P.MOTOR), 3)); R("tower_ears", P.TW_EARS)
R("carriage_r_over_tower_ear_holes", round(gap(P.CARR_R, rod_z(4.5, 90.0, 74.5, P.ZD1, P.ZD1 + 60), 10), 2), "0 = the room carriage at HOME covers the front screwdriver holes")
# plates under the tower: can the room plate go in after the tower
R("room_plate_top_z", bb(P.ROOM_PLATE)[5], "tower deck underside %.0f" % P.ZD0)
# pins
R("pin", dict(dia=2 * P.PIN_R, length=P.PIN_L, z=[P.PIN_Z0, P.PIN_Z0 + P.PIN_L], x=P.PIN_X, y=P.PIN_Y), "boss bore from z %.0f up; lug bore %.0f to %.0f" % (P.BOSS_Z0, P.BOT, P.LUG_TOP))
R("pin_top_vs_carriage_top", [P.PIN_Z0 + P.PIN_L, P.HOUS_Z[1], P.BEAMR_Z[1]], "pin top, wall carriage top, room carriage top")
R("insert_hole_dia", 4.0, "carriage bosses z 66 and 80, from the track side; plate lugs z 24 and 33, from the rear")
R("holddown", dict(x_from_tip=M.SCREW_BACK, hole=2.5, z=list(P.FING_Z)))
R("tie", dict(x=[P.WP_X[0], P.TBLK_X[0] + 20.0], y=list(P.TIE_Y), z=list(P.TIE_Z), screws_x=[(P.WP_X[0] + P.WP_X[1]) / 2, P.TBLK_X[0] + 12.0]))
R("tie_overlap", round(vol(P.TIES, P.TOWER + P.WALL_STAND), 3)); R("tie_gap_carriages", round(gap(P.TIES, P.CARR_R + P.CARR_W, 10), 2))
R("switches", {k: bb(v) for k, v in P.SWITCHES.items()}); R("sw_hole_dia", 2.0)
R("beam1", dict(emitter_post=[44, -109], receiver_post=[-44, 109], z=P.BEAM_ZC)); R("beam2", dict(x=P.REST_X, z=round(P.ZB2, 2)))
R("ears", dict(tower=list(P.TW_EARS), room_stand=[(46, 50), (46, -50), (75, 46), (75, -46)], wall_stand=[(-46, 50), (-46, -50), (-68, 85), (-68, -85)]))
R("home_tips", dict(room=round(P.FR, 2), wall=round(P.FW, 2), closed_gap=round(P.FR - P.FW - 2 * P.STROKE, 2), gap_at_31=round(P.FR - P.FW - 62.0, 2)))
R("can", dict(r=A.CAN_R, L=A.CAN_L, cz=A.CZ)); R("car", dict(w=A.CAR_W, L=A.CAR_L, deck=A.DECK))
R("stroke", dict(stroke=P.STROKE, touch=M.T_TOUCH, roll_over=round(M.roll_over()[0], 2)))
R("motor", dict(nema=P.NEMA, length=P.MOTOR_L, face_z=P.ZD0, pad_top=P.ZPAD, shaft_top=P.ZD0 + P.SHAFT_L, holes=A.NEMA_HOLES, counterbore_depth=1.8))
R("overall_fixed", bb(P.TOWER + P.WALL_STAND + P.ROOM_STAND + P.TIES + P.CARR_R + P.CARR_W))
json.dump(out, open(HERE + "/measure.json", "w"), indent=1, default=str)
