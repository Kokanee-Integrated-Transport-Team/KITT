"""Gondola wall lift test: wiring sheet for both hardware options, letter paper, portrait.
Pin numbers match gondola_lift_test.py. Rev H connector names are from the Rev H netlist (board.py).
Same layout and style as ../bdt1_bench_test_kit/draw_wiring_bench.py.
Not built, not tested.   py -B draw_wiring_lift.py
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
OUT = HERE + "/wiring_lift.png"

fig = plt.figure(figsize=(8.5, 11), dpi=200)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 85)
ax.set_ylim(0, 110)
ax.axis("off")

BLUE, GREY, RED, GREEN, AMB, INK = "#1f4e9c", "#555555", "#b3261e", "#1d6b3a", "#9a5b00", "#222222"
TS, LS, PS = 7.6, 6.3, 6.6       # title, line and pin label sizes, points


def box(x, y, w, h, title, lines, edge=GREY, face="white", dash=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.1,rounding_size=0.5", fc=face, ec=edge, lw=1.1,
                                ls=(0, (4, 2)) if dash else "-"))
    ax.text(x + 0.6, y + h - 0.6, title, fontsize=TS, fontweight="bold", va="top", color=edge)
    for i, t in enumerate(lines):
        ax.text(x + 0.6, y + h - 2.25 - i * 1.42, t, fontsize=LS, va="top", color=INK)


def wire(x1, x2, y, color=GREY, dash=False, lw=1.3):
    ax.plot([x1, x2], [y, y], color=color, lw=lw, ls=(0, (4, 2)) if dash else "-", solid_capstyle="round")


def board(x, y, w, h, title, sub):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.1,rounding_size=0.6", fc="#eaf1fb", ec=BLUE, lw=1.6))
    ax.text(x + w / 2, y + h - 0.7, title, fontsize=8.6, fontweight="bold", ha="center", va="top", color=BLUE)
    ax.text(x + w / 2, y + h - 2.3, sub, fontsize=LS, ha="center", va="top", color=BLUE)


def pin(x, y, text, side, color=GREY):
    ax.text(x + (0.5 if side == "l" else -0.5), y, text, fontsize=PS, va="center", ha="left" if side == "l" else "right",
            fontweight="bold", color=color)


# ------------------------------------------------------------------ heading
ax.text(3, 107.6, "Gondola wall lift: test wiring", fontsize=14, fontweight="bold", color=INK)
ax.text(3, 105.6, "Two hardware options for gondola_lift_test.py. Lift electrics only. Not built, not tested. 2026-12-23",
        fontsize=6.6, color=GREY)
ax.text(3, 104.2, "Dashed boxes are optional and are turned on by a flag in the script. Both limit switches: common (C) and normally open (NO) contact.",
        fontsize=6.6, color=GREY)

# ================================================================== OPTION A
ax.text(3, 101.6, 'OPTION A   BOARD = "REVH"   Rev H control board (ordered, not delivered), 24 V', fontsize=9.6, fontweight="bold", color=BLUE)
bx, by, bw, bh = 31, 60.5, 23, 39.5
board(bx, by, bw, bh, "REV H BOARD", "ESP32-S3-Zero + TMC2209. STEP GP6, DIR GP5,\nEN GP4, driver UART GP43 (write only)")

left = [
    (89.6, "J21  IN1  GP13", "TOP limit switch (home)", ["Lever microswitch on the top end mount.", "C and NO to SIG and GND. Made = low."], GREY, False),
    (82.7, "J22  IN2  GP12", "BOTTOM limit switch (over-travel)", ["Same, on the bottom end mount. Trips", "about 3 below the pick-up position."], GREY, False),
    (75.8, "J24  IN4  GP10", "Light beam, TOP stop (optional)", ["Receiver: red V, white SIG, black GND.", "Emitter: red V, black GND. JP2 set to 5V."], GREEN, True),
    (68.9, "J26  IN6  GP8", "Light beam, PICK-UP stop (optional)", ["Receiver white SIG, black GND. Both reds", "to J9 pin 1 (5V); emitter black to J9 pin 3."], GREEN, True),
    (62.0, "J8  LED1  GP7", "PICK-UP lamps, 2 x 3 LEDs (optional)", ["5V, DAT, GND. Both lamps on the same", "three wires: DAT to DIN of each lamp."], AMB, True),
]
for y, port, title, lines, col, dash in left:
    box(2, y, 25.5, 6.2, title, lines, edge=col, dash=dash)
    wire(27.6, bx - 0.1, y + 3.1, color=col, dash=dash)
    pin(bx, y + 3.1, port, "l", col)

right = [
    (90.2, "J1  24 V IN", "24 V DC supply, 3 A or more", ["+ and - to the screw terminal. The board", "has its own 3 A fuse (F1)."], RED, False),
    (84.0, "J2  MOTOR SW", "Motor supply link or switch", ["Nothing on J2 = no motor supply.", "Fit a wire link or a switch."], GREY, False),
    (77.8, "J3  MOTOR", "NEMA 17 on the lead screw, 4 wires", ["Pads B1 B2 A1 A2: one coil on B1 B2, the", "other on A1 A2. Plug in with 24 V off."], GREY, False),
    (71.6, "J6  STOP", "STOP button, closed to run", ["Normally closed contact. Open wire or no", "button reads STOP. A link also works."], RED, False),
    (65.4, "USB-C on the Zero", "PC with Thonny", ["Through an inline USB isolator whenever", "24 V is on (Rev H README)."], BLUE, False),
]
for y, port, title, lines, col, dash in right:
    h = 5.6 if lines else 3.0
    box(57.5, y, 25.5, h, title, lines, edge=col, dash=dash)
    wire(bx + bw + 0.1, 57.4, y + h / 2, color=col, dash=dash)
    pin(bx + bw, y + h / 2, port, "r", col)
pin(bx + bw, 62.4, "J9 pins 1, 3: 5V, GND", "r", GREEN)

notes_a = [
    "A1. Set the run current with the Vref trimmer on the TMC2209 (design value 0.5 A RMS, est.). The script lowers it over UART for homing and standstill.",
    "A2. J8 and J9 are the 5 V lamp outputs (data through the board buffer). J9 is used here only as a 5 V and GND tap for the pick-up beam pair.",
    "A3. JP2 is open as made: bridge its centre pad to the 5V pad before the top beam is plugged in. Fan output J7 and inputs IN3 and IN5 are not used.",
]
for i, t in enumerate(notes_a):
    ax.text(3, 58.9 - i * 1.5, t, fontsize=6.2, va="top", color=INK)

ax.plot([2, 83], [54.0, 54.0], color="#999999", lw=0.8)

# ================================================================== OPTION B
ax.text(3, 52.2, 'OPTION B   BOARD = "BREADBOARD"   on hand now: 30 pin ESP32 DevKit + A4988 on a breadboard, 12 V', fontsize=9.6, fontweight="bold", color=BLUE)
ex, ey, ew, eh = 29.5, 12.0, 13.5, 37.5
board(ex, ey, ew, eh, "ESP32 DevKit", "30 pin, right\nside header")
dx, dy, dw, dh = 49.0, 18.5, 11.5, 31.0
board(dx, dy, dw, dh, "A4988", "driver\nmodule")

leftb = [
    (41.0, "GPIO19", "TOP limit switch (home)", ["C to GND, NO to GPIO19.", "Reads made (low) with the cart on it."], GREY, False),
    (34.4, "GPIO18", "BOTTOM limit switch (over-travel)", ["C to GND, NO to GPIO18."], GREY, False),
    (27.8, "GPIO5  +  3V3", "STOP button, closed to run", ["Normally closed contact between GPIO5", "and 3V3. Open reads STOP. A link also works."], RED, False),
    (21.2, "GPIO4  (VIN, GND)", "Light beam, TOP stop (optional)", ["Receiver white to GPIO4. Reds to VIN (5 V", "from USB). Blacks to GND."], GREEN, True),
    (14.6, "GPIO15  (VIN, GND)", "Light beam, PICK-UP stop (optional)", ["Receiver white to GPIO15. Reds to VIN.", "Blacks to GND."], GREEN, True),
]
for y, port, title, lines, col, dash in leftb:
    box(2, y, 24.0, 5.8, title, lines, edge=col, dash=dash)
    wire(26.1, ex - 0.1, y + 2.9, color=col, dash=dash)
    pin(ex, y + 2.9, port, "l", col)

# ESP32 to A4988
links = [
    (40.6, "GPIO23", "STEP", GREY, ""),
    (37.6, "GPIO22", "DIR", GREY, ""),
    (34.6, "GPIO21", "ENABLE", AMB, "+ 10 k to 3V3"),
    (31.6, "3V3", "VDD", RED, ""),
    (28.6, "3V3", "MS1 MS2 MS3", RED, "all three"),
    (22.6, "GND", "GND", INK, ""),
]
for y, a, b, col, note in links:
    wire(ex + ew + 0.1, dx - 0.1, y, color=col)
    pin(ex + ew, y, a, "r", col)
    pin(dx, y, b, "l", col)
    if note:
        ax.text((ex + ew + dx) / 2, y + 0.45, note, fontsize=5.4, ha="center", va="bottom", color=col)
pin(dx, 25.6, "RESET-SLEEP", "l", GREY)
ax.text(dx + 0.5, 24.35, "joined together", fontsize=5.4, va="center", color=GREY)

rightb = [
    (40.0, 43.2, "VMOT, GND", "12 V DC supply", ["+ through a 2 A fuse", "to VMOT, - to GND.", "470 uF across VMOT", "and GND, at the driver."], RED),
    (29.0, 32.0, "1A 1B  2A 2B", "NEMA 17, 4 wires", ["One coil on 1A 1B,", "the other on 2A 2B.", "Never unplug with", "12 V on."], GREY),
]
for y, yw, port, title, lines, col in rightb:
    box(69.5, y, 13.5, 9.6, title, lines, edge=col)
    wire(dx + dw + 0.1, 69.4, yw, color=col)
    ax.text(dx + dw + 0.4, yw + 0.5, port, fontsize=5.9, va="bottom", ha="left", fontweight="bold", color=col)

box(64.5, 17.6, 18.5, 9.4, "PICK-UP lamps (optional)", ["2 x 3 LEDs, WS2812 strip.", "DIN of both lamps to GPIO17", "through 330 ohm. 5V to VIN,", "GND to GND."], edge=AMB, dash=True)
ax.plot([ex + ew + 0.1, 47.0, 47.0, 64.4], [20.3, 20.3, 16.9, 16.9], color=AMB, lw=1.3, ls=(0, (4, 2)))
ax.plot([64.4, 66.0, 66.0], [16.9, 16.9, 17.5], color=AMB, lw=1.3, ls=(0, (4, 2)))
pin(ex + ew, 20.3, "GPIO17", "r", AMB)
box(50.5, 10.4, 16.5, 5.0, "PC with Thonny", ["USB to the DevKit. It powers the", "DevKit, the beams and the lamps."], edge=BLUE)
wire(ex + ew + 0.1, 50.4, 13.4, color=BLUE)
pin(ex + ew, 13.4, "USB", "r", BLUE)

notes_b = [
    "B1. All grounds joined: DevKit GND, A4988 logic GND, A4988 motor GND and 12 V supply minus.",
    "B2. The 10 k resistor from ENABLE to 3V3 keeps the driver off while the ESP32 is reset or not running (ENABLE is active low).",
    "B3. The A4988 has ONE current, set by its trimmer, also at standstill. Turn the trimmer down before the first run. The motor gets warm while it holds.",
    "B4. Same pins as the unloader kit (STEP 23, DIR 22, ENABLE 21, switches 19 and 18, STOP 5, beams 4 and 15). New: GPIO17 for the lamps. GPIO5 and GPIO15 are boot strapping pins.",
]
for i, t in enumerate(notes_b):
    ax.text(3, 8.6 - i * 1.5, t, fontsize=6.0, va="top", color=INK)

ax.text(3, 2.2, "Before the motor is plugged in: run the script, press w, and work both limit switches, the STOP button and each beam by hand. Each must change on screen.",
        fontsize=6.2, fontweight="bold", va="top", color=RED)

fig.savefig(OUT, facecolor="white")
print("wrote", OUT)
