"""Draws the wall opening sheets for the two wellness room hatches (SVG). Needs matplotlib.
Run: python make_openings.py
Sizes in mm. Every size is an estimate (E) from drawings, decisions and Ron's start values; nothing is measured
on site. Not for construction."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle as R, Circle, Polygon

HERE = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "svg.hashsalt": "kitt", "svg.fonttype": "path"})
BOARD, STEEL, PLY, BACK, RED, BLUE, GREY = "#ecebe6", "#5b7083", "#d8b07a", "#f3e3b5", "#b3261e", "#1f5fa8", "#777"
NOTE = ("Not for construction. All sizes are estimates (E): nothing is measured on site. Paper design for the "
        "owners and riley316 (D-536); the mechanics are riley316's to agree.")

RAIL, DECK_TOP, DECK_BOT = 2300, 2285, 2267          # from the track supports draft (PR #289)
CLEAR_TOP = RAIL + 100                               # 100 mm clear above the rail (Ron's start value)
WALL = 117.5                                         # 92.1 mm stud + two 12.7 mm boards
LAP, PARK, JAMB, GUIDE = 20, 75, 20, 40              # panel lap each side, overlap when open, jamb, guide depth
CAN_W, CAN_H = 66, 80                                # loaded car with the can on its side (D-671 (3))


def box(a, x, y, w, h, fc, ec="#222", lw=0.7, **k):
    a.add_patch(R((x, y), w, h, facecolor=fc, edgecolor=ec, lw=lw, **k))


def dim(a, x1, y1, x2, y2, t, off=0):
    a.annotate("", (x1, y1), (x2, y2), arrowprops=dict(arrowstyle="<->", lw=0.7, color=BLUE, shrinkA=0, shrinkB=0))
    v = abs(x1 - x2) < 1
    if v:
        a.text(x1 + off, (y1 + y2) / 2, t, color=BLUE, ha="left" if off >= 0 else "right", va="center")
    else:
        a.text((x1 + x2) / 2, y1 + off, t, color=BLUE, ha="center", va="bottom" if off >= 0 else "top")


def lead(a, txt, xy, at, ha="left"):
    a.annotate(txt, xy, at, ha=ha, va="center", arrowprops=dict(arrowstyle="-|>", lw=0.6, color="#222"))


def view(a, title):
    a.set_aspect("equal")
    a.axis("off")
    a.set_title(title, loc="left", fontsize=9, fontweight="bold")


def car(a, cx, half_extra=0, label=None):
    """Loaded car outline at the rail, with the swept allowance as a dashed outline."""
    box(a, cx - CAN_W / 2, RAIL, CAN_W, CAN_H, "none", ec=RED, lw=0.9)
    a.add_patch(Circle((cx, RAIL + 13 + CAN_W / 2), CAN_W / 2, fill=False, ec=RED, lw=0.6, ls=":"))
    if half_extra:
        box(a, cx - CAN_W / 2 - half_extra, RAIL, CAN_W + 2 * half_extra, CAN_H, "none", ec=RED, lw=0.6, ls="--")
    box(a, cx - 17, DECK_TOP, 34, 12, "#8a6d4b", lw=0.4)
    for s in (-1, 1):
        box(a, cx + s * 8.25 - 1, DECK_TOP + 12, 2, 3, "#111", lw=0.3)


def room_face(a, h):
    """Elevation of the room face, where the panel and its frame are."""
    o = h["clear_w"] / 2
    pw = h["clear_w"] + 2 * LAP
    p0 = o + PARK                       # closing edge when open
    fend = p0 + pw + JAMB
    drive = fend + 60
    # backing, board, studs
    box(a, -o - h["back_left"], 2100, h["back_left"] + drive + 60 + o, 400, BACK, ec="none")
    a.text(drive + 50, 2110, "backing 2100 to 2500\nbehind the board", ha="right", va="bottom", fontsize=7)
    for sx in h["studs"]:
        box(a, sx, 2050, 41, 500, "none", ec=STEEL, lw=0.6, ls="--")
    box(a, -h["rough_w"] / 2, 2262, h["rough_w"], CLEAR_TOP + 5 - 2262, "none", ec=STEEL, lw=0.8, ls="-.")
    # frame
    box(a, -o - JAMB, DECK_BOT - 37, fend + o + JAMB, 37, "#cfcfcf")          # bottom guide
    box(a, -o - JAMB, CLEAR_TOP, fend + o + JAMB, GUIDE, "#cfcfcf")           # top guide
    box(a, -o - JAMB, DECK_BOT, JAMB, CLEAR_TOP - DECK_BOT, "#cfcfcf")        # closed-side jamb, contact edge
    box(a, fend - JAMB, DECK_BOT, JAMB, CLEAR_TOP - DECK_BOT, "#cfcfcf")
    box(a, fend, DECK_BOT - 37, 60, CLEAR_TOP + GUIDE - DECK_BOT + 37, "#bdbdbd")
    a.text(fend + 30, (DECK_BOT + CLEAR_TOP) / 2, "drive,\nclutch,\nspring\n(riley316)", ha="center", va="center", fontsize=6.5)
    # open panel (parked) and its closed position
    box(a, p0, DECK_BOT - 10, pw, CLEAR_TOP - DECK_BOT + 20, "#e7eef7", ec=BLUE, lw=0.8)
    a.text(p0 + pw / 2, CLEAR_TOP - 12, "panel, open", ha="center", va="top", color=BLUE, fontsize=7)
    box(a, -o - LAP, DECK_BOT - 10, pw, CLEAR_TOP - DECK_BOT + 20, "none", ec=BLUE, lw=0.6, ls=":")
    # clear opening and cars
    box(a, -o, DECK_BOT, 2 * o, CLEAR_TOP - DECK_BOT, "white", ec="#222", lw=1.0)
    for cx in h["tracks_room"]:
        car(a, cx, h["swing"])
    a.add_patch(R((-o, DECK_BOT), 2 * o, DECK_TOP - DECK_BOT, facecolor=PLY, edgecolor="#222", lw=0.5))
    # sleeves below the sill
    for name, x, d in h["sleeves"]:
        a.add_patch(Circle((x, 2215), d / 2, fc="white", ec="#222", lw=0.7))
        a.text(x, 2215, name, ha="center", va="center", fontsize=7, fontweight="bold")
    # dimensions
    dim(a, -o, 2560, o, 2560, f"clear {h['clear_w']:.0f}", 4)
    dim(a, o, 2610, p0, 2610, f"{PARK} overlap", 4)
    dim(a, p0, 2610, p0 + pw, 2610, f"panel {pw:.0f}", 4)
    dim(a, -o - JAMB, 2660, drive, 2660, f"frame about {drive + o + JAMB:.0f} along the wall", 4)
    dim(a, -o - 45, RAIL, -o - 45, CLEAR_TOP, "100 clear\nabove rail", -4)
    dim(a, -o - 45, DECK_BOT, -o - 45, RAIL, "33 to deck\nunderside", -4)
    a.axhline(RAIL, xmin=0, xmax=0, color="k")
    a.text(-o - h["back_left"] - 10, RAIL, "rail 2300", ha="right", va="center", fontsize=7)
    a.text(-o - h["back_left"] - 10, DECK_BOT, "deck underside 2267", ha="right", va="center", fontsize=7)
    a.text(-o - h["back_left"] - 10, 2215, "sleeves", ha="right", va="center", fontsize=7)
    a.set_xlim(-o - h["back_left"] - 170, drive + 70)
    a.set_ylim(2040, 2700)


def lounge_face(a, h):
    """Elevation of the other face: trim frame, shelf ends, sleeves."""
    rw = h["rough_w"]
    box(a, -rw / 2 - 150, 2100, rw + 300, 400, BACK, ec="none")
    for sx in h["studs"]:
        box(a, -sx - 41, 2050, 41, 500, "none", ec=STEEL, lw=0.6, ls="--")
    box(a, -rw / 2 - 20, 2242, rw + 40, CLEAR_TOP + 25 - 2242, "#cfcfcf")
    box(a, -rw / 2, 2262, rw, CLEAR_TOP + 5 - 2262, "white", ec="#222", lw=1.0)
    for cx in h["tracks_lounge"]:
        car(a, cx, h["swing"])
    box(a, -rw / 2, DECK_BOT, rw, DECK_TOP - DECK_BOT, PLY, lw=0.5)
    for name, x, d in h["sleeves"]:
        a.add_patch(Circle((-x, 2215), d / 2, fc="white", ec="#222", lw=0.7))
        a.text(-x, 2215, name, ha="center", va="center", fontsize=7, fontweight="bold")
    dim(a, -rw / 2, 2470, rw / 2, 2470, f"rough opening {rw:.0f} (trim 20 each side)", 4)
    dim(a, rw / 2 + 40, 2262, rw / 2 + 40, CLEAR_TOP + 5, f"{CLEAR_TOP + 5 - 2262:.0f}", 4)
    a.text(0, 2075, "seen from the other room (mirrored)", ha="center", fontsize=7, color=GREY)
    a.set_xlim(-rw / 2 - 170, rw / 2 + 170)
    a.set_ylim(2040, 2520)


def plan(a, h):
    """Plan section at rail height through the wall: room face at y = 0, other face at y = -WALL."""
    o = h["clear_w"] / 2
    pw = h["clear_w"] + 2 * LAP
    fend = o + PARK + pw + JAMB
    rw = h["rough_w"]
    span = max(rw / 2, fend) + 120
    box(a, -span, -WALL, rw / 2 - 0 + span - rw, WALL, BOARD, lw=0.5)          # wall left of the opening
    box(a, rw / 2, -WALL, span - rw / 2, WALL, BOARD, lw=0.5)
    a.plot([-span, -rw / 2], [-12.7, -12.7], color=GREY, lw=0.4)
    a.plot([rw / 2, span], [-12.7, -12.7], color=GREY, lw=0.4)
    a.plot([-span, -rw / 2], [-WALL + 12.7, -WALL + 12.7], color=GREY, lw=0.4)
    a.plot([rw / 2, span], [-WALL + 12.7, -WALL + 12.7], color=GREY, lw=0.4)
    for sx in (-rw / 2 - 41, rw / 2):
        box(a, sx, -WALL + 12.7, 41, 92.1, "none", ec=STEEL, lw=0.8)
    box(a, -o - JAMB, 0, fend + o + JAMB + 60, GUIDE, "#cfcfcf", lw=0.6)
    box(a, -o, 0, 2 * o, GUIDE, "white", ec="none")
    a.plot([-o - LAP, o + LAP], [GUIDE / 2, GUIDE / 2], color=BLUE, lw=1.6, ls=":")
    a.plot([o + PARK, o + PARK + pw], [GUIDE / 2, GUIDE / 2], color=BLUE, lw=2.2)
    a.text(o + PARK + pw / 2, GUIDE / 2 + 6, "panel, open", color=BLUE, ha="center", va="bottom", fontsize=7)
    box(a, -rw / 2 - 20, -WALL - 20, rw + 40, 20, "#cfcfcf", lw=0.6)
    box(a, -rw / 2, -WALL - 20, rw, 20, "white", ec="none")
    # tracks: straight lines from the room-face position to the other-face position, extended both ways
    ext = 260
    for xr, xl in zip(h["tracks_room"], h["tracks_lounge"]):
        # xr: centre line at the panel plane (y = GUIDE / 2); xl: at the other face (y = -WALL)
        dx = (xl - xr) / (GUIDE / 2 + WALL)         # sideways shift per mm towards the other face
        ty = h.get("turnout_y")
        y0 = ty if ty else GUIDE + ext              # two tracks meet at the turnout inside the room
        y1 = -WALL - ext
        x0 = xr - dx * (y0 - GUIDE / 2)
        x1 = xr + dx * (GUIDE / 2 - y1)
        for s in (-8.25, 8.25):
            a.plot([x0 + s, x1 + s], [y0, y1], color="#111", lw=0.8)
        e = CAN_W / 2 + h["swing"]
        a.add_patch(Polygon([(x0 - e, y0), (x0 + e, y0), (x1 + e, y1), (x1 - e, y1)], closed=True,
                            fill=False, ec=RED, ls="--", lw=0.6))
    box(a, -span, GUIDE + 20, 2 * span, 5, "none", ec="none")
    a.text(-span + 5, GUIDE + 20 + 60, "shelf ends 20 before the frame (PR #289)", fontsize=7, va="center")
    a.text(-span + 5, -WALL - 20 - 60, "shelf ends 20 before the trim", fontsize=7, va="center")
    a.text(span - 5, GUIDE + 150, h["room_label"], ha="right", fontsize=8, fontweight="bold")
    a.text(span - 5, -WALL - 150, h["other_label"], ha="right", fontsize=8, fontweight="bold")
    dim(a, -span + 30, -WALL, -span + 30, 0, f"wall {WALL}", 4)
    for t in h["plan_dims"]:
        dim(a, *t)
    a.set_xlim(-span, span)
    a.set_ylim(-WALL - ext - 10, GUIDE + ext + 10)


def section(a, h):
    """Vertical section through the track centre line, across the wall."""
    box(a, -WALL, 2050, WALL, 600, BOARD, lw=0.5)
    box(a, -WALL - 5, DECK_BOT - 5, WALL + 10, CLEAR_TOP + 10 - DECK_BOT, "white", ec="none")
    box(a, -WALL + 12.7, 2262, 92.1, 5, STEEL, lw=0.4)
    box(a, -WALL + 12.7, CLEAR_TOP, 92.1, 5, STEEL, lw=0.4)
    box(a, 0, DECK_BOT - 37, GUIDE, 37, "#cfcfcf", lw=0.5)
    box(a, 0, CLEAR_TOP, GUIDE, GUIDE, "#cfcfcf", lw=0.5)
    a.plot([GUIDE / 2, GUIDE / 2], [DECK_BOT - 10, CLEAR_TOP + 10], color=BLUE, lw=1.6, ls=":")
    box(a, GUIDE + 20, DECK_BOT, 220, 18, PLY, lw=0.5)
    box(a, -WALL - 20 - 20 - 220, DECK_BOT, 220, 18, PLY, lw=0.5)
    box(a, -WALL - 20, 2242, 20, CLEAR_TOP + 25 - 2242, "#cfcfcf", lw=0.5)
    for x0 in (GUIDE + 20, -WALL - 260):
        box(a, x0 + (0 if x0 > 0 else 0), DECK_TOP, 220, 12, "#8a6d4b", lw=0.3)
    a.plot([-WALL - 260, GUIDE + 240], [RAIL, RAIL], color="#111", lw=1.0)
    box(a, -60, RAIL, 120, CAN_H, "none", ec=RED, lw=0.8, ls="--")
    a.text(GUIDE + 130, DECK_BOT - 25, "deck", ha="center", fontsize=7)
    a.text(-WALL / 2, DECK_BOT + 8, "?", ha="center", va="center", fontsize=11, color=RED, fontweight="bold")
    lead(a, "what carries the track through the wall\nand how the panel passes the rails:\nnot designed yet (step 5)",
         (-WALL / 2, DECK_BOT + 8), (-WALL - 250, 2160))
    if h.get("beam"):
        for b, lbl in ((RAIL + 291, "beam, rail to beam 291 (PR #289, E)"), (RAIL + 191, "at the haunch 191 (E)")):
            a.plot([-WALL - 260, GUIDE + 240], [b, b], color=STEEL, lw=1.2, ls="--" if b < RAIL + 291 else "-")
            a.text(GUIDE + 240, b + 4, lbl, ha="right", va="bottom", fontsize=7, color=STEEL)
        dim(a, GUIDE + 60, CLEAR_TOP + GUIDE, GUIDE + 60, RAIL + 191, f"{RAIL + 191 - CLEAR_TOP - GUIDE:.0f} spare", 4)
    a.text(GUIDE + 240, 2060, h["room_label"], ha="right", fontsize=7, fontweight="bold")
    a.text(-WALL - 260, 2060, h["other_label"], ha="left", fontsize=7, fontweight="bold")
    dim(a, -WALL - 40, DECK_BOT, -WALL - 40, CLEAR_TOP, f"{CLEAR_TOP - DECK_BOT:.0f}", -4)
    a.set_xlim(-WALL - 270, GUIDE + 250)
    a.set_ylim(2040, 2640)


def sheet(h, fn):
    f = plt.figure(figsize=(16, 11))
    g = f.add_gridspec(2, 3, width_ratios=[1.45, 0.75, 0.9], height_ratios=[1, 1], wspace=0.08, hspace=0.12)
    a1, a2, a3, a4 = f.add_subplot(g[0, 0]), f.add_subplot(g[0, 1]), f.add_subplot(g[1, 0:2]), f.add_subplot(g[:, 2])
    view(a1, "A. Room face, where the panel runs (panel shown open; closed position dotted)")
    view(a2, "B. Other face")
    view(a3, "C. Plan section at rail height")
    view(a4, "D. Section through the track centre line")
    room_face(a1, h)
    lounge_face(a2, h)
    plan(a3, h)
    section(a4, h)
    f.suptitle(h["title"], x=0.02, y=0.985, ha="left", fontsize=13, fontweight="bold")
    f.text(0.02, 0.012, NOTE, fontsize=8, color="#444")
    f.text(0.02, 0.028, h["notes"], fontsize=8, color="#222")
    f.savefig(os.path.join(HERE, fn), bbox_inches="tight", metadata={"Date": None})
    plt.close(f)


# Swing allowance on the inside of a curve for the can car (0.14 m truck centres) or an 85 ft car's ends
# (0.30 m body, 0.21 m truck centres) at the 0.46 m (18 in) minimum radius: about 6 mm for the can, 12 mm for the
# 85 ft car's ends on a 37 mm body. The can car governs: half-width 33 + 6 = 39 mm. Rounded up to 6 mm.
HATCH1 = dict(
    title="HW-1  Hatch 1, wellness room north wall (W1, under beam 8): wall opening, both faces (E)",
    clear_w=125, rough_w=150, swing=0, studs=[-75 - 41, 75], back_left=220,
    tracks_room=[0], tracks_lounge=[0],
    sleeves=[("T", -60, 33), ("L", 25, 42), ("D", 72, 33)],
    room_label="wellness room", other_label="lounge", beam=True,
    plan_dims=[(-62.5, 90, 62.5, 90, "125", 4)],
    notes=("One straight track (PR #289). Clear 125 = can car 66 + 29.5 each side, above the 25 mm finger gap. "
           "Bypass turnout about 0.2 m from the hatch (PR #289): check it is clear of the panel and frame. "
           "Sleeves T (track) 25, L (12 V, 24 V, stops) 32, D (data) 25 trade size, T at least 50 from the others; no 120 V."),
)
# Hatch 2: the two legs drawn straight from where they meet, 270 mm inside the room face (turnout moved 0.17 m,
# turning design section 3), through 95 mm apart at the panel. They are then about 145 mm apart at the other face,
# inside Ron's 120 to 200 mm. The rough opening is sized for 200 mm.
T2_TURNOUT = GUIDE / 2 + 270
T2_OTHER = 47.5 * (T2_TURNOUT + WALL) / (T2_TURNOUT - GUIDE / 2)
HATCH2 = dict(
    title="HW-2  Hatch 2, wellness room south wall: wall opening for two tracks, both faces (E)",
    clear_w=250, rough_w=350, swing=6, studs=[-175 - 41, 175], back_left=330,
    tracks_room=[-47.5, 47.5], tracks_lounge=[-T2_OTHER, T2_OTHER], turnout_y=T2_TURNOUT,
    sleeves=[("T", -95, 33), ("L", 0, 42), ("D", 60, 33)],
    room_label="wellness room", other_label="lounge (towards T-E)", beam=False,
    plan_dims=[(-47.5, 120, 47.5, 120, "95 at the panel", 4), (-T2_OTHER, -WALL - 50, T2_OTHER, -WALL - 50, f"about {2 * T2_OTHER:.0f} drawn (Ron: 120 to 200)", -4)],
    notes=("Two tracks after the turnout moved 0.17 m towards B: about 95 apart at the panel, 120 to 200 at the other "
           "face, crossing on a slant (Ron's estimates; legs drawn straight from 270 inside the room). Clear 250 at the "
           "panel = 95 + 2 x 39 swept half-width + 38.5 each side. Rough opening 350 = 200 + 2 x 39 + 36 each side. Headroom at hatch 2 not known: site list."),
)

if __name__ == "__main__":
    sheet(HATCH1, "HW-1-hatch-1-opening.svg")
    sheet(HATCH2, "HW-2-hatch-2-opening.svg")
