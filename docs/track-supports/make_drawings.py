"""Draws the support sheets (SVG). Needs matplotlib. Run: python make_drawings.py
Sizes in mm. Estimates and drawing readings, not site measurements. Not for construction."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle as R, Arc

HERE = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "svg.hashsalt": "kitt", "svg.fonttype": "path"})
CON, STEEL, PLY, RED, BLUE = "#d9d9d6", "#5b7083", "#d8b07a", "#b3261e", "#1f5fa8"
NOTE = "Not for construction. Estimates and drawing readings, no site measurements. Second engineer's check required (D-552)."


def sheet(title, w=12, h=7.5):
    f, a = plt.subplots(figsize=(w, h))
    a.set_aspect("equal"); a.axis("off")
    a.set_title(title, loc="left", fontsize=13, fontweight="bold")
    f.text(0.02, 0.015, NOTE, fontsize=8, color="#444")
    return f, a


def box(a, x, y, w, h, c, **k):
    a.add_patch(R((x, y), w, h, facecolor=c, edgecolor="#222", lw=0.8, **k))


def dim(a, x1, y1, x2, y2, t, off=0, side="center"):
    a.annotate("", (x1, y1), (x2, y2), arrowprops=dict(arrowstyle="<->", lw=0.8, color=BLUE))
    v = abs(x1 - x2) < 1
    a.text((x1 + x2) / 2 + (off if v else 0), (y1 + y2) / 2 + (0 if v else off), t, color=BLUE,
           ha=("left" if off >= 0 else "right") if v else "center", va="center" if v else "bottom", fontsize=9)


def lead(a, txt, xy, at, ha="left"):
    a.annotate(txt, xy, at, ha=ha, va="center", fontsize=9, arrowprops=dict(arrowstyle="-|>", lw=0.7, color="#222"))


def save(f, n):
    f.savefig(os.path.join(HERE, n), bbox_inches="tight", metadata={"Date": None})
    plt.close(f)


DT, PB, CB, TB = 2285, 2267, 2185, 2144     # deck top, deck bottom, carrier bottom, trapeze bottom


def shelf(a, cx, half, carriers, tracks):
    box(a, cx - half, PB, 2 * half, 18, PLY)
    for s in (-1, 1):
        box(a, cx + s * (half + 6) - 6, PB, 12, 118, PLY)
        box(a, cx + s * carriers - 20.5, CB, 41, 82, STEEL)
    for t in tracks:
        box(a, t - 17, DT, 34, 12, "#8a6d4b")
        for s in (-1, 1):
            box(a, t + s * 8.8 - 1, DT + 12, 2, 3, "#111")
        a.add_patch(R((t - 33, RAIL), 66, 80, fill=False, ls="--", ec="#777", lw=0.8))


RAIL = 2300
ft = 304.8

# 1 plan, phases 1 and 2. Building feet from the layout study: X east, Y south.
f, a = sheet("TS-1  Support plan, Phases 1 and 2 (schematic)", 13, 11.5)
X = lambda x: (x - 50) * ft
Y = lambda y: -y * ft
P1, P2, GRN = "#1a9fd8", "#0000aa", "#2e7d32"
for n, x in ((6, 50), (7, 60), (8, 70), (9, 80)):
    box(a, X(x) - 355, Y(34), 710, Y(0) - Y(34), CON)
    a.text(X(x), Y(-0.6), f"beam {n}", ha="center", fontsize=9)
for y0, y1 in ((12.2, 14.6), (24.9, 27.3)):
    for x0, x1 in ((51.17, 58.83), (61.17, 68.83), (71.17, 78.83)):
        a.add_patch(R((X(x0), Y(y1)), (x1 - x0) * ft, (y1 - y0) * ft, facecolor="#eef0ea", ec="#aaa", lw=.6, hatch=".."))
for x0, y0, w, h in ((68.9, 14.2, .4, 14.2), (69.3, 14.5, 9.5, .3), (50.8, 34.1, .4, 13.3)):
    box(a, X(x0), Y(y0), w * ft, h * ft, "#f3c6c0")
a.plot([X(78.8)] * 2, [Y(34), Y(0)], color="#333", lw=2.5)


def loop(x0, y0, x1, y1, c, r=559, ne=True):
    l, rr, t, b = X(x0), X(x1), Y(y0), Y(y1)
    for q in (t, b):
        a.plot([l + r, rr - r], [q, q], color=c, lw=2.6)
    for q in (l, rr):
        a.plot([q, q], [b + r, t - r], color=c, lw=2.6)
    for cx, cy, t0 in ((l + r, b + r, 180), (rr - r, b + r, 270), (rr - r, t - r, 0), (l + r, t - r, 90)):
        if t0 == 0 and not ne:
            continue
        a.add_patch(Arc((cx, cy), 2 * r, 2 * r, theta1=t0, theta2=t0 + 90, color=c, lw=2.6))


loop(50, 16, 77.36, 30.5, P2, ne=False)
a.plot([X(77.36)] * 2, [Y(12.53), Y(18)], color=P2, lw=2.6)
loop(65.5, 2.5, 77.36, 16, P1)
a.plot([X(70.06), X(70.7), X(74.6), X(75.25)], [Y(2.5), Y(2.7), Y(2.7), Y(2.5)], color=P1, lw=1.6)
a.plot([X(60.3), X(65.5)], [Y(16)] * 2, color=P1, lw=2.6)


def hang(x, y, w, h, n):
    a.add_patch(R((X(x) - w / 2, Y(y) - h / 2), w, h, facecolor="#cfe3f7", edgecolor=BLUE, lw=1.4, alpha=.85, zorder=4))
    a.text(X(x) - w / 2 - 40, Y(y) - h / 2 - 40, n, color=BLUE, fontweight="bold", fontsize=10, ha="right", va="top", zorder=5)


hang(70.5, 2.6, 90, 440, "H1"); hang(70, 16, 500, 340, "H2"); hang(60, 16, 500, 340, "H3")
for i, (y, h) in enumerate(((16.508, 650), (20.8, 500), (24.0, 500), (29.992, 650)), 4):
    hang(50, y, 340, h, f"H{i}")
hang(60, 30.5, 500, 340, "H8"); hang(70, 30.5, 500, 340, "H9")
rails = [(61.17, 68.83, y) for y in (2.5, 7.4, 11.6, 15.2)] + [(71.17, 78.8, y) for y in (3.6, 7.0, 11.6, 15.2, 21.1, 24.4, 27.8, 29.4)]
for i, (x0, x1, y) in enumerate(rails, 1):
    a.plot([X(x0), X(x1)], [Y(y)] * 2, color=GRN, lw=3.2, zorder=3)
    a.text(X(x0 + .5), Y(y) + (60 if i != 12 else -190), f"R{i}", color=GRN, fontweight="bold", fontsize=10)
for x, y, t in ((72.3, 1.5, "A, fridge and lift"), (74.3, 8.9, "B, lift"), (62.0, 5.2, "LOUNGE"), (71.6, 5.7, "WELLNESS\nROOM"), (54.5, 22.5, "KITCHEN"), (73.8, 18.2, "POOL TABLE")):
    a.text(X(x), Y(y), t, fontsize=8.5, color="#555")
lead(a, "hatch 1", (X(69.1), Y(2.5)), (X(66.3), Y(-0.9)))
lead(a, "hatch 2, two tracks\n(proposed)", (X(77.36), Y(14.35)), (X(82.4), Y(14.35)))
lead(a, "existing east wall,\nno fixings", (X(78.8), Y(20)), (X(82.4), Y(20)))
lead(a, "wall passage (Phase 2)", (X(51), Y(30.3)), (X(52), Y(35.2)))
lead(a, "duct enclosure,\ncarries nothing", (X(55), Y(13.4)), (X(51.5), Y(9.5)))
dim(a, X(50), Y(-2), X(60), Y(-2), "3050 (10 ft)", 60)
dim(a, X(65.5), Y(-2), X(77.36), Y(-2), "about 3600 (12 ft)", 60)
dim(a, X(47.4), Y(16), X(47.4), Y(30.5), "about 4400\n(14 ft 6 in)", -60)
a.text(X(48), Y(37.2), "Light blue: Phase 1 track    Dark blue: Phase 2 track    Blue boxes H: beam hangers    Green R: cross rails between beam sides\nPhase 1: H1 to H3, R1 to R8. Phase 2 adds H4 to H9, R9 to R12. Provisional: the layout may still change.", fontsize=9)
a.set_xlim(X(43.5), X(87.5)); a.set_ylim(Y(37.8), Y(-3.4))
save(f, "TS-1-plan.svg")

# 2 type H
f, a = sheet("TS-2  Type H: beam hanger, single track", 13, 7)
box(a, -420, 2591, 840, 190, CON); a.text(0, 2690, "concrete beam (seen along the track)", ha="center")
for s in (-1, 1):
    box(a, s * 170 - 20.5, TB, 41, 2591 - TB, STEEL)
    box(a, s * 170 - 75, 2583, 150, 8, "#333")
    for q in (-50, 50):
        a.plot([s * 170 + q] * 2, [2578, 2641], color=RED, lw=2)
box(a, -230, TB, 460, 41, STEEL)
shelf(a, 0, 125, 105, (0,))
dim(a, -330, 2300, -330, 2591, "291", -12)
a.plot([-345, -40], [2300, 2300], color=BLUE, lw=.5)
dim(a, -170, 2080, 170, 2080, "340", 8)
dim(a, -125, 2020, 125, 2020, "deck 250", 8)
lead(a, "2 anchors a post, 100 apart\nhole 60 deep at most, after the scan", (220, 2620), (330, 2540))
lead(a, "post 41x41 steel strut", (190, 2480), (330, 2450))
lead(a, "catch edge, 100 above the deck", (137, 2370), (330, 2370))
lead(a, "fire-retardant plywood, 18", (110, 2276), (330, 2300))
lead(a, "carrier rail 41x82, two", (120, 2225), (330, 2230))
lead(a, "trapeze 41x41, nuts and shims\nset the level", (200, 2160), (330, 2150))
a.text(330, 2030, "Lowest steel 2144 above the floor.\nDashed: car with a can on its side, about 66 wide and 80 high.", fontsize=9)
ox = 1500
box(a, ox - 355, 2591, 710, 190, CON); a.text(ox, 2690, "beam 710 wide (side view)", ha="center")
for s in (-1, 1):
    box(a, ox + s * 250 - 20.5, TB, 41, 2591 - TB, STEEL)
    box(a, ox + s * 250 - 40, 2583, 80, 8, "#333")
box(a, ox - 520, CB, 1040, 82, STEEL); a.plot([ox, ox], [CB, CB + 82], color="w", lw=1.5)
box(a, ox - 520, PB, 1040, 118, PLY); a.plot([ox, ox], [PB, PB + 118], color="#222", lw=1.2)
a.plot([ox - 520, ox + 520], [2300, 2300], color="#111", lw=1, ls=":")
a.plot([ox - 235, ox + 235], [2575, 2400], color=STEEL, lw=4)
lead(a, "side diagonal, both sides", (ox + 120, 2443), (ox + 330, 2520))
dim(a, ox - 250, 2080, ox + 250, 2080, "500", 8)
lead(a, "carrier splice and deck joint\nunder the beam centre", (ox, 2230), (ox + 80, 2020))
a.text(ox - 505, 2305, "rail", fontsize=8)
a.set_xlim(-450, 2260); a.set_ylim(1960, 2800)
save(f, "TS-2-type-H.svg")

# 3 type R
f, a = sheet("TS-3  Type R: cross rail over the east leg", 13, 7)
W = 2340
box(a, -400, 2591, 400, 711, CON); a.text(-200, 2950, "beam 8", ha="center")
box(a, W, 2591, 400, 711, CON); a.text(W + 200, 2950, "beam 9", ha="center")
box(a, W, 1850, 120, 741, "#eee"); a.text(W + 140, 2200, "existing\neast wall", fontsize=9)
a.add_patch(R((-400, 3302), W + 800, 40, facecolor="#f3b7b1", edgecolor=RED, hatch="///", lw=.8))
a.text(W / 2, 3365, "SPRAYED CEILING FINISH: DO NOT TOUCH. Keep 150 clear. Treat as hazardous.", color=RED, ha="center", fontweight="bold")
rb = 2800
box(a, 0, rb, W, 82, STEEL)
for x in (0, W - 60):
    box(a, x, rb - 60, 60, 60, "#333")
c = W - 530
for s in (-1, 1):
    box(a, c + s * 290 - 20.5, TB, 41, rb - TB, STEEL)
box(a, c - 340, TB, 680, 41, STEEL)
shelf(a, c, 250, 225, (c - 100, c + 100))
a.plot([c + 290, c + 290 + 200], [rb - 200, rb], color=STEEL, lw=5)
box(a, 1080, 2690, 60, 45, "#fff7c2"); a.plot([1110, 1110], [2735, 3302], color="#888", lw=1)
lead(a, "hanging light: rail passes over it", (1110, 2712), (330, 2690))
lead(a, "knee brace, wall side", (c + 390, rb - 100), (1900, 3130))
lead(a, "angle, 2 anchors into the beam side,\nhole 60 deep at most", (40, rb - 20), (120, 2520))
dim(a, 0, 3000, W, 3000, "2340 between beam sides", 12)
dim(a, c + 100, 2060, W, 2060, "430", 10)
dim(a, c - 100, 2060, c + 100, 2060, "200", 10)
dim(a, c - 250, 1960, c + 250, 1960, "deck 500", 10)
a.text(60, 2240, "Rail underside anywhere from\n2620 to 3070, set on site to\nclear the lights", fontsize=9)
a.set_xlim(-430, W + 430); a.set_ylim(1840, 3430)
save(f, "TS-3-type-R.svg")

# 4 deck piece
f, a = sheet("TS-4  Deck piece S, from below and at the joint", 13, 6.5)
L = 1525
box(a, 0, 0, L, 274, PLY)
for y in (32, 242):
    a.add_patch(R((-60, y - 20.5), L + 120, 41, fill=False, ec=STEEL, ls="--", lw=1.2))
for x in (150, 760, 1375):
    for y in (32, 242):
        a.plot(x, y, "o", color=RED, ms=5)
for x in (400, 1125):
    box(a, x - 40, 100, 80, 74, "#fff")
box(a, 60, 112, 90, 50, "#cde8cd"); box(a, L - 150, 112, 90, 50, "#cde8cd")
box(a, 660, 100, 210, 74, "#fff")
a.text(765, 137, "SUP-P1-S-01\n11 kg  ->", ha="center", va="center", fontsize=6.5)
dim(a, 0, -60, L, -60, "1525 at most", 12)
dim(a, L + 90, 0, L + 90, 274, "274", 12)
lead(a, "6 bolts down into the carrier rails", (150, 242), (60, 380))
lead(a, "reader pocket, where needed; reading\nbeside steel to be bench tested", (1125, 174), (900, 400))
lead(a, "plug at each end", (100, 112), (180, -160))
ox, oy = 1950, 60
box(a, ox, oy, 300, 60, PLY); box(a, ox + 303, oy, 300, 60, PLY)
box(a, ox + 180, oy - 45, 246, 45, STEEL)
for x in (ox + 235, ox + 370):
    a.plot([x, x], [oy - 45, oy + 40], color=RED, lw=3)
a.plot([ox, ox + 603], [oy + 85] * 2, color="#111", lw=2); a.plot([ox + 301.5] * 2, [oy + 79, oy + 91], color="w", lw=2)
a.text(ox + 300, oy + 190, "Joint, side view (not to scale)", ha="center", fontweight="bold")
a.text(ox, oy - 170, "Two 8 mm steel dowels line up the decks.\nRail step 0.25 or less, rail gap 0.5 or less.\nNever inside a turnout, hatch or machine zone.", fontsize=9)
a.set_xlim(-120, 2620); a.set_ylim(-240, 470)
save(f, "TS-4-deck-piece.svg")

# 5 wall passage
f, a = sheet("TS-5  Passage W through the new kitchen west wall (Phase 2), and backing", 13, 7)
box(a, -900, 2591, 1800, 160, CON); a.text(0, 2670, "beam 6 above the wall", ha="center")
box(a, -900, 1900, 1800, 691, "#f7f3ee")
a.add_patch(R((-325, 2110), 650, 380, facecolor="white", edgecolor=RED, lw=2))
shelf(a, 35, 125, 105, (35,))
for x0 in (-820, 460):
    a.add_patch(R((x0, 2100), 360, 400, facecolor="#e6d3b3", edgecolor="#7a5a2b", ls="--", lw=1))
    a.text(x0 + 180, 2300, "backing inside\nthe wall\n(for the fallback\nbrackets)", ha="center", va="center", fontsize=9)
dim(a, -325, 2050, 325, 2050, "framed opening 650", 10)
dim(a, 360, 2110, 360, 2490, "380", 10)
a.text(-880, 1945, "Ask before the wall is framed: header and sill in steel stud, pipes kept out of the opening, and the upper cupboard next to it left out or cut short.\nThe track is still in its curve here, so it crosses at a slant: 35 to 95 off the leg line. The shelf doesn't touch the wall.", fontsize=9)
a.set_xlim(-920, 920); a.set_ylim(1880, 2770)
save(f, "TS-5-wall-passage.svg")
