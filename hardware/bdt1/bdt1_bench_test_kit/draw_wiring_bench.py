"""Glacier Station bench test: wiring sheet for both hardware options, letter paper, portrait.
Pin numbers match unloader_bench_test.py. Rev H connector names are from the Rev H netlist (board.py).
Not built, not tested.   py -B draw_wiring_bench.py
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
OUT = HERE + "/wiring_bench.png"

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
ax.text(3, 107.6, "Glacier Station unloader: bench test wiring", fontsize=14, fontweight="bold", color=INK)
ax.text(3, 105.6, "Two hardware options for unloader_bench_test.py. Bench only: no train running, no track power. Not built, not tested. 2026-12-22",
        fontsize=6.6, color=GREY)
ax.text(3, 104.2, "Dashed boxes are optional and are turned on by a flag in the script. All switches: common (C) and normally open (NO) contact.",
        fontsize=6.6, color=GREY)

# ================================================================== OPTION A
ax.text(3, 101.6, 'OPTION A   BOARD = "REVH"   Rev H control board (ordered, not delivered), 24 V', fontsize=9.6, fontweight="bold", color=BLUE)
bx, by, bw, bh = 31, 60.5, 23, 39.5
board(bx, by, bw, bh, "REV H BOARD", "ESP32-S3-Zero + TMC2209. STEP GP6, DIR GP5,\nEN GP4, driver UART GP43 (write only)")

left = [
    (89.6, "J21  IN1  GP13", "HOME switch, room plate", ["Lever microswitch. C and NO to SIG and GND.", "Reads made (low) with the plate at HOME."], GREY, False),
    (82.7, "J22  IN2  GP12", "HOME switch, wall plate", ["Same. Lead runs along a tie bar, over the", "track, tied at every notch."], GREY, False),
    (75.8, "J24  IN4  GP10", "Light beam 1, over the car (optional)", ["Receiver: red V, white SIG, black GND.", "Emitter: red V, black GND. JP2 set to 5V."], GREEN, True),
    (68.9, "J26  IN6  GP8", "Light beam 2, ramp end (optional)", ["Receiver white SIG, black GND. Both reds", "to J8 pin 1 (5V); emitter black to J8 pin 3."], GREEN, True),
    (62.0, "J23 IN3 GP11, J25 IN5 GP9", "IN switches, room and wall (optional)", ["C and NO to SIG and GND. J25 works only", "after JP3 is cut 1-2 and bridged 2-3."], AMB, True),
]
for y, port, title, lines, col, dash in left:
    box(2, y, 25.5, 6.2, title, lines, edge=col, dash=dash)
    wire(27.6, bx - 0.1, y + 3.1, color=col, dash=dash)
    pin(bx, y + 3.1, port, "l", col)

right = [
    (90.2, "J1  24 V IN", "24 V DC supply, 3 A or more", ["+ and - to the screw terminal. The board", "has its own 3 A fuse (F1)."], RED, False),
    (84.0, "J2  MOTOR SW", "Motor supply link or switch", ["Nothing on J2 = no motor supply.", "Fit a wire link or a switch."], GREY, False),
    (77.8, "J3  MOTOR", "NEMA 17, 4 wires", ["Pads B1 B2 A1 A2: one coil on B1 B2, the", "other on A1 A2. Plug in with 24 V off."], GREY, False),
    (71.6, "J6  STOP", "STOP button, closed to run", ["Normally closed contact. Open wire or no", "button reads STOP. A link also works."], RED, False),
    (65.4, "USB-C on the Zero", "PC with Thonny", ["Through an inline USB isolator whenever", "24 V is on (Rev H README)."], BLUE, False),
    (61.0, "J9  LED2  GP3", "OK output (optional), to a meter", [], GREEN, True),
]
for y, port, title, lines, col, dash in right:
    h = 5.6 if lines else 3.0
    box(57.5, y, 25.5, h, title, lines, edge=col, dash=dash)
    wire(bx + bw + 0.1, 57.4, y + h / 2, color=col, dash=dash)
    pin(bx + bw, y + h / 2, port, "r", col)

notes_a = [
    "A1. Set the lift current with the Vref trimmer on the TMC2209, by scale. The script lowers it over UART for the approach, hold and opening.",
    "A2. Fan output J7 is not used on the bench. Inputs have 10 k pull-ups on the board. The switch leads are at 3.3 V only.",
    "A3. JP2 is open as made: bridge its centre pad to the 5V pad before beam 1 is plugged in. JP3 is changed only if the IN switches are fitted.",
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
    (41.0, "GPIO19", "HOME switch, room plate", ["C to GND, NO to GPIO19.", "Reads made (low) with the plate at HOME."], GREY, False),
    (34.4, "GPIO18", "HOME switch, wall plate", ["C to GND, NO to GPIO18."], GREY, False),
    (27.8, "GPIO5  +  3V3", "STOP button, closed to run", ["Normally closed contact between GPIO5", "and 3V3. Open reads STOP. A link also works."], RED, False),
    (21.2, "GPIO4  (VIN, GND)", "Light beam 1, over the car (optional)", ["Receiver white to GPIO4. Reds to VIN (5 V", "from USB). Blacks to GND."], GREEN, True),
    (14.6, "GPIO15  (VIN, GND)", "Light beam 2, ramp end (optional)", ["Receiver white to GPIO15. Reds to VIN.", "Blacks to GND."], GREEN, True),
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

box(69.5, 19.0, 13.5, 7.6, "Also", ["GPIO17, GPIO16: IN", "switches (optional).", "GPIO2: OK light", "(DevKit blue LED)."], edge=GREEN, dash=True)
box(50.5, 11.6, 16.5, 5.0, "PC with Thonny", ["USB to the DevKit. It powers", "the DevKit and the beams."], edge=BLUE)
wire(ex + ew + 0.1, 50.4, 14.0, color=BLUE)
pin(ex + ew, 14.0, "USB", "r", BLUE)

notes_b = [
    "B1. All grounds joined: DevKit GND, A4988 logic GND, A4988 motor GND and 12 V supply minus.",
    "B2. The 10 k resistor from ENABLE to 3V3 keeps the driver off while the ESP32 is reset or not running (ENABLE is active low).",
    "B3. The A4988 has ONE current, set by its trimmer: the approach is as strong as the lift. Turn the trimmer down before the first run, then set it by scale.",
    "B4. Pin choice follows motor_test_breadboard.py (STEP 23, DIR 22, ENABLE 21, switches on 19 and 18). GPIO5 and GPIO15 are boot strapping pins: see the README.",
]
for i, t in enumerate(notes_b):
    ax.text(3, 9.6 - i * 1.5, t, fontsize=6.2, va="top", color=INK)

ax.text(3, 2.2, "Before the motor is plugged in: run the script, press w, and work every switch, the STOP button and each beam by hand. Each must change on the screen.",
        fontsize=6.6, fontweight="bold", va="top", color=RED)

fig.savefig(OUT, facecolor="white")
print("wrote", OUT)
