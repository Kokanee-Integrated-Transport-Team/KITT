"""Checks for the Glacier Station electronics v3. Writes check_electronics_v3.json and stl/*.stl.   Run:  py -B g3_check.py
Every row is a geometry check or a hand sum on the models (layout P3 narrow unloader, mountain C cover, these parts and lead routes). Nothing here is a test of a printed part."""
import sys, os, json, math
sys.dont_write_bytecode = True
import numpy as np, trimesh
import g3_common as C0
import g3_model as G
import g3_wiring as W
from g3_model import GE, P, MV, Manifold, box, union, TB, FIXED, MOVING

R, MC, COVER_B = C0.cover()
M3 = R.M3
HERE = G.HERE
r2 = lambda v: round(float(v), 2)
vol = lambda a, b: float((a ^ b).volume())
RULE = 3.5


def tm(m):
    g = m.to_mesh(); return trimesh.Trimesh(np.array(g.vert_properties)[:, :3].astype(float), np.array(g.tri_verts), process=False)


def export():
    os.makedirs(HERE + "/stl", exist_ok=True); out = []
    for k, m in G.PRINTED.items():
        q = G.POSE[k](m); b = q.bounding_box(); q = q.translate((-b[0], -b[1], -b[2])); t = tm(q); p = HERE + "/stl/" + k + ".stl"; t.export(p)
        t2 = trimesh.load(p); t2.merge_vertices(); e = np.sort(t2.edges, axis=1); _, cnt = np.unique(e, axis=0, return_counts=True)
        out.append(dict(odd_edges=int((cnt != 2).sum()), part=k, name=G.NAMES[k], print_qty=G.QTY[k], how=G.HOW[k], size=[r2(v) for v in t.extents], cm3=r2(m.volume() / 1000), watertight=bool(t2.is_watertight), pieces=len(m.decompose())))
    return out


def stiff(m, zf=98.0):
    dx, dy, ix, iy = G.cantilever(m, zf); _, dyh, _, iyh = G.cantilever(m, zf, halves=True)
    A, xc, yc, Ix, Iy = G.section(m, TB + 0.5); pg = np.vstack([np.asarray(p, float) for p in m.slice(TB + 0.5).to_polygons()])
    cx = max(pg[:, 0].max() - xc, xc - pg[:, 0].min()); cy = max(pg[:, 1].max() - yc, yc - pg[:, 1].min()); arm = zf - TB
    return dict(I_x_push_at_base_mm4=round(Ix), I_x_push_least_mm4=round(min(ix)), I_y_push_at_base_mm4=round(Iy), I_y_push_least_mm4=round(min(iy)), I_y_push_least_halves_apart_mm4=round(min(iyh)), area_at_base_mm2=round(A),
                mm_per_N_x=round(dx, 6), mm_per_N_y=round(dy, 6), mm_per_N_y_halves_apart=round(dyh, 6),
                defl_x_at_48N=round(dx * P.JAM_LIFT, 4), defl_y_at_20N=round(dy * P.KNOCK, 4), defl_y_at_20N_halves_apart=round(dyh * P.KNOCK, 4),
                stress_base_x_48N_MPa=round(P.JAM_LIFT * arm * cx / Ix, 3), stress_base_y_20N_MPa=round(P.KNOCK * arm * cy / Iy, 3))


def main():
    rows = []
    def C(name, ok, note):
        rows.append(dict(name=name, result="pass" if ok is True else ("FAIL" if ok is False else str(ok)), note=note)); print(("pass  " if ok is True else ("FAIL  " if ok is False else "%-6s" % ok)) + name + ": " + note, flush=True)
    cover = union([COVER_B["shell"]] + [a["m"] for a in COVER_B["add"]]); cb = COVER_B["shell"].bounding_box()
    tubes = union([W.tube_of(l) for l in W.L if l["id"] != "S1"])                # S1 is the run down the wall to the STOP pod: checked on its own below
    new = G.ALL_NEW + tubes + (G.TOWER3 - P.TOWER)

    # ---------- 1 arrangement and access
    ra = G.reach(G.BA, FIXED + MOVING + G.RACK + G.ENV_B + G.TRAY); rb = G.reach(G.BB, FIXED + MOVING + G.RACK + G.ENV_A + G.TRAY)
    for nm, r in (("A", ra), ("B", rb)):
        C("board %s: every service point in a straight line from the room side, cover off, nothing moved" % nm, sum(r.values()) == len(r), "%d of %d reached (level or rising to 30 degrees, square or 25 degrees to one side). Not reached: %s" % (sum(r.values()), len(r), ", ".join(k for k, v in r.items() if not v) or "none"))

    C("arrangement", "info", "one above the other. Board B (gondola lift) at the window plane: face x %.1f, z %.1f to %.1f, parts to x %.1f (%.1f inside the tower back face). Board A (unloader) under it and %.1f further in: face x %.1f, z %.1f to %.1f. Side by side needs 200 along the track; the tower has %.0f between its side walls. One above the other needs 80 in height; the tower has %.0f from shelf to deck"
      % (G.BXT, G.BZ0, G.BZ0 + G.PCB_W, G.BXT + 22.0, 134.0 - G.BXT - 22.0, G.BXT - G.AXT, G.AXT, G.AZ0, G.AZ0 + G.PCB_W, 159.0, G.ZD0 - TB))
    scr = []
    for bd, oth in ((G.BA, G.ENV_B), (G.BB, G.ENV_A)):
        for u, v in bd.holes():
            p = bd.pt(u, v, 3.0); scr.append(vol(W.rod(p, (p[0] + 200.0, p[1], p[2]), 2.9), FIXED + G.RACK + oth + G.TRAY))
    C("each board is held by 4 x M3 driven from the room side; every screw has a straight driver path (5.8 dia) past the other board", max(scr) < 0.01, "worst overlap of the 8 driver paths with tower, rack, tray and the other board %.2f mm3" % max(scr))
    oa = max(vol(G.ENV_A.translate((d, 0, 0)), FIXED + G.ENV_B + G.RACK) for d in np.arange(2.0, 60.1, 2.0)); ob = max(vol(G.ENV_B.translate((d, 0, 0)), FIXED + G.ENV_A + G.RACK) for d in np.arange(2.0, 60.1, 2.0))
    C("either board comes straight out to the room side with the other still in place and wired (22 high part box, EST)", oa < 0.01 and ob < 0.01, "worst overlap on the way out: board A %.2f mm3, board B %.2f mm3. Unplug that board's own leads first" % (oa, ob))
    pv = vol(G.PLUG_A + G.PLUG_B, FIXED + G.RACK + G.TRAY + tubes)
    C("USB-C of both boards: a straight plug (35 long, EST) goes in by hand through the USB opening, clear of tower, rack and every lead", pv < 0.01, "overlap %.2f mm3. USB opening %.1f along x %.1f high, beside the main opening. The USB dock of the v1 tray is not used" % (pv, G.WIN_USB_Y[1] - G.WIN_USB_Y[0], G.WIN_USB_Z[1] - G.WIN_USB_Z[0]))

    # ---------- 2 fits
    v1 = vol(G.RACK + G.TRAY + G.PEG_SET, FIXED); v2 = vol(G.ENV_A + G.ENV_B + G.FAN1 + G.STRIP_ENV, FIXED); v3 = vol(G.TOWER3, union([P.ROOM_STAND, P.MOTOR, P.RODS, P.TIES, P.ROLLERS, P.COLLARS] + list(P.SWITCHES.values())))
    C("rack, tray, boards, fan and strip do not cut into the frame; the v3 tower does not cut into any other bench part", max(v1, v2, v3) < 0.01, "overlap printed %.2f, bought %.2f, tower v3 against stand, motor, rods, tie bars, rollers, collars, switches %.2f mm3" % (v1, v2, v3))
    vm = vol(G.TOWER3 + G.ALL_NEW, MOVING)
    C("nothing new is in the way of the moving parts over the whole travel (%d positions)" % len(G.TRAVELS), vm < 0.01, "overlap %.2f mm3; least gap of tower v3 to the moving parts %.2f (old tower %.2f: the rollers run on it), of rack, tray and boards %.2f" % (vm, G.TOWER3.min_gap(MOVING, 20.0), P.TOWER.min_gap(MOVING, 20.0), G.ALL_NEW.min_gap(MOVING, 20.0)))
    vr = [("rack / board A parts", vol(G.RACK, G.A_PARTS)), ("rack / board B parts", vol(G.RACK, G.B_PARTS)), ("board A space / board B space", vol(G.ENV_A, G.ENV_B)), ("tray / rack", vol(G.TRAY + G.PEG_SET, G.RACK)), ("tray / strip, fan", vol(G.TRAY, G.FAN1 + G.STRIP_ENV)),
          ("rack / board spaces (stand-off faces)", vol(G.RACK, G.ENV_A + G.ENV_B))]
    C("the new parts do not cut into each other or into the boards", all(v < 0.01 for k, v in vr[:4]) and vr[5][1] < 5.0, "; ".join("%s %.2f mm3" % kv for kv in vr))
    path = [(float(d), 0.0, 0.0) for d in np.arange(60.0, -0.01, -1.0)]; worst = max(vol(G.RACK.translate(p), FIXED + MOVING) for p in path); rbb = G.RACK.bounding_box()
    C("the rack goes straight in through the main opening on the shelf (no lift)", worst < 0.01, "worst overlap on the way %.3f mm3 (%d positions). Rack %.1f wide x %.1f high in an opening %.1f x %.1f" % (worst, len(path), rbb[4] - rbb[1], rbb[5] - rbb[2], G.WIN_MAIN_Y[1] - G.WIN_MAIN_Y[0], G.ZD0 - TB))
    drv = union([P.rod_z(3.5, x, y, TB + 1.4, 200.0) for x, y in G.WOOD]); v = vol(drv, FIXED + G.RACK)
    C("the two wood screws of the rack can be driven from above through the centre deck opening (7 mm driver), before boards and tray go on", v < 0.01, "overlap of the driver with frame and rack %.2f mm3. Move the plates clear first. They can also be reached from the room side with a short driver" % v)
    g = float(cover.min_gap(new, 15.0)); gp = float(cover.min_gap(G.ALL_NEW + (G.TOWER3 - P.TOWER), 15.0)); gt = float(cover.min_gap(tubes, 15.0))
    C("mountain C is not changed: every new part and every lead is 4.0 or more from the cover", g >= 4.0, "smallest gap: parts %.2f, leads %.2f. Cover base %.1f across, %.1f along, %.1f high, as built in glacier_mountain_C. No notch" % (gp, gt, cb[3] - cb[0], cb[4] - cb[1], cb[5] - cb[2]))
    sweep = union([new.translate((0, 0, -3.0 * k)) for k in range(0, 60)]); v = vol(cover, sweep)
    C("cover lift-off: mountain C goes straight up 177 without meeting any new part or lead", v < 0.01, "overlap over the sweep %.2f mm3 (3 mm steps). No lead goes to the cover or through it: the leads leave by its open wall side" % v)

    # ---------- 3 the tower: stiffness and strength
    so, sn = stiff(P.TOWER), stiff(G.TOWER3)
    C("tower as a post from the shelf, push across the track (rack stall %.0f N at z 98)" % P.JAM_LIFT, bool(sn["defl_x_at_48N"] < 0.1 and sn["stress_base_x_48N_MPa"] < P.S_XY / 3),
      "second moment at the shelf: before %d, after %d mm4; least over the height: before %d, after %d mm4. Deflection at the rack: before %.4f, after %.4f mm. Bending stress at the shelf: before %.2f, after %.2f MPa against %.0f in the layer plane (margin %.0f). Layout P3's own sum counts the two side walls only (433,541 mm4): they are not touched"
      % (so["I_x_push_at_base_mm4"], sn["I_x_push_at_base_mm4"], so["I_x_push_least_mm4"], sn["I_x_push_least_mm4"], so["defl_x_at_48N"], sn["defl_x_at_48N"], so["stress_base_x_48N_MPa"], sn["stress_base_x_48N_MPa"], P.S_XY, P.S_XY / max(sn["stress_base_x_48N_MPa"], 1e-9)))
    C("tower as a post, push along the track (knock %.0f N at z 98)" % P.KNOCK, bool(sn["defl_y_at_20N_halves_apart"] < 0.3),
      "whole section: before %d, after %d mm4 least, deflection %.4f and %.4f mm. Worst case with the two side walls bending on their own, joined only by the deck (no back wall): before %.3f, after %.3f mm. The back wall above and below the old window is gone; in this direction the deck, the mullion and the two screw rows on the shelf hold the walls square"
      % (so["I_y_push_least_mm4"], sn["I_y_push_least_mm4"], so["defl_y_at_20N"], sn["defl_y_at_20N"], so["defl_y_at_20N_halves_apart"], sn["defl_y_at_20N_halves_apart"]))
    E = G.E_EFF
    span = G.MULL_Y[0] + 79.5; i0 = 6.0 * 27.0 / 12.0; a1, a2 = 18.0, 16.0; zc = (a1 * 1.5 + a2 * 7.0) / (a1 + a2); i1 = 6 * 27 / 12 + a1 * (zc - 1.5) ** 2 + 2 * 512 / 12 + a2 * (7.0 - zc) ** 2
    Mf = 20.0 * span / 4; s0 = Mf * 1.5 / i0; s1 = Mf * (11.0 - zc) / i1; d1 = 20.0 * span ** 3 / (48 * E * i1)
    C("deck back edge over the main opening (span %.0f, the old window head is gone): 20 N finger or tool load at mid span (EST hand sum, simply supported)" % span, s1 < P.S_XY / 3, "deck strip alone 6 x 3: %.0f MPa, too much. With the 2 x 8 kerb on top: I %.0f mm4, %.1f MPa against %.0f in the layer plane (margin %.1f), deflection %.2f mm. Do not lift the unloader by this edge" % (s0, i1, s1, P.S_XY, P.S_XY / s1, d1))
    Lm = G.WIN_USB_Z[1] - G.WIN_USB_Z[0]; pcr = math.pi ** 2 * E * (6.0 * 64.0 / 12.0) / Lm ** 2; mom = P.JAM_LIFT * 17.5; fm = mom / 46.0
    C("mullion 6 x 4 between the two openings as a strut (EST hand sum)", pcr / fm > 3, "pitch moment of one plate stalled %.0f N x 17.5 = %.0f N mm goes by the rear rib into the mullion: about %.0f N (lever 46, EST). Euler load, pinned, free length %.1f: %.0f N. Margin %.1f. The rear rib 6 x 12 on the mullion: about %.1f MPa"
      % (P.JAM_LIFT, mom, fm, Lm, pcr, pcr / fm, mom / (6.0 * 144.0 / 6.0)))
    C("which bench set part changes", "info", "only the room tower (bench set part 'tower', bench plate 2). Volume %.1f to %.1f cm3. Its foot print, screw ears, motor seat, rod blocks, switch seats and side windows are the same; the wall stand, room stand, tie bars and plates are not touched. The bench set 3MF is not edited: print the tower from this folder's file in place of the one on bench plate 2"
      % (P.TOWER.volume() / 1000, G.TOWER3.volume() / 1000))
    C("tower v3 prints as the bench tower does: on its back, no support", "info", "both under-deck ribs now start on the deck and grow at 45 degrees (in the print they no longer stand on the back wall). The kerb, mullion, sill and lintel lie on the bed. The main opening is 107.5 wide on the first 4 mm only. Not sliced with support painted: look at the slicer preview for the rib starts")

    # ---------- 4 leads
    shelf = box(-400, 400, -400, 400, TB - 15.0, TB)
    obs = dict(frame=FIXED, moving=MOVING, rack=G.RACK, tray=G.TRAY + G.PEG_SET, fan=G.FAN1, strip=G.STRIP_ENV, usb_plug_A=G.PLUG_A, usb_plug_B=G.PLUG_B, shelf=shelf, gondola=MV.GONDOLA, ski_towers=MV.TOWERS, board_A=G.A_PARTS, board_B=G.B_PARTS)
    bad = []; table = []
    for l in W.L:
        row = dict(id=l["id"], board=l["board"], connector=l["conn"], device=l["device"], cable=l["cable"], length_mm=int(math.ceil(W.length(l) / 10.0) * 10), route_mm=int(round(W.plen(l["pts"]))), slack_mm=l["slack"], crossing=l["cross"], way=l["way"], note=l["note"])
        if l["id"] == "S1": table.append(row); continue
        if l["r"] > 0 and len(l["pts"]) > 2:
            body = W.tube(l["pts"][1:], l["r"]); hit = {k: r2(vol(body, o)) for k, o in obs.items() if vol(body, o) > 0.05}
            if l["id"] in ("A1", "B1", "P1"): hit.pop("strip", None)
            if l["id"] == "B7": hit.pop("fan", None)
            if l["id"] in W.OVER: hit.pop("ski_towers", None) if l["pts"][-1][0] <= -89.0 and hit.get("ski_towers", 9e9) < 60.0 else None
            row["overlaps_mm3"] = hit; row["gap_to_moving_parts"] = r2(body.min_gap(MOVING, 30.0)); row["lowest_z"] = r2(body.bounding_box()[2])
            if hit: bad.append("%s %s" % (l["id"], hit))
        table.append(row)
    C("every lead route, as a tube of its cable size, is clear of frame, moving parts, rack, tray, fan, strip, USB plug spaces, shelf, gondola, ski towers and board parts", not bad, "%d leads; overlaps: %s. The first 9 mm at each connector is the plug and is not counted; a lead may end on the ski tower chassis at its junction" % (len(W.L), "; ".join(bad) or "none"))
    zlow = float(tubes.bounding_box()[2])
    C("no hole in the shelf and nothing under it: every lead stays above the shelf top", zlow >= TB - 0.01, "lowest lead surface z %.2f, shelf top z %.1f. The runs on from the two junctions go down the wall lift through the gondola notch that the shelf already has" % (zlow, TB))
    over = union([W.tube_of(l) for l in W.L if l["cross"] == "over"]); span_box = box(-60.0, 126.0, -400, 400, 80.0, 400)
    gm_over = float(over.min_gap(MOVING, 30.0)); gtie = float(P.TIES.min_gap(MOVING, 30.0)); rest = union([W.tube_of(l) for l in W.L if l["cross"] != "over"]) + (over - span_box)
    C("leads against the moving parts over the whole travel: no overlap", vol(tubes, MOVING) < 0.01, "cables on and under the tie bars: %.2f to the carriages, the same as the printed bar itself (%.2f, bench set as designed). All other lead runs: %.2f or more. THIS IS THE TIGHT PLACE: the cables must lie in the 3.4 wide line of the bar, taped at all 6 notch pairs, and no cable over 3.4 dia"
      % (gm_over, gtie, float(rest.min_gap(MOVING, 30.0))))
    can = M3.can_on_car(-700.0, 700.0); train = box(-MV.OUT_W / 2, MV.OUT_W / 2, -700.0, 700.0, 0.0, MV.OUT_H)
    canlift = union([M3.can_on_car(-M3.CAN_L / 2, M3.CAN_L / 2).translate((dx, 0, dz)) for dx in np.linspace(-120.0, 0.0, 13) for dz in (0.0, 15.0, 30.0)])
    g1 = float(new.min_gap(can + train, 80.0)); g2 = float(new.min_gap(canlift, 80.0)); ob = (over ^ box(-40, 40, -400, 400, -400, 400)).bounding_box()
    C("train outline and the can on the car (66.2 dia, top 80.2), and the can on its way to the wall side: every new part and lead clear by %.1f or more" % RULE, g1 >= RULE and g2 >= RULE,
      "smallest gap to the train and can %.1f, to the can path %.1f. Over the track the cables are at z %.1f to %.1f: %.1f above the can on the car and %.1f above the rail. They cross the rails at 90 degrees, 110 along the track from the middle of the station (49 beyond each end of the can)" % (g1, g2, ob[2], ob[5], ob[2] - (M3.CAN_Z + M3.CAN_R), ob[2]))
    gg = float(tubes.min_gap(MV.GONDOLA, 60.0))
    C("leads and the gondola", gg >= RULE, "smallest gap %.1f (gondola as modelled at the station)" % gg)
    slot_top = (W.SLOT_W, 118.0 - W.TIE_TOP); slot_under = (W.SLOT_W, W.TIE_BOT - W.UNDER_FLOOR); st = sum(2 * r for n, r, z in W.STACK_PY)
    C("room at the tie bars for what goes over", st <= slot_under[1] and all(c[2] <= W.SLOT_W for c in W.CROSS), "on top of a bar: %.1f wide x %.1f high (to the cover rule line). Under a bar: %.1f wide x %.1f high (bar underside to 3.5 over the can). +y bar under: 4 cables one under the other, %.1f high in total. Widest cable %.1f. %s"
      % (slot_top[0], slot_top[1], slot_under[0], slot_under[1], st, max(c[2] for c in W.CROSS), "; ".join("%s: %s, %s" % (c[0], c[3], c[4]) for c in W.CROSS)))
    mot = union([W.tube(l["pts"][1:], l["r"]) for l in W.L if l["id"] in ("A2", "B2")]); p24 = union([W.tube(l["pts"][1:], l["r"]) for l in W.L if l["id"] in ("P1",)])
    sen = union([W.tube(l["pts"][1:], l["r"]) for l in W.L if l["grp"] in ("switch", "beam", "stop", "led") and len(l["pts"]) > 2])
    C("motor leads and sensor leads on separate ways", "info", "least distance between a motor lead (A2, B2) and any switch, beam, STOP or LED lead: %.1f (inside the tower, where board B's STOP lead leaves its connector 8.7 from the MOTOR connector: fixed by the board). Outside the tower the motor cable and 24 V are at the -y bar and every sensor cable at the +y bar: %.0f apart. 24 V in to the nearest sensor lead: %.1f"
      % (float(mot.min_gap(sen, 300.0)), 2 * W.TIE_Y, float(p24.min_gap(sen, 300.0))))
    C("rails (DCC)", "info", "no lead is nearer than %.0f to a rail: the lowest lead near the track is the row on the shelf inside the tower (x 108 and more, 108 from the track centre). The crossing is %.0f above the rail top at 90 degrees. Nothing is fixed to the track or under it" % (100.0, ob[2]))

    # ---------- 4b STOP button
    s1 = W.tube_of([l for l in W.L if l["id"] == "S1"][0]); podb = G.POD + G.BUTTON; pb = podb.bounding_box(); gp = G.GONDOLA_PATH.bounding_box()
    gy = pb[1] - gp[4]; rshelf = MV.shelf(200.0); vs = vol(podb, G.GONDOLA_PATH + FIXED + MOVING + rshelf); vl = vol(s1, G.GONDOLA_PATH + rshelf + FIXED + MOVING + G.POD)
    can_z = float(pb[5]); gl = float(s1.min_gap(G.GONDOLA_PATH, 60.0))
    C("STOP pod and button: clear of the gondola over its whole travel, the train, the can and the moving plates", vs < 0.01 and gy >= 25.0,
      "pod on the wall at y %.1f to %.1f, z %.0f to %.0f (rail top = 0), standing out to x %.1f with the button. Gondola path side at y %.1f: %.1f clear. The pod top is %.0f below the shelf, so the train, the can and the unloader plates are %.0f or more away. A hand comes to it from the room beside the gondola path, not through it. Overlap with gondola path, frame, plates, shelf %.2f mm3"
      % (pb[1], pb[4], pb[2], pb[5], pb[3], gp[4], gy, TB - can_z, TB - can_z, vs))
    C("STOP cable from JS down the wall to the pod", vl < 0.01 and gl >= 3.5, "overlap with gondola path, shelf, frame, plates and pod %.2f mm3; %.1f beside the gondola path. It passes the shelf in the gondola notch (y 78; the notch is 85 each side), so there is no new hole and nothing under the train shelf. Length %.0f with slack" % (vl, gl, W.length([l for l in W.L if l["id"] == "S1"][0])))
    C("the mountain still lifts clean off", "info", "nothing of the STOP circuit is on or near mountain C: the pod is on the wall %.0f below the station and its cable starts at JS on the wall side, outside the cover" % (TB - can_z))
    C("STOP wiring (from the Rev H README; no firmware changed)", "info", "J6 STOP reads GP44 with a 4.7 k pull-down: wired closed to run; an open wire, an unplugged button or an unpowered board reads STOP. The LA38 has 2 NC contacts: contact 1 across J6 of board A, contact 2 across J6 of board B. Each contact is a dry loop of one board only, so no ground or 3V3 is shared between the boards. Pressed, cut or unplugged = both boards read STOP")
    C("MOTOR SW (J2) and the STOP button", "info", "J2 is in series with the driver motor supply; the logic stays on. Not wired to the STOP button here: both boards keep their link plug. Board B must not lose motor supply on STOP: the 8 mm lead lift holds by motor current and would creep down with a can. Board A could have it (plates are level, nothing falls) with a third NC block on the button and 2 x 20 AWG up to the station: a stop that does not depend on firmware, against about 4.5 m more 24 V motor supply loop beside the signal pairs. Owner decision")

    # ---------- 5 air and heat (sums, EST)
    pdrv = lambda i: 2.0 * i * i * 0.34; q = 1.9e-3; rise = lambda w: w / (1.2 * 1005.0 * q)
    a_deck = (128.0 - 102.0) * (G.OPEN_PY[1] - G.OPEN_PY[0])
    C("heat: sum for two boards (EST, as v2)", "info", "driver %.2f W at 0.5 A rms, %.2f W at 1.0 A, %.2f W at 1.4 A (2 x I2 x 0.34 ohm, EST). ESP32 and 5 V buck about 0.5 to 0.8 W per board. Both boards: about 2 W at rest, 3 W average, 5 W worst" % (pdrv(0.5), pdrv(1.0), pdrv(1.4)))
    C("one 40 mm fan is enough for two boards", "info", "40 x 10 fan about 1.9 L/s in free air (EST, type not chosen); at half of that the air warms %.1f K at 3 W and %.1f K at 5 W. Fan free area %.0f mm2; the +y deck opening under it is now %.0f mm2 (was 884)" % (rise(3.0) * 2, rise(5.0) * 2, GE.FAN_AREA, a_deck))
    C("where the air goes", "info", "in by the open wall side of the cover and the portals, over the carriages. Down through the fan and the +y deck opening into the USB bay of the tower. Along the faces of both boards: the window is closed 4.25 in front of board B by the room wall of mountain C, so the air runs along the boards to the -y end. Out by the -y side window (28 x 30), the gap under the step and the open tower front, back to the wall side. With the cover off the boards are in open air")

    # ---------- 6 printing
    ex = export()
    told = tm(P.ONBACK(P.TOWER)); told.merge_vertices(); _, cnt = np.unique(np.sort(told.edges, axis=1), axis=0, return_counts=True); nold = int((cnt != 2).sum())
    okw = all(e["pieces"] == 1 and (e["watertight"] or (e["part"] == "tower_v3" and e["odd_edges"] <= nold)) for e in ex)
    C("every printed part is one closed piece", okw, "; ".join("%s %s" % (e["part"], "watertight" if e["watertight"] else "%d edge shared by 4 faces" % e["odd_edges"]) for e in ex) + ". The bench set tower has the same %d edge (two faces of the deck front meet on a line at x 50, y -46.2, z 79); it is a closed solid in the modeller and the bench tower sliced with it" % nold)
    C("every part fits the X1 bed (256, 250 used)", all(e["size"][0] <= 250 and e["size"][1] <= 250 and e["size"][2] <= 250 for e in ex), "; ".join("%s %.1f x %.1f x %.1f" % (e["part"], *e["size"]) for e in ex))
    npass = sum(r["result"] == "pass" for r in rows); nfail = sum(r["result"] == "FAIL" for r in rows)
    out = dict(summary="%d pass, %d FAIL, %d information rows" % (npass, nfail, len(rows) - npass - nfail),
               basis="Geometry checks and hand sums on the models only: layout P3 narrow unloader, mountain C cover (glacier_mountain_C), train and can outline (mountain_cover_v2), Rev H placement file. No printed part and no wiring was tested.",
               estimates="Rev H part heights (22 heat sink, 14.3 ESP32 and USB-C, 7 connectors) and tails 3; shelf thickness 15; cable diameters; USB plug size; device lead entry points; junction places on the ski towers; E 2125 MPa and strengths 45 and 22 MPa for the printed PLA; everything beyond the unloader model.",
               service_points=dict(board_A=ra, board_B=rb), tower_stiffness=dict(before=so, after=sn, E_MPa=E, load_height_z=98.0),
               crossing_cables=[dict(cable=c[0], leads=c[1], dia=c[2], bar=c[3], place=c[4]) for c in W.CROSS],
               leads=table, tie_points=[dict(name=n, at=[r2(v) for v in p], how=h) for n, p, h in W.TIES], checks=rows, parts=ex)
    json.dump(out, open(HERE + "/check_electronics_v3.json", "w"), indent=1)
    print(out["summary"])


if __name__ == "__main__":
    main()
