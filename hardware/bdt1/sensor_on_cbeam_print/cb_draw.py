"""brackets_3d.png and brackets_parts.png for the print version of the C-beam sensor brackets.
Usage: py cb_draw.py [3d] [parts]     Run cb_check.py and cb_build.py first (reads check_sensor_bracket.json).
Uses ../sensor_housings/draw_housings.py for the shaded views (read only)."""
import sys, os, json
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image, ImageDraw
import cb_model as C
from cb_model import H, G, L, HERE, Manifold, box
sys.path.append(HERE + "/../sensor_housings")
import draw_housings as D
from draw_housings import M, mat, font, label, wrap, note, shot, BLUE, INK, _s

for n, c, sp, sh, tg in (("p_grey", (0.50, 0.52, 0.54), 0.2, 30, 0), ("p_white", (0.95, 0.95, 0.93), 0.15, 25, 0), ("cover", (0.16, 0.17, 0.19), 0.2, 30, 0), ("on_white", (1.0, 1.0, 0.96), 0, 5, 2)):
    mat(n, _s(c), sp, sh, 1, tg)
CK = json.load(open(HERE + "/check_sensor_bracket.json")); N = CK["numbers"]; HT = N["heights"]
ZB, ZT = C.ZB_BOT, C.ZB_TOP
RED = (150, 30, 30)
STRIPS, SADDLES, RUNS = C.covers(ZB + C.PAD_Z[1], ZT + C.PAD_Z[0])


def meshes(parts): return [M(p["m"], p["mat"]) for p in parts if p["grp"] != "light" and not p["m"].is_empty()]
def wires_ms(): return [M(STRIPS, "cover"), M(SADDLES, "p_grey")]


def beam_line(dr, cam, off, zb, can_in):
    a, b = cam.project([(C.BX, -C.LED_TIP, zb), (C.BX, C.LED_TIP, zb)])[0]
    a = a + off; b = b + off; n = 21
    for k in range(0, n, 2):
        p = a + (b - a) * k / n; q = a + (b - a) * (k + 1) / n
        dr.line((p[0], p[1], q[0], q[1]), fill=(235, 25, 25), width=6)
    for p in (a, b): dr.ellipse((p[0] - 8, p[1] - 8, p[0] + 8, p[1] + 8), fill=(235, 25, 25), outline=(255, 255, 255), width=2)


def panel(im, dr, x, y, w, h, ms, eye, tgt, fov, sbox, title, caption, beam=None, notes=(), can_in=True, fs=24):
    pic, cam = shot(ms, eye, tgt, w, h, fov, sbox=sbox)
    im.paste(pic, (x, y))
    if beam is not None: beam_line(dr, cam, np.array([float(x), float(y)]), beam, can_in)
    for p3, txy, text in notes: note(dr, cam, (x, y), p3, txy, text, font(fs), w, h)
    dr.rectangle((x, y, x + w, y + h), outline=(90, 98, 110), width=3); label(dr, x + 16, y + 14, title, font(32, True))
    wrap(dr, x + 4, y + h + 8, caption, font(24), int(w / 12))
    print(title, flush=True)


def three_d():
    w, h, head, cap = 1500, 1150, 150, 84
    h2 = 1000; w2 = 1000
    im = Image.new("RGB", (2 * w + 30, head + h + cap + h2 + cap + 10), (255, 255, 255)); dr = ImageDraw.Draw(im)
    sl = CK.get("slice", {}).get("totals")
    dr.text((12, 8), "Gondola sensor brackets on the C-beam: print version", font=font(48, True), fill=BLUE)
    dr.text((12, 70), "Grey ASA bodies, white PLA lamps. Top pair: cabin and arm only, no lights. Pick-up pair: ski tower head kept, light moved to the front of the cabin. "
            + ("Sliced: %.0f g, %d h %02d min in all." % (sl["grams"], sl["minutes"] // 60, sl["minutes"] % 60) if sl else "Not sliced."), font=font(25), fill=INK)
    dr.text((12, 106), "Not printed or tested. Sensor, strip and slot sizes are estimates. Red dashed line = infrared beam (invisible in real life). To scale, mm.", font=font(25), fill=RED)
    sbb = ((-10, 320), (-340, 340), (850, 1430)); sbt = ((-10, 320), (-340, 340), (2110, 2700))
    ms = D.lift(H.Z0_BOT, 900, 1400) + D.gondola(H.Z0_BOT, True) + meshes(C.station(ZB, "green")) + wires_ms() + [M(C.beam(ZB, True), "beam")]
    panel(im, dr, 10, head, w, h, ms, (600, -360, 1330), (66, 0, ZB + 8), 23, sbb, "A  Pick-up pair, can in: lamps green",
          "Pick-up pair. The lamp is a white box on the front face of each cabin, facing the room, 3 LEDs behind a 0.8 wall. Pylon, crossarm and sheave wheels are grey and have no wires.", beam=ZB,
          notes=[((8, -70, ZB + 2), (0.03, 0.52), "hollow arm round\nthe cart and gondola"),
                 ((C.LAMP_X[1], -85, ZB + 10), (0.18, 0.90), "lamp, white PLA,\nfaces the room"), ((C.LAMP_X[1], 85, ZB + 20), (0.80, 0.50), "lamp, white PLA"),
                 ((C.BX, 85, ZB + C.WH_Z), (0.74, 0.08), "crossarm and sheave\nwheels, grey, no light"), ((C.BX, -85, ZB + 25), (0.05, 0.16), "pylon, solid"),
                 ((10, -41, ZB + 60), (0.30, 0.05), "wires under a printed\nslot cover")])
    ms = D.lift(H.Z0_TOP, 2180, 2560) + D.gondola(H.Z0_TOP, False) + D.top_context() + meshes(C.station(ZT)) + wires_ms()
    panel(im, dr, 20 + w, head, w, h, ms, (640, -430, 2700), (72, 0, ZT - 6), 22, sbt, "B  Top pair, gondola empty: no lights",
          "Top pair, behind the mountain cover. Cabin and arm only. Highest point %.0f above the floor: %.1f above the can centre (concept 56.6), %.1f below the rail top end."
          % (HT["top_bracket_highest_point"], C.TOP_REL["top"], HT["rail_top_end"] - HT["top_bracket_highest_point"]),
          beam=ZT, can_in=False,
          notes=[((10, -45.5, ZT - 30), (0.04, 0.72), "clamp pad, 2 x M5\ninto T-nuts"),
                 ((C.BX, 85, ZT + C.TOPZ), (0.74, 0.10), "cabin with sensor half,\nflat closed roof"),
                 ((C.BX, -85, ZT + C.TOPZ), (0.30, 0.86), "cabin, no pylon"),
                 ((63, 0, HT["gondola_highest_point_at_top_stop"]), (0.40, 0.09), "gondola arm is the\nhighest moving part")])
    # C: what a standing person sees, 1 m in front, eye 1.6 m
    y2 = head + h + cap
    ms = D.lift(H.Z0_BOT, 900, 1400) + D.gondola(H.Z0_BOT, True) + meshes(C.station(ZB, "green")) + wires_ms()
    panel(im, dr, 10, y2, w2, h2, ms, (C.BX + 1000.0, 0.0, 1600.0), (C.BX, 0, ZB + 10), 21, sbb, "C  Standing 1 m in front, eye at 1.6 m",
          "The view of a person about to take the can. Both lamp faces are seen square on.",
          notes=[((C.LAMP_X[1], -85, ZB + 10), (0.04, 0.80), "lamp"), ((C.LAMP_X[1], 85, ZB + 10), (0.86, 0.80), "lamp")], fs=24)
    # D: whole rail
    w3 = 2 * w + 10 - w2 - 10
    ms = D.lift(H.Z0_BOT, 930, 2520) + D.gondola(H.Z0_BOT, True) + D.gondola(H.Z0_TOP, False) + D.top_context(260.0)
    ms += meshes(C.station(ZB, "green")) + meshes(C.station(ZT)) + wires_ms()
    x3 = 20 + w2
    pic, cam = shot(ms, (2700.0, -2100.0, 2350.0), (60.0, 0.0, 1740.0), w3, h2, 27, sbox=((-10, 320), (-340, 340), (900, 2700)), sres=3600)
    im.paste(pic, (x3, y2))
    for p3, txy, text in (((C.BX, -85, ZT), (0.05, 0.06), "TOP pair: no lights,\n%.1f above the can centre" % C.TOP_REL["top"]), ((C.LAMP_X[1], -85, ZB + 10), (0.05, 0.74), "PICK-UP pair: lamps on\nthe front of the cabins"),
                          ((10, -41, 1700), (0.05, 0.40), "wires in the rear side slot\nunder a printed cover"), ((45, 0, 1500), (0.62, 0.55), "C-beam 40 x 80 x 1500")):
        note(dr, cam, (x3, y2), p3, txy, text, font(24), w3, h2)
    dr.rectangle((x3, y2, x3 + w3, y2 + h2), outline=(90, 98, 110), width=3); label(dr, x3 + 16, y2 + 14, "D  Whole lift, gondola drawn at both stops", font(32, True))
    wrap(dr, x3 + 4, y2 + h2 + 8, "The top pair is hidden behind the mountain cover (cover not drawn). The mountain and shelf shown are the older concept.", font(24), int(w3 / 12))
    im.save(HERE + "/brackets_3d.png")


def moved(parts, off):
    out = []
    for p in parts:
        if p["grp"] == "light" and p["name"] != "strip": continue
        d = off.get(p["name"], (0, 0, 0)); m = p["m"].translate(list(d)); out.append(M(m, p["mat"]))
    return out


def parts_sheet():
    w, h, head = 1500, 1250, 150
    tab = 640
    im = Image.new("RGB", (2 * w + 30, head + h + tab), (255, 255, 255)); dr = ImageDraw.Draw(im)
    dr.text((12, 8), "Gondola sensor brackets: parts, pulled apart", font=font(48, True), fill=BLUE)
    dr.text((12, 70), "The right (+y) bracket of each pair is drawn; the left is its mirror. Grey = ASA, white = PLA. To scale, mm.", font=font(25), fill=INK)
    dr.text((12, 106), "Not printed or tested. Fits of lid, pylon, lamp and pins are not verified.", font=font(25), fill=RED)
    z = 1000.0
    sb = ((-40, 260), (0, 260), (z - 120, z + 200))
    off = {"lid": (0, 34, 0), "pylon": (0, 0, 26), "crossarm": (0, 0, 58), "sheave wheel": (0, 0, 84), "axle": (0, 0, 84), "lamp backer": (26, 0, 0), "strip": (40, 0, 0), "lamp": (64, 0, 0), "sensor half": (0, 70, 0), "screws": (0, 30, 0)}
    pk = [dict(p, m=p["m"].translate([0, 0, z])) for p in C.half("pick")]
    B = C.BX; eye = (560, 560, z + 360); tgt = (112, 92, z + 30); fov = 17.5
    panel(im, dr, 10, head, w, h, moved(pk, off), eye, tgt, fov, sb, "Pick-up bracket (2 needed: right and left)", "",
          notes=[((40, 85, z + 7), (0.66, 0.24), "1  bracket: clamp pad,\nhollow arm, cabin (grey)"), ((B, 92 + 34, z), (0.76, 0.66), "2  cabin lid (grey)"),
                 ((B, 92 + 70, z), (0.78, 0.80), "sensor half (bought)"), ((B, 85, z + 26 + 20), (0.04, 0.34), "3  pylon, solid (grey)"),
                 ((B - 25, 85, z + 58 + 39), (0.04, 0.20), "4  crossarm (grey)"), ((B + 20, 85, z + 84 + C.WH_Z), (0.30, 0.07), "5  two sheave wheels (grey)\non 1.75 filament axles"),
                 ((C.LAMP_X[0] + 26, 85, z - 15), (0.34, 0.90), "6  lamp backer (grey),\nstrip stuck on it"), ((C.LAMP_X[0] + 42, 85, z - 8), (0.14, 0.82), "3 LED strip (bought)"),
                 ((C.LAMP_X[1] + 64, 85, z + 5), (0.03, 0.60), "7  lamp (WHITE PLA),\n0.8 front wall"), ((10, 45 + 30 + 2, z - 19), (0.60, 0.92), "2 x M5 x 10\ninto T-nuts")])
    tp = [dict(p, m=p["m"].translate([0, 0, z])) for p in C.half("top")]
    panel(im, dr, 20 + w, head, w, h, moved(tp, off), eye, tgt, fov, sb, "Top bracket (2 needed: right and left)", "",
          notes=[((40, 85, z + 7), (0.60, 0.22), "1  bracket: clamp pad, hollow arm,\ncabin (grey). Closed flat roof,\nno lamp holes"), ((B, 92 + 34, z), (0.76, 0.66), "2  cabin lid (grey)"),
                 ((B, 92 + 70, z), (0.78, 0.80), "sensor half (bought)"), ((10, 45 + 30 + 2, z - 19), (0.60, 0.92), "2 x M5 x 10\ninto T-nuts")])
    y = head + h + 14; f = font(25); fb = font(25, True)
    sl = CK.get("slice", {}).get("plates")
    rows = [("Plate", "Filament", "Parts", "Sliced")]
    if sl:
        rows.append(("1", "grey ASA", "2 top brackets, 2 pick-up brackets, 4 lids, 2 pylons, 2 crossarms, 4 sheave wheels, 2 lamp backers", "%.0f g, %d h %02d min" % (sl[0]["grams"], sl[0]["minutes"] // 60, sl[0]["minutes"] % 60)))
        rows.append(("2", "white PLA", "2 lamps (front face down, 0.8 = 4 layers over the LEDs)", "%.0f g, %d min" % (sl[1]["grams"], sl[1]["minutes"])))
    else:
        rows.append(("1", "grey ASA", "2 top brackets, 2 pick-up brackets, 4 lids, 2 pylons, 2 crossarms, 4 sheave wheels, 2 lamp backers", "not sliced"))
        rows.append(("2", "white PLA", "2 lamps", "not sliced"))
    dr.text((14, y), "SENSOR_BRACKETS_PRINT_THIS.3mf", font=font(30, True), fill=BLUE); y += 44
    for i, r in enumerate(rows):
        for x, t in zip((14, 110, 300, 1700), r): dr.text((x, y), t, font=fb if i == 0 else f, fill=INK)
        y += 36
    y += 14; dr.text((14, y), "Bought, for both stops", font=font(30, True), fill=BLUE); y += 44
    for t in ("8 x M5 x 10 button head screws and 8 x M5 T-nuts for the 20 series slot (2 per bracket).",
              "2 infrared break-beam pairs, 3 mm LED type (one half in each cabin).",
              "2 pieces of 10 mm wide addressable strip, 3 LEDs each, 50 long (pick-up lamps only; the concept had 4).",
              "1.75 filament offcuts: 4 axles about 9 long, 2 pins about 8 long (pylon to crossarm), 4 pins about 4 long (lamp backer to cabin).",
              "Wire, glue, foam behind each sensor. Printed slot covers and wire saddles as in the concept (not in this print file)."):
        dr.text((14, y), t, font=f, fill=INK); y += 34
    y += 14; dr.text((14, y), "Print", font=font(30, True), fill=BLUE); y += 44
    for t in ("Brackets: flat top face down, pad standing. Pylon upside down. Crossarm flat, bearings up. Lamp front face down. No supports.",
              "0.20 layers, 3 walls, 15 % infill. ASA: closed chamber, brim on. The left and right brackets are different parts; the file has one of each."):
        dr.text((14, y), t, font=f, fill=INK); y += 34
    im.save(HERE + "/brackets_parts.png")


if __name__ == "__main__":
    a = sys.argv[1:] or ["3d", "parts"]
    if "3d" in a: three_d()
    if "parts" in a: parts_sheet()
