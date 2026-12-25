"""pinch_options.png: comparison of the candidate measures. Numbers from check_pinch.json.

py -B draw_pinch_options.py
"""
import sys, os, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

INK, GREY, BLUE, RED, GREEN, MAG, AMB = "#1c1c1c", "#8a8a8a", "#1f4fa8", "#c0392b", "#2e7d32", "#c2185b", "#e08a00"
NV = "NOT VERIFIED: calculations only. Hobby safety study, not a certified assessment"


def table(ax, rows, colw, fs=8.0, rowh=0.06, y0=1.0, colors=None):
    ax.axis("off"); y = y0
    for i, r in enumerate(rows):
        nl = max(str(c).count("\n") + 1 for c in r); h = rowh * (0.42 + 0.58 * nl) if nl > 1 else rowh; x = 0.0
        for j, c in enumerate(r):
            fc = "#e9edf2" if i == 0 else "white"; tc = INK; w = "bold" if i == 0 or j == 0 else "normal"
            if i > 0 and j == len(r) - 1 and colors: fc, tc, w = colors.get(str(c).split("\n")[0].split(":")[0], ("white", INK))[0], INK, "bold"
            ax.add_patch(Rectangle((x, y - h), colw[j], h, fc=fc, ec="#9aa0a6", lw=0.5, transform=ax.transAxes, clip_on=False))
            ax.text(x + 0.004, y - h / 2, str(c), fontsize=fs, color=tc, va="center", ha="left", transform=ax.transAxes, weight=w, linespacing=1.15)
            x += colw[j]
        y -= h
    return y


def options():
    N = json.load(open(os.path.join(HERE, "check_pinch.json")))["numbers"]
    L, BD, AB, AF, CU, SP, NO = N["link"], N["backdrive_motor_off"], N["as_built"], N["after_change"], N["current_limit_only"], N["spring_open"], N["sprung_nose"]
    hand, hold = BD["nominal"]["hand_force_N"], BD["nominal"]["holding_N"]
    fig = plt.figure(figsize=(18, 14.4), dpi=110)
    fig.text(0.995, 0.995, NV, fontsize=10, color=RED, ha="right", va="top", weight="bold")
    fig.text(0.012, 0.995, "Train lifter, layout P3: pinch hazard, options compared", fontsize=16, color=INK, va="top", weight="bold")
    fig.text(0.012, 0.975, "All forces are estimates from the P3 model and from the values assumed in calc_pinch.py. Thin black lines show the range. \"One plate\" means the other plate is free, so the whole pinion force is on the hand.",
             fontsize=9.4, color=INK, va="top")

    # ---- chart 1: closing force in the lift ----
    ax = fig.add_axes([0.20, 0.665, 0.29, 0.275])
    rows = [("P3 as built", AB["lift_one_plate_N"], (AB["lift_one_plate_N"], AB["full_current_one_plate_N"]), GREY, "48 N for 1.1 s, then held 1.5 s"),
            ("(a) back-drivable rack (already there)", AB["lift_one_plate_N"], None, GREY, "no change while the motor drives"),
            ("(b) return springs on the carriages", SP["squeeze_at_48N_N"], None, GREY, "lift margin falls to %.1f" % SP["lift_margin_at_48N"]),
            ("(b) sprung nose strip on each edge", NO["force_at_full_travel_N"], (NO["preload_N"], NO["force_at_full_travel_N"]), AMB, "for 8 of travel, then 48 N"),
            ("(c) magnetic release link, rack to carriage", L["release_N"], (L["low_N"], L["high_N"]), MAG, "then about %.0f N" % round(AF["after_release_N"])),
            ("(d) lower lift current only", 30.0, (CU["relaxed_rule_min_setting_N"], 35.0), AMB, "bench test decides"),
            ("(d) StallGuard on DIAG", AB["lift_one_plate_N"], None, GREY, "until seen; weak at 18 rpm"),
            ("(e) light beams or edge sensing", AB["lift_one_plate_N"], None, GREY, "if not seen in time"),
            ("(f) cover with interlock", AB["lift_one_plate_N"], None, GREY, "if reached through a portal")]
    for i, (name, v, rng, col, txt) in enumerate(rows):
        y = len(rows) - 1 - i
        ax.barh(y, v, color=col, height=0.62, zorder=3)
        if rng: ax.plot(rng, [y, y], color=INK, lw=1.6, zorder=4); [ax.plot([r, r], [y - 0.16, y + 0.16], color=INK, lw=1.6, zorder=4) for r in rng]
        ax.text((max(rng) if rng else v) + 1.2, y, "%.0f N  %s" % (v, txt), fontsize=8.0, va="center", color=INK)
    ax.set_yticks(range(len(rows))); ax.set_yticklabels([r[0] for r in rows][::-1], fontsize=8.6); ax.set_xlim(0, 100); ax.set_xlabel("N on one plate", fontsize=8.6)
    ax.set_title("1. Largest closing force on a hand during the lift", fontsize=10.5, loc="left", color=INK)
    ax.grid(axis="x", color="#dddddd", lw=0.6, zorder=0); ax.tick_params(labelsize=8.4)
    for s in ("top", "right"): ax.spines[s].set_visible(False)

    # ---- chart 2: hand force to open ----
    ax = fig.add_axes([0.70, 0.665, 0.29, 0.275])
    rows2 = [("P3 as built", hand, 48.0, "12 to 48, does not let go"),
             ("(b) return springs", 0.0, 48.0, "opens itself when off; no help when holding"),
             ("(b) sprung nose strip", hand, 48.0, "nose gives 8, plate does not"),
             ("(c) magnetic release link", hand, L["release_N"], "lets go at %.0f, then %.0f" % (L["release_N"], round(AF["after_release_N"]))),
             ("(d) lower lift current only", hand, 30.0, "8 to 30"),
             ("(d) StallGuard, (e) sensing,\n(f) cover", hand, 48.0, "no change")]
    for i, (name, off, on, txt) in enumerate(rows2):
        y = len(rows2) - 1 - i
        ax.barh(y + 0.19, off, color=GREEN, height=0.36, zorder=3); ax.barh(y - 0.19, on, color=MAG if "link" in name else RED, height=0.36, zorder=3, alpha=0.85)
        ax.text(off + 1.2, y + 0.19, "%.1f N" % off if off else "0: opens itself", fontsize=7.8, va="center"); ax.text(on + 1.2, y - 0.19, "%.0f N  %s" % (on, txt), fontsize=7.8, va="center")
    ax.plot([BD["low"]["hand_force_N"], BD["high"]["hand_force_N"]], [len(rows2) - 1 + 0.19] * 2, color=INK, lw=1.6, zorder=4)
    ax.set_yticks(range(len(rows2))); ax.set_yticklabels([r[0] for r in rows2][::-1], fontsize=8.6); ax.set_xlim(0, 100); ax.set_xlabel("N at one plate", fontsize=8.6)
    ax.set_title("2. Hand force to open. Upper bar: motor off. Lower bar: motor holding", fontsize=10.5, loc="left", color=INK)
    ax.grid(axis="x", color="#dddddd", lw=0.6, zorder=0); ax.tick_params(labelsize=8.4)
    for s in ("top", "right"): ax.spines[s].set_visible(False)

    # ---- table ----
    ax = fig.add_axes([0.012, 0.045, 0.978, 0.575])
    col = {"KEEP": ("#e3f1e4",), "CHOSEN": ("#f8d7e5",), "NOT CHOSEN": ("#eeeeee",), "BENCH": ("#fff0cf",), "LATER": ("#fff0cf",), "RESIDUAL": ("#f6d5d0",)}
    T = [("Measure", "What it does", "Force on a hand in the lift", "Power cut: trapped?\nHand force to open", "Sees a hand?", "Cost: parts, board, can lift", "Verdict"),
         ("(a) Back-drivable rack and pinion\n(P3 has it: 66 mm of travel per turn)", "With the driver off the plates can be pushed\nopen against detent and friction", "48 N (no change)",
          "Not trapped: %.1f N left (%.1f to %.1f).\n%.1f N to open (%.1f to %.1f)" % (hold, BD["low"]["holding_N"], BD["high"]["holding_N"], hand, BD["low"]["hand_force_N"], BD["high"]["hand_force_N"]), "No",
          "Nothing. Needs the driver to be off:\nwatchdog and EN pull-up (R3) matter", "KEEP: already meets \"easy to open\"\nwith the motor off, not with it holding"),
         ("(b) Return springs on the carriages", "Springs open the plates when the\nmotor lets go", "%.0f N (48 less the springs)" % SP["squeeze_at_48N_N"], "Opens itself. Springs %.1f N at HOME" % SP["needed_at_home_N"], "No",
          "2 springs. Lift margin %.1f at 48 N and %.1f\nat full current: the can lift is lost" % (SP["lift_margin_at_48N"], SP["lift_margin_at_full_current"]), "NOT CHOSEN: costs the lift margin,\nbarely lowers the squeeze"),
         ("(b) Sprung nose strip on each\nlifting edge, with a switch", "The edge gives 8 before the plate does;\na switch can report it", "%.0f to %.0f N for 8 of travel (0.4 s),\nthen 48 N if nothing stops it" % (NO["preload_N"], NO["force_at_full_travel_N"]), "As (a)", "Yes, by contact",
          "2 new plates with moving edges, wires on\nthe plates. Moves the edge the roll-over\nand tolerance checks rest on", "NOT CHOSEN: same force limit as (c)\nbut changes the lifting geometry"),
         ("(c) Magnetic release link between\neach rack and its carriage, with a\nswitch", "Closing force passes through a magnet\nthat lets go at a set force; the plate is then\nfree on its bushings. Opening is a solid drive", "%.0f N (%.1f to %.1f before setting by\nscale), then about %.0f N" % (L["release_N"], L["low_N"], L["high_N"], round(AF["after_release_N"])),
          "As (a). With the motor holding:\n%.0f N to let go, then about %.0f N" % (L["release_N"], round(AF["after_release_N"])), "Yes, by force, in\nabout %.0f ms" % AF["detect_ms"],
          "2 carriages reprinted with loose rack bars,\n2 magnets, 2 screws, 2 switches. No board\nchange. Link margin %.1f to %.1f over the lift load" % (L["margin_static"]["worst"], L["margin_static"]["nominal"]), "CHOSEN: limits, detects and frees\nthe plate in every motor state"),
         ("(c) Breakaway between the plate\nand its two pins", "The plate slides on the pins above a set\nforce", "about 12 N", "As (c)", "Could, with a switch",
          "The pin clamps also hold the plate tip up\n(21 ahead of the pins). A sliding joint there\nlets the tip droop onto the car", "NOT CHOSEN: the joint has to stay\nrigid for the lift"),
         ("(d) Lower lift current only", "Turn the Vref trimmer down", "25 to 35 N if the bench allows it\n(model rule gives %.0f N)" % CU["p3_rule_min_setting_N"], "As (a). Holding: 8 to 30 N", "No", "Nothing. Lift margin falls with it", "BENCH: do it as a second limit\nbehind (c)"),
         ("(d) StallGuard on the TMC2209", "Driver raises DIAG when the motor stalls", "48 N until it is seen", "As (a)", "Maybe. 18 rpm is slow for it;\ncannot be tuned by reading\nthe driver (no UART read)",
          "Board change: a jumper wire from the\nmodule DIAG pin to GP7 (gives up LED1)\nor GP1 (gives up J5). All six inputs are used", "LATER: try on the bench; do not\nrely on it"),
         ("(e) Light curtain or break-beam\nacross the gap or the portals", "Stops when a beam is cut", "48 N if the hand is not seen", "As (a)", "A beam across the gap cannot tell\na hand from a can (beam 1 is that\nbeam). Cars stand in the portals",
          "2 beam pairs and 2 inputs that\nRev H does not have", "NOT CHOSEN"),
         ("(e) Capacitive or contact edge strip", "Senses touch at the plate edge", "48 N until seen", "As (a)", "Senses the aluminium can as well", "Foil, wires on the plates, an input", "NOT CHOSEN: the link switch does\nthe contact job"),
         ("(e) Step loss by the present\nswitches (P3 has it)", "IN switches must close by 10.0;\nHOME must be found on the way back", "12 N for up to 0.5 s in the approach;\nlift is blind for 1.1 s", "As (a)", "A stall in the approach only", "Nothing", "KEEP: (c) fills the gap in the lift"),
         ("(f) Mountain cover with two\nswitches", "Closes the top and the room face; lifting\nit opens the STOP loop (switch 1) and the\nmotor supply (switch 2)", "None while it is on. Portals and\nthe wall side stay open", "As (a): cover off means driver off\nand no motor supply", "Sees the cover, not the hand",
          "2 switches, 1 stop button with two contacts.\nNo board change (J6 and J2)", "CHOSEN"),
         ("(f) Finger-safe portals", "Opening too small or too far for a finger", "n/a", "n/a", "n/a", "Portal is about 51 x 84 for the train. Plate ends\nare 28 inside. Needs tunnels 230 to 550 long", "RESIDUAL: not possible; (c) limits\nthe force there")]
    y = table(ax, T, [0.145, 0.165, 0.135, 0.135, 0.115, 0.165, 0.14], fs=7.7, rowh=0.037, colors=col)
    ax.text(0.0, y - 0.03, "For scale, approximate published figures for adults (from memory; check the source before relying on any of them): lift car doors about 135 N closing force; powered car windows must reverse before 100 N; "
            "garage doors must reverse within 2 s of meeting an obstruction;\nrobot guidance for steady contact on fingers about 140 N and 200 to 300 N per cm2. None of these is a target for a toy that children may reach into.", fontsize=8.2, color=INK, transform=ax.transAxes, va="top")
    fig.savefig(os.path.join(HERE, "pinch_options.png")); plt.close(fig)


if __name__ == "__main__":
    options()
