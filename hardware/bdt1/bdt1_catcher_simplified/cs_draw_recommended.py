"""catcher_recommended.png (the tongue catcher in detail) and gondola_for_catcher_draft.png (what changes on the gondola). Concept only.
Run: py -B cs_draw_recommended.py [rec|gon]"""
import sys, math
sys.dont_write_bytecode = True
from cs_draw_lib import *

XL = (-70.0, 222.0); PW = 1180
def ph(yl): return int(PW * (yl[1] - yl[0]) / (XL[1] - XL[0]))
S = NUM["set_down"]; FT = NUM["full_tray"]; T = NUM["tray"]; TG = NUM["tongue"]
C2 = np.array(FT["second_can_centre"])


def catcher_meshes(): return [Mm(m, c) for m, c in N.catcher()]


def scene_bottom():
    s = D.cart(wall=False, z=(-88.0, 215.0)) + B.fixed_room() + gondola_meshes() + [Mm(M.HANGER, "hanger")] + catcher_meshes()
    return s + [Mm(G.can_at(float(N.SEAT[0]), float(N.SEAT[1])), "can")]


def scene_away(up=125.0):
    mv = (0, 0, up)
    s = [Mm(M.beam(-88.0, 330.0), "alu"), Mm(M.lead_screw(-88.0, 330.0), "steel"), Mm(M.plate_solid(), "plate", mv), Mm(M.HANGER, "hanger", mv)] + B.fixed_room()
    return s + gondola_meshes(move=mv) + catcher_meshes() + [Mm(G.can_at(), "can", mv)]


def p_ride(w):
    yl = (-62.0, 124.0); fig, ax = new_ax(w, ph(yl), XL, yl); u = 40.0
    base(ax, u, 0.0, zr=yl); shelf_line(ax, u); tray(ax); arm_dotted(ax); can(ax, (XC, ZC + u), None)
    arr(ax, (100, 112), (100, 86), "#333"); ax.text(105, 99, "cart coming down at 30 mm/s", fontsize=13, va="center")
    note(ax, (XC + 20, ZC + u + 20), (118, 66), "can held as it is today: pad behind,\n%.1f step in front, floor 2 deg to the wall" % (N.ZSTEP - N.ZF1))
    note(ax, (52, N.zl(52) - 3), (118, -22), "tongue stands still, %.0f wide in the\n%.0f slot, %.0f clear each side" % (TG["width"], TG["slot_width"], TG["side_clear"]))
    note(ax, (50, N.ZB + u + 1), (-66, 8), "belly opened under the\nfloor slot (new)")
    note(ax, (XW + 10, 31), (-66, -42), "arm pad on each C-beam side:\n2 x M5 x 10 and T-nuts.\nDotted: arm beyond the section")
    note(ax, (156 + N.TRAY_DX, N.Z0T + 9), (150, 36), "light bar across\nthe front, red:\ncart moving")
    dim_v(ax, 88, N.zl(77), N.ZE + u, "%.0f to go" % (u - N.RIM_CLEAR), ext=(77, 77))
    return to_im(fig)


def p_bottom(w):
    yl = (-62.0, 124.0); fig, ax = new_ax(w, ph(yl), XL, yl)
    base(ax, 0.0, 0.0, zr=yl); shelf_line(ax, 0.0); tray(ax); arm_dotted(ax)
    c1 = N.on_line(XC); cm = N.on_line(84.0)
    can(ax, c1, 1, ghost=True); can(ax, cm, 2, col=(0.92, 0.45, 0.40)); can(ax, N.SEAT, 3)
    arr(ax, (XC + 10, 86), (N.XS - 14, 80), rad=-0.1)
    ax.plot([N.TX0 - 6, N.TRAY_X0 + 2], [N.zl(N.TX0 - 6), N.zl(N.TRAY_X0 + 2)], color="#b05a00", lw=1.2, ls="-.", zorder=8)
    dim_v(ax, 77.0, N.ZE, N.zl(77), "", ext=None); note(ax, (77, N.ZE + 1.5), (118, -20), "%.0f: tongue line above the cart front\nedge at the bottom stop (set-out value,\nworks from 1 to 8)" % N.RIM_CLEAR, ec="#0a4fb4")
    note(ax, (N.TX0 + 3, N.zl(N.TX0 + 3)), (-66, -18), "tongue top falls %.0f deg to the\nroom (EST), %.1f to %.1f above the seat" % (N.A_DEG, TG["top_above_seat_at_bottom_stop"][1], TG["top_above_seat_at_bottom_stop"][0]))
    note(ax, (75.2, N.zl(75) - 0.4), (118, 106), "gap %.1f from the tongue to the tray: the can\nbridges it and sags %.2f. Cart front edge passes\n%.1f under the can" % (NUM["bridge"]["gap_tongue_to_tray"], NUM["bridge"]["can_sags"], NUM["bridge"]["front_edge_below_can"]))
    note(ax, (60, N.ZU1), (-66, -48), "cross plate %.0f below the belly\n(%.0f at the hard stop)" % (NUM["heights"]["cross_plate_clear_of_belly"]["bottom stop"], NUM["heights"]["cross_plate_clear_of_belly"]["hard stop"]))
    note(ax, (N.XS - 12, N.SEAT[1] - R + 0.5), (150, -44), "tray: 2 deg ramp, 2 dip,\n45 deg stop (as before)")
    label(ax, (-66, 88), "1 set down %.1f before the stop\n2 rolling, free of the cart %.0f\n   before the stop\n3 in the tray: about %.1f m/s\n   at the stop (EST)" % (S["tongue_takes_can_at_u"], S["can_free_of_cart_at_u"], T["speed_at_stop_EST"][0]), fs=12)
    return to_im(fig)


def p_full(w):
    yl = (-62.0, 124.0); fig, ax = new_ax(w, ph(yl), XL, yl)
    base(ax, 0.0, 0.0, zr=yl); shelf_line(ax, 0.0); tray(ax); arm_dotted(ax)
    can(ax, N.SEAT, 1); can(ax, C2, 2, col=(0.92, 0.45, 0.40))
    ax.add_patch(plt.Circle((XC, ZC), 3.0, fc="#00c060", ec="k", lw=1.2, zorder=12))
    rf = [(x, 62.0 + 14.0 * math.sqrt(max(1 - ((x - 38.5) / 36.5) ** 2, 0)) - N.OVER) for x in np.arange(3.0, 36.01, 1.0)]
    ax.plot([p[0] for p in rf], [p[1] for p in rf], color="#b00020", lw=1.6, ls="--", zorder=12)
    note(ax, (30, rf[27][1]), (-66, 90), "red dashed: roof underside at the hard stop,\n6 lower. Least gap to the waiting can on\nthe solids: %.1f (can 8 off centre: %.1f)" % (FT["second_can_to_changed_gondola_on_solids"]["can 0 off centre"]["hard stop"], FT["second_can_to_changed_gondola_on_solids"]["can 8 off centre"]["hard stop"]), ec="#b00020")
    note(ax, (XC, ZC), (-66, 52), "green dot: cart-empty beam.\nIt is %.0f inside the waiting can,\nso the lift knows and stays down" % FT["cart_empty_beam_inside_can_by"])
    note(ax, (FT["rests_on_tongue_at_x"], N.zl(FT["rests_on_tongue_at_x"])), (118, -22), "the second can rests on the tongue, %.1f clear\nof the cart floor. Force on the cart: none" % FT["clear_of_cart_floor"]["bottom stop"])
    note(ax, ((C2[0] + N.SEAT[0]) / 2, (C2[1] + N.SEAT[1]) / 2), (118, 108), "can 2 arrived with can 1 still in the tray.\nIt leans on can 1 with its own weight on %.0f deg" % N.A_DEG)
    label(ax, (118, -48), "Take can 1: can 2 rolls into the tray by itself.\nIf the cart went up instead, its floor would pick\ncan 2 up again and it would ride back up (EST)", fs=12)
    return to_im(fig)


def p_plan(w):
    xl = (-200.0, 200.0); yl = (-70.0, 185.0); h = int(w * (yl[1] - yl[0]) / (xl[1] - xl[0]))
    fig = plt.figure(figsize=(w / 100, h / 100), dpi=100); ax = fig.add_axes([0.004, 0.004, 0.992, 0.992]); ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(*xl); ax.set_ylim(yl[1], yl[0])
    Rr = lambda y0, y1, x0, x1, fc, z=3, **k: ax.add_patch(plt.Rectangle((y0, x0), y1 - y0, x1 - x0, fc=fc, ec=k.pop("ec", "#1e2228"), lw=k.pop("lw", 1.1), zorder=z, **k))
    Rr(-200, 200, -70, XW, COL["wall"], 1); ax.text(-190, XW - 7, "wall", fontsize=12, va="center")
    Rr(-40, 40, XW, XW + 40, COL["alu"], 2); ax.text(0, XW + 20, "C-beam", ha="center", va="center", fontsize=12)
    d = N.TRAY_DX
    for sg in (1, -1):
        a, b = sorted((sg * N.YA0, sg * N.YA1)); Rr(a, b, -35, 158 + d, COL["tray"], 3); c, e = sorted((sg * 40.0, sg * N.YA1)); Rr(c, e, -35, -23, COL["tray"], 3)
        p, q = sorted((sg * 40.0, sg * 46.0)); Rr(p, q, XW + 2, -17, COL["tray"], 3)
    Rr(-N.YA0, N.YA0, N.TRAY_X0, 158 + d, COL["tray"], 3); Rr(-72, 72, 152 + d, 159.5 + d, COL["bar"], 4)
    Rr(-G.HY - 2.5, G.HY + 2.5, 0, 77, "#eef3fb", 4, ec=COL["blue"], lw=2.0)
    xm = (N.SLOT_X0 + N.SLOT_X1) / 2; tip = N.SLOT_H + (N.SLOT_X1 - N.SLOT_X0) / 2
    ax.add_patch(plt.Polygon([(-N.SLOT_H, N.SLOT_X0), (-tip, xm), (-N.SLOT_H, N.SLOT_X1), (N.SLOT_H, N.SLOT_X1), (tip, xm), (N.SLOT_H, N.SLOT_X0)], closed=True, fc="white", ec="#1e2228", lw=1.2, zorder=5))
    Rr(-N.SLOT_H, N.SLOT_H, N.EXT_X0, N.SLOT_X0 + 0.3, "#ffe2e2", 5, ec="#b00020", lw=1.6)
    Rr(-N.THW, N.THW, N.TX0, N.TX1, COL["fixed"], 6)
    for xc, lab_, col in ((XC, "can in the cart", (0.85, 0.16, 0.13, 0.28)), (N.XS, "can in the tray", (0.85, 0.16, 0.13, 0.28))):
        Rr(-61.5, 61.5, xc - R, xc + R, col, 7, ec="#7a1010", ls="--"); ax.text(0, xc + (R - 6 if xc > 100 else -R + 6), lab_, ha="center", va="center", fontsize=12, color="#7a1010", zorder=9)
    ax.plot([-95, 95], [XC, XC], color="#00a050", lw=1.6, ls="-.", zorder=10); ax.plot([-95, 95], [N.XS, N.XS], color="#00a050", lw=1.6, ls="-.", zorder=10)
    for sg in (1, -1):
        for xc in (XC, N.XS): Rr(sg * 88 - 7, sg * 88 + 7, xc - 6, xc + 6, "#70747a", 8)
    nt = lambda xy, xt, s, ha="left": ax.annotate(s, xy=xy, xytext=xt, fontsize=12.5, ha=ha, va="center", arrowprops=dict(arrowstyle="-", color="#222", lw=1.0), bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#555", lw=0.9), zorder=20)
    nt((10, 55), (-190, 60), "tongue %.0f x %.1f (orange),\n4 clear each side" % (2 * N.THW, N.TX1 - N.TX0))
    nt((-15, 34.5), (-190, 20), "red: the only cut in the floor,\nslot made %.0f longer, 44 wide" % (N.SLOT_X0 - N.EXT_X0))
    nt((34, 60), (110, 30), "finger slot the\ngondola has now", "left")
    nt((88, XC), (110, 62), "cart-empty\nbeam, on the\narm posts", "left")
    nt((88, N.XS), (110, 105), "tray beam,\nin the cheeks", "left")
    nt((60, 156 + d), (110, 170), "light bar, 144 wide", "left")
    nt((-83, 120), (-190, 150), "side arm 6 thick,\n6 clear of the cart", "left")
    nt((-43, XW + 10), (-190, -20), "2 x M5 x 10 and T-nuts\nin the side slot, each side", "left")
    ax.text(0, 70, "cart front edge 77", ha="center", va="center", fontsize=11, color=COL["blue"], zorder=9)
    return to_im(fig)


def rec():
    GX = 30; top = 150; H1 = ph((-62.0, 124.0)); TITLE = 60
    print("3d bottom", flush=True); a, ca = D.shot(scene_bottom(), (480, -350, 540), (66, 14, -6), PW, H1, 23)
    D.tag(a, ca, (float(N.SEAT[0]), -30, float(N.SEAT[1]) + R), "can in the fixed tray,\noutside the cart path", 40, -260, f(22))
    D.tag(a, ca, (XW + 10, -48, 14), "catcher clamps on the C-beam\nside slots, no wall holes", -150, 210, f(22))
    D.tag(a, ca, (156 + N.TRAY_DX, 40, N.Z0T + 9), "light bar", 60, 110, f(22))
    D.tag(a, ca, (60, -30, 6), "tongue up through\nthe floor slot", -420, -140, f(22))
    print("3d away", flush=True); b, cb = D.shot(scene_away(), (470, -420, 330), (70, 0, 30), PW, H1, 31)
    D.tag(b, cb, (52, -18, N.zl(52)), "the tongue: one printed\nwedge on the tray, 36 wide", -470, 30, f(22))
    D.tag(b, cb, (60, -60, N.ZU1), "cross plate under\nthe cart", -330, 170, f(22))
    D.tag(b, cb, (40, -60, 125 + N.ZB), "gondola still coming down", -420, -120, f(22))
    D.tag(b, cb, (float(N.XS), 30, N.Z0T - 2), "tray", 80, 120, f(22))
    panels = [("1  Cart on its bottom stop, can delivered", a), ("2  Riding: section with the cart 40 above its stop", p_ride(PW)), ("3  At the bottom: the can is set down and rolls off", p_bottom(PW)),
              ("4  Cart still above: the fixed tongue", b), ("5  Full tray: a second can arrives", p_full(PW)), ("6  From above", None)]
    plan = p_plan(PW); plan = plan.crop((0, 0, PW, min(plan.height, H1)))
    panels[5] = (panels[5][0], plan)
    Wd = 3 * PW + 4 * GX; TXT = 760; Hd = top + 2 * (TITLE + H1 + 24) + TXT
    im = Image.new("RGB", (Wd, Hd), "white"); d = ImageDraw.Draw(im)
    d.text((GX, 22), "BDT-1 bottom catcher, recommended: fixed tongue through the gondola's finger slot", font=f(50, True), fill=INK)
    d.text((GX, 90), "Concept only, DRAFT, nothing printed or tested. The cart lowers the can onto a fixed sloped tongue and carries on down; the can rolls into the tray. Sections look along the can on the centre line, wall on the left. "
                     "Sizes in mm above the seat.".replace("carries on", "goes on"), font=f(25), fill=INK)
    for i, (t, p) in enumerate(panels):
        x = GX + (i % 3) * (PW + GX); y = top + (i // 3) * (TITLE + H1 + 24)
        d.text((x + 6, y + 8), t, font=f(34, True), fill=BLUE); im.paste(p, (x + (PW - p.width) // 2, y + TITLE)); d.rectangle((x, y + TITLE, x + PW, y + TITLE + H1), outline=(170, 170, 170), width=2)
    y0 = top + 2 * (TITLE + H1 + 24) + 6; cw = PW; kw = 215; wc = 80
    def col(i, title, rows, y):
        x = GX + i * (PW + GX); d.text((x, y), title, font=f(30, True), fill=BLUE); return text_block(d, x, y + 44, rows, kw, wc, fs=22)
    h = NUM["heights"]; so = NUM["set_out"]; al = NUM["along_the_can"]; ld = NUM["loads_EST"]
    y = col(0, "DIMENSIONS (DRAFT)", [
        ("Tongue", "%.0f wide, x %.0f to %.1f from the hanger face (%.1f to %.1f from the wall). Top falls %.0f deg to the room (EST). Stands %.0f above the cross plate." % (2 * N.THW, N.TX0, N.TX1, N.TX0 - XW, N.TX1 - XW, N.A_DEG, h["tongue_height_over_cross_plate"])),
        ("Slot clearance", "%.0f each side, %.0f at the wall end, %.0f at the room end. Measured on the solids at the bottom stop, the switch trip and the hard stop: 3.0." % (TG["side_clear"], TG["end_clear"][0], TG["end_clear"][1])),
        ("Tongue line", "%.0f above the cart front edge and %.1f above the step, cart on its bottom stop." % (N.RIM_CLEAR, TG["line_above_step"])),
        ("Cross plate", "Top %.0f below the seat: %.0f below the belly at the bottom stop, %.0f at the hard stop." % (h["cross_plate_top_below_seat"], h["cross_plate_clear_of_belly"]["bottom stop"], h["cross_plate_clear_of_belly"]["hard stop"])),
        ("Tray", "Starts 3 in front of the cart, %.1f below the tongue line. Can centre %.0f from the wall (in the cart: %.0f). Front %.0f from the wall, 8 more than the peg concept, so a waiting can clears the roof edge." % (N.TRAY_STEP, T["can_centre_from_wall"], XC - XW, T["front_from_wall"])),
        ("Can on the tongue", "Balanced up to %.0f off centre along its length; the set-out limit is 10. No peg has to find the straight part of the can." % al["can_off_centre_limit_for_balance"])], y0)
    y = col(1, "WHAT HAPPENS, AND SET-OUT", [
        ("Set down", "The tongue takes the can %.1f before the bottom stop, at lift speed (30 mm/s)." % S["tongue_takes_can_at_u"]),
        ("Let go", "The step and the front edge drop below the can over the next %.1f of travel (%.2f s). The can needs about %.1f s to roll to the front edge on %.0f deg (EST), so nothing pushes it." % (S["tongue_takes_can_at_u"] - S["can_free_of_cart_at_u"], S["cart_time_between_the_two_s"], S["can_time_to_roll_to_the_front_edge_s_EST"], N.A_DEG)),
        ("In the tray", "Centre moves %.0f out and falls %.1f. About %.2f to %.2f m/s at the stop (EST). The top pad sees 0.38." % (T["centre_moves_out"], T["centre_falls"], T["speed_at_stop_EST"][0], T["speed_at_stop_EST"][1])),
        ("Adjust on site", "One setting. Cart on its bottom stop, slide the catcher on the C-beam until the tongue line is %.0f above the cart front edge, tighten the four M5 screws. It works from 1 to %.0f." % (N.RIM_CLEAR, so["high_limit"])),
        ("Loads (EST)", "Can on the tongue: %.2f N.m at the arm pads. Full can in the tray and a 20 N hand on the front: %.1f N.m. None of it reaches the cart." % (ld["can_on_tongue_moment_at_pads_Nm"], ld["can_in_tray_plus_20N_hand_at_front_Nm"])),
        ("Hand", "The tray is outside the cart path. Tongue and cross plate are under the cart, behind the tray, between the side arms. A hand there is in the cart path, as with any fixed part. Red light bar while the cart moves.")], y0)
    y = col(2, "FIRMWARE, AND NOT VERIFIED", [
        ("Going up", "Only when the cart-empty beam is clear. If it stays blocked, the tray is full or a can has not rolled: hold and show it on the light bar."),
        ("Coming down", "No slow zone and no current rule are needed for the catcher. A can waiting on the tongue puts no force on the cart."),
        ("Optional", "Do not start a descent while the tray beam is blocked."),
        ("Not verified", "That a full can starts and keeps rolling on %.0f deg printed plastic. Try a printed ramp first; the tongue can be made steeper without touching the gondola." % N.A_DEG),
        ("", "Real cart side play and where the bottom stop really is. 3 to 4 clearance in the slot is taken from the peg concept."),
        ("", "Can diameter 66.2 and length 123 are model values. The pick-up after a full tray was not simulated."),
        ("", "Arm pad against the bottom limit switch (open question from the peg concept, unchanged).")], y0)
    im = im.crop((0, 0, Wd, min(Hd, max(y, y0 + 500) + 60)))
    im.save(HERE + "/catcher_recommended.png"); print("catcher_recommended.png", im.size)


def gon():
    W, H = 1500, 1000
    def below(parts):
        s = gondola_meshes(parts) + [Mm(M.HANGER, "hanger")]
        return D.shot(s, (250, -300, -430), (36, 0, -4), W, H, 24, light=(0.4, -0.5, -0.75))
    print("3d current", flush=True); a, ca = below(M.GONDOLA); print("3d draft", flush=True); b, cb = below(N.GONDOLA_NEW)
    D.tag(a, ca, (55, 0, N.ZB), "belly closed (five drip slots)", -200, 250, f(26))
    D.tag(b, cb, (52, 20, N.ZB), "NEW: belly opened under the floor slot,\n44 wide, pointed ends so it prints on end", -330, 250, f(26))
    D.tag(b, cb, (34.5, -10, -1.5), "NEW: floor slot 7 longer\ntoward the wall", -620, -260, f(26))
    print("3d top", flush=True); c, cc = D.shot(gondola_meshes({k: v for k, v in N.GONDOLA_NEW.items() if k != "roof"}) + [Mm(M.HANGER, "hanger")], (300, -240, 520), (38, 0, 0), W, H, 24)
    D.tag(c, cc, (34.5, 0, -1), "floor slot now starts 31 from the hanger\nface (was 38). Roof left off for this view", -560, -330, f(26))
    D.tag(c, cc, (66, 50, 3.4), "step, ledge and front edge:\nnot changed", 60, 250, f(26))
    GX = 30; top = 150
    im = Image.new("RGB", (2 * W + 3 * GX, top + 2 * (H + 70) + 60), "white"); d = ImageDraw.Draw(im)
    d.text((GX, 22), "DRAFT gondola for the tongue catcher: what changes (do not print)", font=f(50, True), fill=INK)
    d.text((GX, 90), "Only the tub changes. End walls, inlays, roof, stripe, lock cap, hanger: the current parts. Model only, not sliced, not printed.", font=f(26), fill=INK)
    for i, (t, p) in enumerate((("A  Current tub, seen from below", a), ("B  Draft tub, seen from below", b), ("C  Draft tub, seen from above", c))):
        x = GX + (i % 2) * (W + GX); y = top + (i // 2) * (H + 70); d.text((x + 6, y + 8), t, font=f(34, True), fill=BLUE); im.paste(p, (x, y + 58))
    x = GX + W + GX; y = top + H + 70; d.text((x + 6, y + 8), "D  Numbers", font=f(34, True), fill=BLUE)
    br = json.load(open(HERE + "/build_result.json")); hc = json.load(open(HERE + "/check_handoff_draft_gondola.json")); so = NUM["solids"]
    rows = [("Floor slot", "Lengthened from x 38 to x %.0f, 44 wide. The seated can's contact line is at 40.1, so the new cut is behind it." % N.EXT_X0),
            ("Belly", "Opened under the slot, x %.0f to %.1f, 44 wide with pointed ends (%.0f long over the points). Three of the five drip slots are inside the opening." % (N.EXT_X0, N.SLOT_X1, 2 * (N.SLOT_H + (N.SLOT_X1 - N.EXT_X0) / 2))),
            ("Removed", "%.2f cm3. Tub %.2f cm3, was %.2f. One piece, watertight. Print size %s, unchanged." % (so["cut_out_cm3"], so["tub_volume_cm3"][1], so["tub_volume_cm3"][0], " x ".join("%.1f" % v for v in br["part"]["size"]))),
            ("Not changed", "Step 2.5, ledge, front edge, floor slope, pad seat, back, hook, key ribs, lock screw, bosses, windows, outline 148 x 77."),
            ("Why", "The current gondola would hit the tongue: %.0f mm3 of overlap at the bottom stop. With the draft tub the least gap is 3.0." % so["unchanged_gondola_would_hit_the_tongue_mm3"]),
            ("Top hand-off", "Re-run on the draft tub: %d passed, %d failed. The failed row is the cart moment with the sill 5 below the land and the stiffest cart (EST), which failed before and is not changed by this." % (hc["passed"], hc["failed"])),
            ("Print file", "%s. 3 plates, same settings as the current gondola file. Not sliced: Bambu Studio was not started, so 'no supports' is not confirmed. One new flat edge 7 long bridges when the tub prints on end." % br["file"]),
            ("Strength", "Not checked. The belly skin is cosmetic; the floor hangs from the back wall and the end walls. The front skirt stays whole.")]
    text_block(d, x + 10, y + 70, rows, 190, 92, fs=25)
    im.save(HERE + "/gondola_for_catcher_draft.png"); print("gondola_for_catcher_draft.png", im.size)


if __name__ == "__main__":
    a = sys.argv[1:] or ["rec", "gon"]
    if "rec" in a: rec()
    if "gon" in a: gon()
