"""
Rev H placement, 100 x 40 mm, board-local mm (origin top-left, y down).

Left: ESP32-S3-Zero in sockets, USB-C at the left board edge (same position as Rev G).
Top edge: IN1..IN6, LED1, LED2 (JST-XH). Bottom edge: STOP, FAN, SERIAL (isolated), MOTOR, MOTOR SW, 24 V.
Middle: isolator, TMC2209 socket, 470 uF. Right: 74AHCT125, 5 V buck.
"""
W, H = 100.0, 40.0
ZX = 4.6
ZY_TOP, ZY_BOT = 12.38, 27.62
TOPY, BOTY = 3.55, 35.75

PLACEMENT = {
    "J11": (ZX, ZY_TOP, 90, "F"),
    "J10": (ZX, ZY_BOT, 90, "F"),
    "D2": (78.3, 30.3, 0, "F"),          # +5V -> Zero 5V diode: K left, A right
    "JP1": (72.5, 30.4, 0, "F"),
    # top edge
    "J21": (9.75, TOPY, 0, "F"), "J22": (18.85, TOPY, 0, "F"), "J23": (28.25, TOPY, 0, "F"),
    "J24": (37.65, TOPY, 0, "F"), "J25": (49.55, TOPY, 0, "F"), "J26": (58.95, TOPY, 0, "F"),
    "J8": (69.35, TOPY, 0, "F"), "J9": (81.25, TOPY, 0, "F"),
    # bottom edge
    "J6": (38.3, BOTY, 0, "F"),          # STOP BTN
    "J7": (71.8, BOTY, 0, "F"),          # FAN (moved 1.2 left to make room for Q1 and D3)
    "D3": (79.6, 33.5, 0, "F"),          # diode across the fan
    "Q1": (79.6, 37.0, 90, "F"),         # fan switch
    "J5": (24.0, BOTY, 0, "F"),          # SERIAL (isolated side)
    "J3": (47.0, BOTY, 0, "F"),          # MOTOR
    "J2": (62.5, BOTY, 0, "F"),          # MOTOR SW
    "J1": (85.0, 33.5, 0, "F"),          # 24 V screw terminal
    "F1": (96.2, 28.6, 90, "F"),         # 3 A slow-blow fuse between the terminal and D1
    "D1": (96.2, 19.5, 270, "F"),        # SS54 at the right edge: K (VIN) at the top, A (V24) at the bottom
    # middle
    "U4": (13.0, 34.4, 0, "F"),          # ISO7742: side 1 pads on the left, side 2 pads on the right
    "C18": (5.5, 30.9, 90, "F"),
    "C19": (20.2, 31.2, 90, "F"),
    "R8": (20.2, 34.4, 90, "F"),
    "U2": (45.0, 28.0, 90, "F"),         # TMC2209 socket; courtyard x 43.4-64.3, y 13.7-29.5
    "C1": (69.5, 24.0, 0, "F"),          # 470 uF
    "U3": (72.0, 12.5, 90, "F"),         # 74AHCT125
    # 5 V buck
    "U1": (84.0, 14.0, 90, "F"),         # bottom row: GND SW VIN, top row: CB EN FB
    "L1": (84.0, 22.0, 270, "F"),        # SW end at the top
    "C4": (87.35, 15.14, 0, "F"), "C2": (90.0, 13.8, 90, "F"), "C3": (90.0, 18.7, 270, "F"),   # VIN pads in a line
    "C5": (80.9, 14.0, 90, "F"),
    "C6": (79.0, 23.0, 270, "F"), "C7": (89.5, 25.2, 270, "F"),
    "R1": (82.5, 10.6, 0, "F"), "R2": (86.0, 10.6, 0, "F"),
}

# input parts in a row under each top connector: pull-up, series resistor, filter capacitor
for _i, _x in enumerate((9.45, 18.85, 28.25, 38.9, 49.55, 58.95), start=1):
    PLACEMENT[f"R{10 + _i}"] = (_x - 1.9, 9.8, 0, "F")
    PLACEMENT[f"R{20 + _i}"] = (_x + 1.25, 9.8, 0, "F")
    PLACEMENT[f"C{10 + _i}"] = (_x + 4.4, 9.8, 0, "F")
PLACEMENT.update({"C9": (48.5, 12.0, 0, "F"), "R4": (55.2, 12.0, 0, "F"), "R3": (62.8, 12.0, 0, "F"),
                  "JP2": (41.0, 13.0, 0, "F")})

HOLES = [(3.2, 3.2), (W - 3.2, 3.2), (3.2, H - 3.2), (W - 3.2, H - 3.2)]
ISO_RECT = (9.8, 29.6, 35.0, 40.0)      # isolation gap + isolated side: no GND pour, no other nets
ISO_IN_X = 16.2                          # isolated-side nets stay right of this line
KEEPOUT = [
    (21.0, 14.3, 26.0, 24.4),            # under the Zero's antenna end: no parts
    (0.0, 0.0, W, 0.4), (0.0, H - 0.4, W, H),
    (6.0, 7.5, 90.0, 9.3),               # labels under the top connectors
    (22.0, 30.9, 68.0, 32.8),   # labels above the bottom connectors
    ISO_RECT,
]
COPPER_KEEPOUT = (21.0, 14.3, 26.0, 24.4)
UNDER_ZERO = (2.0, 10.0, 27.5, 30.0)     # low parts only under the Zero
TALL_PREFIXES = ()                       # all auto-placed parts are 0603: they fit under the Zero

ANCHOR_NETS = {}
