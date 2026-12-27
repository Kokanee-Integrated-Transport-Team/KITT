# Gondola wall lift BENCH AND COMMISSIONING TEST.
# One NEMA 17 on an 8 mm lead screw (lead 8) moves the gondola cart on the C-beam between the top stop at
# Glacier Station and the pick-up stop 1350 mm below it.
#
# NOT RUN ON HARDWARE (written 2026-12-22). Syntax checked and run against a desktop mock only.
# Keep hands out of the C-beam, off the screw and from under the gondola while the driver is on.
# Run from Thonny with Run (F5). Do not save it on any board as main.py. This is not the elevator firmware
# and it changes nothing in it.
#
# Position: 0 is the top position (3 mm below the point where the top switch trips). Positive is DOWN.
# The pick-up position is 1350. The design homes to the TOP switch, because the top stop has to line up with
# the unloader ramp and is set by the track; the pick-up height is not critical. The bottom switch is an
# over-travel switch only: a trip in a normal run means lost steps.
#
# Step pulses come from the PWM output and the distance is counted from the step rate over time. This is the
# method of the elevator script main_breadboard.py. Every move starts slowly and ramps up and down.
#
# POWER OFF: the lead 8 screw is NOT self-locking by the project calculation (lead angle 20.0 degrees against
# a friction angle of 8.8 degrees, est.). With the driver off the gondola is expected to stay put on the motor
# detent torque only (est., assumed 15 mN.m, not on the motor drawing). Not tested: see the drop test (key z).
# Until that test passes, DRIVER_ON_AT_REST stays True, so the motor holds the gondola between moves.
#
# STOP at any time:
#   any key while the gondola moves or waits (x and the space bar also work at the menu)
#   the STOP button (wired closed to run, open = stop)
#   Ctrl-C, or the red Stop button in Thonny
# STOP stops the step pulses and turns the driver off at once. The gondola may then creep down (see above).
# Press g to recover: it homes to the top again.
# Thonny sends what you type only when you press Enter: type the key, then Enter. For a faster STOP use the
# STOP button or Ctrl-C. A plain serial terminal (PuTTY, mpremote) sends single keys with no Enter.
#
# Two hardware options. Set BOARD below. Pin tables are in PINS; wiring is in wiring_lift.png.
#   "REVH"        Rev H control board: ESP32-S3-Zero, TMC2209 (current set over UART, write only), 24 V
#   "BREADBOARD"  what is on hand now: 30 pin ESP32-WROOM-32 DevKit and A4988 on a breadboard, 12 V
#
# (est.) marks a value that is a model estimate or a first guess. None of them has been measured.
from machine import Pin, PWM, UART
import math
import sys
import time

# ============================ CONFIG ============================

BOARD = "REVH"                # "REVH" or "BREADBOARD"

PINS = {
    # Rev H board (from the Rev H netlist board.py; board not built yet). Same pins as unloader_bench_test.py
    # where the function is the same.
    "REVH": dict(STEP=6, DIR=5, EN=4,
                 TOP_SW=13,       # J21 IN1  top limit switch (home)
                 BOT_SW=12,       # J22 IN2  bottom limit switch (over-travel)
                 BEAM_TOP=10,     # J24 IN4  light beam at the top stop
                 BEAM_PICK=8,     # J26 IN6  light beam at the pick-up stop
                 STOP=44,         # J6       STOP button, closed to run
                 LAMP=7,          # J8 LED1  data to the two pick-up lamps, 5 V level from the board buffer
                 TMC_TX=43),      # to the TMC2209 PDN_UART through 1 k, write only
    # 30 pin ESP32-WROOM-32 DevKit, right side header, A4988 on the breadboard (as motor_test_breadboard.py)
    "BREADBOARD": dict(STEP=23, DIR=22, EN=21,   # EN: add 10 k from A4988 ENABLE to 3V3 (driver off when the pin floats)
                       TOP_SW=19,
                       BOT_SW=18,
                       BEAM_TOP=4,
                       BEAM_PICK=15,
                       STOP=5,        # normally closed button between this pin and 3V3
                       LAMP=17,       # lamp data, 3.3 V level straight from the pin (est.: usually enough)
                       TMC_TX=None),
}
DRIVERS = {"REVH": "TMC2209", "BREADBOARD": "A4988"}

# What is fitted. The script runs with the beams and lamps absent. The two limit switches are needed.
USE_BEAM_TOP = False          # light beam at the top stop: blocked when a can is in the gondola at the top
USE_BEAM_PICK = False         # light beam at the pick-up stop: blocked when a can is in the gondola there
USE_LAMPS = False             # the two white lamps on the pick-up brackets (WS2812, 3 LEDs each)
USE_STOP_INPUT = True         # STOP button or a wire link fitted. An open input reads STOP
USE_HW_WDT = False            # True: the ESP32 hardware watchdog resets the board if the script hangs (2 s).
                              # It cannot be turned off again. Leave False until the rest works.

# Direction and motor end
MOTOR_END = "bottom"          # "bottom" (current design, wall_lift) or "top" (study, wall_lift_motor_top).
                              # For information only: it is printed at the start. It does not change the logic.
DOWN_DIR = 1                  # DIR level that moves the gondola DOWN. Key q checks it. Swap to 0 if wrong.
                              # Moving the motor to the other end of the screw swaps it too.
DRIVER_ON_AT_REST = True      # True: the driver stays on between moves and holds the gondola (TMC2209: at the
                              # hold current. A4988: at the full trimmer current, the motor gets warm).
                              # False: driver off between moves. Only after the drop test (key z) has passed.

# Input levels
MADE = 0                      # switches: common to GND, normally open contact to the input. A wire off reads not made
BLOCKED = 0                   # beam receiver (open collector) with the beam blocked. NOT verified: check with key w
STOP_ACTIVE = 0               # open STOP loop reads low

# Mechanics (wall_lift model)
LEAD_MM = 8.0                 # T8 screw, 4 start, 2 mm pitch, 8 mm lead: 8 mm of travel per turn
MICROSTEPS = 16               # Rev H: MS1 = MS2 = 3V3. A4988: MS1, MS2, MS3 all to 3V3
MM_CAL = 1.000                # real mm moved per commanded mm, from the travel test (procedure T3). 1.000 = no correction
STEPS_PER_MM = 200 * MICROSTEPS / LEAD_MM / MM_CAL        # 400.0

# Travel, mm below the top position (model values, not measured)
PICKUP_MM = 1350.0            # top position to pick-up position
BACKOFF_MM = 3.0              # the top position is this far below the top switch trip point
SOFT_MIN_MM = 0.0             # typed moves and jogs never go above this by count (the top switch trips at -3)
SOFT_MAX_MM = 1351.0          # nor below this (the bottom switch trips at about 1353, the pad is at 1356, est.)
HOME_EXTRA_MM = 20.0          # homing gives up after PICKUP_MM + this much travel up with no top switch
APPROACH_MM = 20.0            # on the way back the last 20 mm to the top switch are slow
LOST_LIMIT_MM = 40.0          # on the way back: top switch not found this far past the count = fault
LOST_TOL_MM = 2.0             # top switch found more than this away from the count: "steps lost" note
LEAVE_MM = 15.0               # a switch at the end the gondola is leaving must be open after this much travel
JOG_MM = 1.0
JOG_BIG_MM = 20.0
Q_MM = 5.0                    # direction check
SPEED_TEST_MM = 200.0         # key v: length of the speed test run
DROP_TEST_MS = 60000          # key z: time with the driver off

# Speeds and ramp, mm/s of the gondola (est., to be set by test: procedure T4)
RUN_MM_S = 30.0               # 225 rpm. 46 s each way. 70 % of the estimated whip speed of the screw
HOME_MM_S = 10.0              # homing from an unknown position
SLOW_MM_S = 8.0               # last 20 mm to the top switch, back-off, jog, direction check
START_MM_S = 2.0              # every move starts and ends at this speed
ACCEL_MM_S2 = 40.0            # ramp up and ramp down: 0 to 30 mm/s in about 0.7 s (est.)
SPEED_LIMIT_MM_S = 34.0       # no move is ever commanded faster. 80 % of the estimated whip speed (320 rpm = 42.7 mm/s)
RAMP_EVERY_MS = 10            # the step rate is changed at most this often
LOOP_MS = 2                   # STOP, the time limit and the switches are looked at every 2 ms (0.06 mm at 30 mm/s)

# Currents.
# TMC2209 (Rev H): the Vref trimmer on the driver sets the RUN current, which is the most the motor can get.
#   Design value 0.5 A RMS (est.). The script scales it down over UART for homing and for standstill. The board
#   cannot read the driver, so nothing confirms that a write arrived. If it did not, everything runs at the
#   trimmer current.
# A4988 (breadboard): ONE current for everything, set by its trimmer. Homing is then as strong as a run.
# A stall on an end pad is about 108 N at 0.5 A and 306 N at the full 2.0 A (est.): keep the trimmer low.
IRUN_RUN = 31                 # 32/32 of the trimmer current
IRUN_HOME = 18                # 19/32: about 0.3 A RMS if the trimmer is at 0.5 A (est.)
IHOLD = 9                     # 10/32: standstill, about 30 % of the run current (est.)
TMC_ADDR = 3

# TIME LIMITS, ms. All (est.), worked out from the travel and the speeds above.
T_DOWN_MS = int(PICKUP_MM / RUN_MM_S * 1200) + 8000        # 62000: top to pick-up takes about 46 s
T_UP_MS = int(PICKUP_MM / RUN_MM_S * 1200) + 10000         # 64000: pick-up to the top switch, slow end included
T_HOME_MS = int((PICKUP_MM + HOME_EXTRA_MM) / HOME_MM_S * 1100) + 10000   # 160700: whole travel at 10 mm/s
T_ARRIVE_MS = 2000            # at the pick-up: the beam must show the can within this time
CAN_SEEN_MS = 400             # a beam must stay blocked this long before a can counts as present
CLEAR_HOLD_MS = 5000          # can taken = pick-up beam clear for this long without a break. Then the gondola returns
T_TAKE_MS = 120000            # can not taken within this time: stay down, lamps green, report (est.)
TOP_CLEAR_MS = 1000           # the top beam must stay clear this long before a new can is accepted
T_LOAD_MS = 30000             # one cycle: wait this long at the top for a can to be put in
DRY_DWELL_MS = 3000           # cycle with the can checks off, or with no pick-up beam: wait at the pick-up
PAUSE_BETWEEN_MS = 3000       # key n: pause at the top between cycles
HW_WDT_MS = 2000

# Lamps: two lamps of 3 LEDs. Both lamps on one data line show the same colour (parallel), or one after the
# other (6 LEDs in a row). The script writes 6, which suits both.
N_LAMP_LEDS = 6
LAMP_IDLE = (0, 0, 18)        # dim blue: idle at the top
LAMP_MOVING = (110, 110, 110) # white: gondola moving
LAMP_READY = (0, 150, 0)      # green: can ready to take
LAMP_FAULT = (120, 0, 0)      # red: fault or STOP (est.: the owner has not set a fault colour)
WHITE_ON_RETURN = False       # False: dim blue on the way back up (full_animation_v2 README: "as asked").
                              # True: white on the way back up too
GREEN_PULSE_MS = 800          # green pulses with this period while the can waits. 0 = steady

LOG_MAX = 40

# ============================ HARDWARE ============================

P = PINS[BOARD]
DRIVER = DRIVERS[BOARD]

step = PWM(Pin(P["STEP"]), freq=1000, duty_u16=0)    # no pulses yet
dirp = Pin(P["DIR"], Pin.OUT, value=0)
en = Pin(P["EN"], Pin.OUT, value=1)                  # EN is active low: driver off
top_pin = Pin(P["TOP_SW"], Pin.IN, Pin.PULL_UP)
bot_pin = Pin(P["BOT_SW"], Pin.IN, Pin.PULL_UP)
beam_top = Pin(P["BEAM_TOP"], Pin.IN, Pin.PULL_UP) if USE_BEAM_TOP else None
beam_pick = Pin(P["BEAM_PICK"], Pin.IN, Pin.PULL_UP) if USE_BEAM_PICK else None
stop_in = Pin(P["STOP"], Pin.IN, Pin.PULL_DOWN) if USE_STOP_INPUT else None
leds = None
if USE_LAMPS:
    from neopixel import NeoPixel
    leds = NeoPixel(Pin(P["LAMP"]), N_LAMP_LEDS)
uart = None
wdt = None

try:
    import select
except ImportError:
    try:
        import uselect as select
    except ImportError:
        select = None
_poll = None
try:
    _poll = select.poll()
    _poll.register(sys.stdin, select.POLLIN)
except Exception:
    _poll = None                                     # no key reading: the STOP button and Ctrl-C still work

# ============================ STATE ============================

IDLE, FAULT, STOPPED = "IDLE", "FAULT", "STOPPED"
state = IDLE
stage = None              # None (not homed), TOP, PICKUP, MID
pos_mm = None             # mm below the top position, by count; None = not known
phase = "IDLE"            # phase the time limit is timing
deadline = None           # ticks_ms at which the phase is out of time
driver_on = False
current_hz = 0
can_checks = USE_BEAM_TOP or USE_BEAM_PICK
top_ok = not USE_BEAM_TOP # the top beam has been seen clear since the gondola last came back
top_clear_since = None
not_taken = False         # latched: the can was not taken in time and the gondola is waiting at the pick-up
last_slip_mm = None       # last return: distance to the top switch minus the count (+ = had to go further)
slip_notes = 0
lamp_now = None
cycles_run = 0
cycles_ok = 0
fault_log = []            # (number, cycle, phase, what, position mm)
fault_count = 0
t_start_ms = time.ticks_ms()


class Stop(Exception):
    pass


class Limit(Exception):
    pass


class Fault(Exception):
    pass


class NotTaken(Exception):
    pass


# ============================ INPUTS ============================

def top_sw(): return top_pin.value() == MADE
def bot_sw(): return bot_pin.value() == MADE
def can_at_top(): return beam_top is not None and beam_top.value() == BLOCKED
def can_at_pick(): return beam_pick is not None and beam_pick.value() == BLOCKED
def stop_pressed(): return stop_in is not None and stop_in.value() == STOP_ACTIVE


def poll_key():
    """One character from the serial console, or None. Never waits."""
    if _poll is None:
        return None
    try:
        if _poll.poll(0):
            c = sys.stdin.read(1)
            return c if c else None
    except Exception:
        pass
    return None


def flush_keys():
    """Throw away what is waiting (the Enter that follows a key in Thonny)."""
    time.sleep_ms(30)
    while poll_key() is not None:
        pass


def feed():
    if wdt is not None:
        wdt.feed()


# ============================ LAMPS ============================

LAMP_COLOURS = {"off": (0, 0, 0), "idle": LAMP_IDLE, "moving": LAMP_MOVING, "ready": LAMP_READY, "fault": LAMP_FAULT}


def _write(rgb):
    if leds is None:
        return
    for i in range(N_LAMP_LEDS):
        leds[i] = rgb
    leds.write()


def lamp(name):
    """Set the lamp state: off, idle (dim blue), moving (white), ready (green), fault (red)."""
    global lamp_now
    if name != lamp_now:
        lamp_now = name
        _write(LAMP_COLOURS[name])


def lamp_service():
    """Green pulse while the can waits. Called from every wait loop."""
    if leds is None or lamp_now != "ready" or not GREEN_PULSE_MS:
        return
    t = time.ticks_ms() % GREEN_PULSE_MS
    half = GREEN_PULSE_MS // 2
    k = (t if t < half else GREEN_PULSE_MS - t) / half           # 0 to 1 to 0
    g = int(LAMP_READY[1] * (0.35 + 0.65 * k))
    _write((0, g, 0))


# ============================ DRIVER ============================

def _crc(data):
    crc = 0
    for b in data:
        for _ in range(8):
            if ((crc >> 7) ^ (b & 1)) & 1:
                crc = ((crc << 1) ^ 0x07) & 0xFF
            else:
                crc = (crc << 1) & 0xFF
            b >>= 1
    return crc


def tmc_write(reg, value):
    """One write datagram (as unloader_bench_test.py). There is no read back on Rev H."""
    global uart
    if uart is None:
        uart = UART(1, baudrate=115200, tx=P["TMC_TX"])
    d = bytearray([0x05, TMC_ADDR, reg | 0x80, (value >> 24) & 0xFF, (value >> 16) & 0xFF, (value >> 8) & 0xFF, value & 0xFF])
    d.append(_crc(d))
    uart.write(d)
    time.sleep_ms(4)


def set_current(irun):
    """TMC2209 only. Sent three times because it cannot be read back (takes about 24 ms).
    GCONF 0x41: the Vref trimmer still scales the current, PDN pin used for UART. A4988: does nothing."""
    if DRIVER != "TMC2209":
        return
    for _ in range(3):
        tmc_write(0x00, 0x41)
        tmc_write(0x10, (4 << 16) | (irun << 8) | IHOLD)


def motor_stop():
    global current_hz
    step.duty_u16(0)
    current_hz = 0


def motor_hz(hz):
    global current_hz
    hz = max(int(hz), 50)
    step.freq(hz)
    step.duty_u16(32768)                             # 50 % duty: one step per cycle
    current_hz = hz


def drv_on():
    global driver_on
    en.value(0)
    driver_on = True
    time.sleep_ms(2)


def off():
    """Step pulses off, driver off. The gondola is then held by the motor detent torque only (est.)."""
    global driver_on
    motor_stop()
    en.value(1)
    driver_on = False


def rest():
    """After a move. Driver stays on and holds, or goes off, as DRIVER_ON_AT_REST says."""
    motor_stop()
    if not DRIVER_ON_AT_REST:
        off()


# ============================ WATCHDOG ============================

def start_phase(name, limit_ms):
    global phase, deadline
    phase = name
    deadline = time.ticks_add(time.ticks_ms(), limit_ms)


def end_phase():
    global phase, deadline
    phase = "IDLE"
    deadline = None


def check():
    """Called every 2 ms in a move and in every wait loop. STOP first, then the time limit of the phase."""
    feed()
    if stop_pressed():
        step.duty_u16(0)                             # pulses off and driver off before anything else
        en.value(1)
        raise Stop("STOP button")
    k = poll_key()
    if k is not None and k not in "\r\n":
        step.duty_u16(0)
        en.value(1)
        raise Stop("key")
    if deadline is not None and time.ticks_diff(time.ticks_ms(), deadline) > 0:
        raise Limit(phase)
    lamp_service()


def wait_ms(ms, until=None):
    """Wait without blocking STOP. until() may end the wait early by returning True."""
    t0 = time.ticks_ms()
    while time.ticks_diff(time.ticks_ms(), t0) < ms:
        check()
        if until is not None and until():
            return True
        time.sleep_ms(5)
    return False


def t_limit(mm, mm_s):
    """Time limit for a move that has no fixed limit: 1.5 times the nominal time plus 4 s."""
    return int(mm / mm_s * 1500) + 4000


def log_fault(what):
    global fault_count
    fault_count += 1
    row = (fault_count, cycles_run, phase, what, pos_mm)
    fault_log.append(row)
    if len(fault_log) > LOG_MAX:
        fault_log.pop(0)
    print("FAULT %d (cycle %d, phase %s, position %s): %s" % (row[0], row[1], row[2], fmt_mm(row[4]), what))


def fmt_mm(v):
    return "unknown" if v is None else "%.1f mm" % v


# ============================ MOTION ============================

def move(mm, down, mm_s, until=None):
    """Move up to mm with a ramp at both ends. until(travelled_mm) may return a reason string to stop at once.
    Returns (mm travelled by count, reason). The distance is the step rate sent to the driver, summed over time."""
    global pos_mm
    mm_s = min(mm_s, SPEED_LIMIT_MM_S)
    if mm <= 0:
        return 0.0, "done"
    dirp.value(DOWN_DIR if down else 1 - DOWN_DIR)
    time.sleep_ms(5)
    dist = 0.0
    why = "done"
    speed = min(START_MM_S, mm_s)
    last = time.ticks_ms()
    last_set = last
    motor_hz(speed * STEPS_PER_MM)
    try:
        while True:
            now = time.ticks_ms()
            dist += (current_hz / STEPS_PER_MM) * time.ticks_diff(now, last) / 1000
            last = now
            if dist >= mm:
                break
            check()
            if until is not None:
                r = until(dist)
                if r:
                    why = r
                    break
            if time.ticks_diff(now, last_set) >= RAMP_EVERY_MS:
                dt = time.ticks_diff(now, last_set) / 1000
                last_set = now
                target = min(mm_s, math.sqrt(START_MM_S * START_MM_S + 2 * ACCEL_MM_S2 * (mm - dist)))
                if speed < target:
                    speed = min(target, speed + ACCEL_MM_S2 * dt)
                else:
                    speed = target                   # the target falls along the ramp down
                hz = int(speed * STEPS_PER_MM)
                if hz != current_hz:
                    motor_hz(hz)
            time.sleep_ms(LOOP_MS)
    finally:
        dist += (current_hz / STEPS_PER_MM) * time.ticks_diff(time.ticks_ms(), last) / 1000
        motor_stop()
        if pos_mm is not None:
            pos_mm += dist if down else -dist
    return dist, why


def check_top_clear():
    """The top beam must stay clear for TOP_CLEAR_MS before a new can is accepted. Sets top_ok."""
    global top_ok
    if not (USE_BEAM_TOP and can_checks):
        top_ok = True
        return True
    blocked = wait_ms(TOP_CLEAR_MS, can_at_top)
    top_ok = not blocked
    return top_ok


def home():
    """HOME TO THE TOP from any position: up at the homing speed and current until the top switch trips, then
    BACKOFF_MM down. If the bottom switch shows up on the way, the direction is wrong: stop at once."""
    global pos_mm, stage, top_ok, not_taken
    stage = None
    pos_mm = None
    not_taken = False
    top_ok = not (USE_BEAM_TOP and can_checks)
    lamp("moving")
    if top_sw() and bot_sw():
        raise Fault("both limit switches read made. Wiring, or MADE has the wrong level. Nothing moved")
    set_current(IRUN_HOME)
    drv_on()
    start_phase("HOME", T_HOME_MS)
    if top_sw():
        mm, why = move(10.0, True, SLOW_MM_S, lambda m: None if top_sw() else "clear")
        if why != "clear":
            raise Fault("top switch still made after %.0f mm down. Switch stuck, lead shorted, motor not turning, "
                        "or DOWN_DIR wrong (key q)" % mm)
        move(2.0, True, SLOW_MM_S)
    on_bottom = bot_sw()

    def watch(m):
        if top_sw():
            return "top"
        if bot_sw() and (m > LEAVE_MM or not on_bottom):
            return "bottom"
        return None

    mm, why = move(PICKUP_MM + HOME_EXTRA_MM, False, HOME_MM_S, watch)
    if why == "bottom":
        raise Fault("bottom switch made after %.0f mm of homing up. DOWN_DIR is wrong (key q), or the bottom switch "
                    "is stuck or the two switch leads are swapped" % mm)
    if why != "top":
        raise Fault("top switch not found after %.0f mm up. Switch, lead, coupling loose, or motor stalled" % mm)
    move(BACKOFF_MM, True, SLOW_MM_S)
    if top_sw():
        raise Fault("top switch still made after the %.0f mm back-off" % BACKOFF_MM)
    pos_mm = 0.0
    stage = "TOP"
    end_phase()
    rest()
    print("home: top switch found after %.1f mm up. Position 0" % mm)
    if not check_top_clear():
        print("top beam is blocked: a can is in the gondola at the top. Take it out. A new can is accepted only "
              "after the beam has been clear for %d ms." % TOP_CLEAR_MS)
    lamp("idle")
    return True


def go_top(mm_s=None, quiet=False):
    """RETURN TO THE TOP from a known position: run speed to APPROACH_MM below the top, then slowly up to the
    top switch, then the back-off. The distance to the switch is compared with the count."""
    global pos_mm, stage, last_slip_mm, slip_notes
    if pos_mm is None:
        return home()
    v = RUN_MM_S if mm_s is None else mm_s
    lamp("moving" if WHITE_ON_RETURN or quiet else "idle")
    set_current(IRUN_RUN)
    drv_on()
    start_phase("UP", T_UP_MS if mm_s is None else t_limit(pos_mm + LOST_LIMIT_MM, min(v, SLOW_MM_S)))
    expect = pos_mm + BACKOFF_MM
    total = 0.0

    def watch(m):
        if top_sw():
            return "top"
        if bot_sw() and m > LEAVE_MM:
            return "bottom"
        return None

    why = "done"
    if pos_mm > APPROACH_MM:
        mm, why = move(pos_mm - APPROACH_MM, False, v, watch)
        total += mm
    if why == "done" and not top_sw():
        set_current(IRUN_HOME)
        mm, why = move(max(pos_mm, 0.0) + BACKOFF_MM + LOST_LIMIT_MM, False, SLOW_MM_S, watch)
        total += mm
    elif why == "done":
        why = "top"
    if why == "bottom":
        raise Fault("bottom switch made while moving up. DOWN_DIR wrong, or bottom switch stuck")
    if why != "top":
        raise Fault("top switch not found %.0f mm past where the count puts it. Steps lost (stall), coupling "
                    "slipping, or the switch or its lead" % LOST_LIMIT_MM)
    move(BACKOFF_MM, True, SLOW_MM_S)
    if top_sw():
        raise Fault("top switch still made after the %.0f mm back-off" % BACKOFF_MM)
    last_slip_mm = total - expect
    if abs(last_slip_mm) > LOST_TOL_MM:
        slip_notes += 1
        print("  note: top switch found after %.1f mm up, the count said %.1f. Steps lost or slipped: %+.1f mm "
              "(+ = the gondola was lower than the count)" % (total, expect, last_slip_mm))
    pos_mm = 0.0
    stage = "TOP"
    end_phase()
    rest()
    return True


def goto(target, mm_s=None, fixed_limit=True):
    """Move to a position by count, inside the soft limits. A limit switch on the way is a fault."""
    global stage, pos_mm
    target = min(max(target, SOFT_MIN_MM), SOFT_MAX_MM)
    v = RUN_MM_S if mm_s is None else mm_s
    down = target > pos_mm
    dist = abs(target - pos_mm)
    set_current(IRUN_RUN)
    drv_on()
    if fixed_limit:
        start_phase("DOWN" if down else "UP", T_DOWN_MS if down else T_UP_MS)
    else:
        start_phase("DOWN" if down else "UP", t_limit(dist, min(v, SPEED_LIMIT_MM_S)))

    def watch(m):
        if bot_sw() and (down or m > LEAVE_MM):
            return "bottom"
        if top_sw() and (not down or m > LEAVE_MM):
            return "top"
        return None

    mm, why = move(dist, down, v, watch)
    if why != "done":
        at = pos_mm
        pos_mm = None
        stage = None
        if why == "bottom" and down:
            raise Fault("BOTTOM SWITCH made at %s by count, going down. It should trip only past %.0f. Steps were "
                        "lost earlier, MM_CAL or the travel is wrong, or the switch is set too high" % (fmt_mm(at), PICKUP_MM))
        if why == "top" and not down:
            raise Fault("TOP SWITCH made at %s by count, going up. Steps lost earlier, or the count is wrong" % fmt_mm(at))
        raise Fault("%s switch made at %s while moving %s. DOWN_DIR wrong, switch stuck, or the two switch leads "
                    "are swapped" % (why, fmt_mm(at), "down" if down else "up"))
    stage = "PICKUP" if abs(pos_mm - PICKUP_MM) < 0.5 else "MID"
    end_phase()
    rest()
    return True


def go_pickup():
    """DOWN TO THE PICK-UP, lamps white."""
    lamp("moving")
    return goto(PICKUP_MM)


def wait_taken():
    """At the pick-up with the lamps green. The can is taken when the pick-up beam has been clear for
    CLEAR_HOLD_MS without a break. A can put back restarts the count. Returns the time from arrival to taken, ms."""
    lamp("ready")
    t0 = time.ticks_ms()
    seen = {"at": None}

    def present():
        if can_at_pick():
            if seen["at"] is None:
                seen["at"] = time.ticks_ms()
            return time.ticks_diff(time.ticks_ms(), seen["at"]) >= CAN_SEEN_MS
        seen["at"] = None
        return False

    if not wait_ms(max(T_ARRIVE_MS, CAN_SEEN_MS + 50), present):
        raise Fault("CAN NOT SEEN at the pick-up: the beam was not blocked for %d ms within %d ms of arriving. The can "
                    "fell out or was taken on the way, or the beam is not on the can (key w)" % (CAN_SEEN_MS, T_ARRIVE_MS))
    print("can ready at the pick-up. Lamps green. Waiting for the beam to be clear for %.1f s." % (CLEAR_HOLD_MS / 1000))
    clear_at = None
    while True:
        check()
        now = time.ticks_ms()
        if can_at_pick():
            if clear_at is not None:
                print("  beam blocked again after %.1f s clear: the count starts again" % (time.ticks_diff(now, clear_at) / 1000))
            clear_at = None
            if time.ticks_diff(now, t0) > T_TAKE_MS:
                raise NotTaken()
        else:
            if clear_at is None:
                clear_at = now
            if time.ticks_diff(now, clear_at) >= CLEAR_HOLD_MS:
                return time.ticks_diff(now, t0)
        time.sleep_ms(5)


def guarded(fn, *args):
    """Run one action. Turns STOP, a time limit or a fault into the right safe state. Returns None if it did not finish."""
    global state, stage, pos_mm, not_taken
    try:
        return fn(*args)
    except Stop as e:
        off()
        state = STOPPED
        log_fault("STOP (%s). Pulses off, driver off. The gondola may creep down. Position no longer trusted" % e)
        stage = None
        pos_mm = None
        end_phase()
        lamp("fault")
    except Limit as e:
        motor_stop()
        log_fault("TIME LIMIT: phase %s ran past its limit. Motion stopped" % e)
        stage = None
        pos_mm = None
        end_phase()
        rest()
        state = FAULT
        lamp("fault")
        print("motion stopped, driver %s. Look at the lift, then press g to recover." % ("ON, holding" if driver_on else "off"))
    except NotTaken:
        motor_stop()
        end_phase()
        rest()
        state = FAULT
        not_taken = True
        log_fault("CAN NOT TAKEN within %d s. The gondola stays at the pick-up, lamps green" % (T_TAKE_MS // 1000))
        lamp("ready")
        print("take the can, then press g: the gondola returns to the top.")
    except Fault as e:
        motor_stop()
        log_fault(str(e))
        end_phase()
        rest()
        state = FAULT
        lamp("fault")
        print("motion stopped, driver %s. Press g to recover." % ("ON, holding" if driver_on else "off"))
    return None


# ============================ SEQUENCES ============================

def cycle(wait_for_can=True):
    """One delivery cycle: top beam clear, can in at the top, down, green, can taken, return, top beam clear.
    Returns True if it ran clean."""
    global cycles_run, cycles_ok
    use_top = USE_BEAM_TOP and can_checks
    use_pick = USE_BEAM_PICK and can_checks
    if use_pick and can_at_pick():
        print("PICK-UP BEAM BLOCKED with the gondola at the top: something is in the beam, or the pair is out of "
              "line (key w). Nothing moved.")
        return False
    if use_top:
        if not top_ok and not can_at_top():
            check_top_clear()
        if not top_ok:
            print("TOP NOT CLEAR: the top beam has not been clear since the gondola came back. Take the can out of "
                  "the gondola. Nothing moved.")
            return False
        seen = {"at": None}

        def loaded():
            if can_at_top():
                if seen["at"] is None:
                    seen["at"] = time.ticks_ms()
                return time.ticks_diff(time.ticks_ms(), seen["at"]) >= CAN_SEEN_MS
            seen["at"] = None
            return False

        if not loaded():
            print("put the can in the gondola (waiting up to %d s)" % (T_LOAD_MS // 1000))
        if not wait_ms(T_LOAD_MS if wait_for_can else CAN_SEEN_MS + 100, loaded):
            print("NO CAN: the top beam is clear. Nothing moved. (key b turns the can checks off for a dry run)")
            return False
    cycles_run += 1
    t0 = time.ticks_ms()
    flush_keys()
    go_pickup()
    t_down = time.ticks_diff(time.ticks_ms(), t0)
    if use_pick:
        took = wait_taken()
        print("can taken after %.1f s (beam clear for %.1f s)" % (took / 1000, CLEAR_HOLD_MS / 1000))
    else:
        lamp("ready")
        wait_ms(DRY_DWELL_MS)
    lamp("idle")
    t1 = time.ticks_ms()
    go_top()
    t_up = time.ticks_diff(time.ticks_ms(), t1)
    lamp("idle")
    if use_top and not check_top_clear():
        log_fault("TOP NOT CLEAR: the top beam is blocked with the gondola back at the top. The can was put back, "
                  "or the beam is out of line. No new can is accepted until it is clear")
        return False
    if abs(last_slip_mm) > LOST_TOL_MM:
        log_fault("STEPS LOST: %+.1f mm between the count and the top switch on the way back" % last_slip_mm)
        return False
    cycles_ok += 1
    print("cycle %d clean: down %.1f s, up %.1f s, top switch %+.1f mm from the count%s"
          % (cycles_run, t_down / 1000, t_up / 1000, last_slip_mm, "" if (use_top or use_pick) else " (no can checks: look)"))
    return True


def run_cycles(n, wait_enter):
    """n cycles. wait_enter: wait for Enter before each cycle."""
    good = 0
    for i in range(n):
        if state != IDLE:
            break
        if wait_enter:
            print("cycle %d of %d: put the can in the gondola at the top, then press Enter (x ends the run)" % (i + 1, n))
            if not wait_for_enter():
                print("run ended by key")
                break
        elif i > 0:
            try:
                wait_ms(PAUSE_BETWEEN_MS)
            except Stop:
                print("run ended by key or STOP")
                break
        ok = guarded(cycle)
        if ok is not True:
            print("cycle %d of %d FAILED. Run ended." % (i + 1, n))
            break
        good += 1
    print("%d of %d cycles clean in this run. Totals: %d run, %d clean, %d faults logged, %d steps-lost notes"
          % (good, n, cycles_run, cycles_ok, fault_count, slip_notes))


def wait_for_enter():
    """True on Enter, False on any other key or STOP."""
    while True:
        feed()
        if stop_pressed():
            return False
        k = poll_key()
        if k is not None:
            if k in "\r\n":
                flush_keys()
                return True
            return False
        time.sleep_ms(20)


def first_run():
    """Direction check: 5 mm the way DOWN_DIR says is down, at the homing current and the slow speed, then back.
    Put the cart in mid travel by hand first."""
    if bot_sw():
        print("the bottom switch is made. Move the cart up by hand (driver off, turn the coupling), then press q again")
        return
    was_top = top_sw()
    set_current(IRUN_HOME)
    drv_on()
    start_phase("JOG", 8000)
    mm, why = move(Q_MM, True, SLOW_MM_S, lambda m: "bottom" if bot_sw() else None)
    if why == "bottom":
        print("the bottom switch tripped after %.1f mm: the direction is right, and the cart was at the bottom." % mm)
    elif was_top and top_sw():
        print("the top switch is still made after %.0f mm 'down'. DOWN_DIR is wrong or the cart did not move. "
              "Look, then set DOWN_DIR = %d and try again." % (Q_MM, 1 - DOWN_DIR))
    else:
        print("did the cart move %.0f mm DOWN? If it moved UP, set DOWN_DIR = %d and run the script again." % (Q_MM, 1 - DOWN_DIR))
    time.sleep_ms(300)
    move(mm, False, SLOW_MM_S, lambda m: "top" if top_sw() else None)
    end_phase()
    rest()


def jog(down, mm):
    """Jog at the slow speed and the homing current. Works before homing (position unknown): it stops on the
    limit switch at the end it is moving toward. Once homed it also stays inside the soft limits."""
    global stage
    if pos_mm is not None:
        room = (SOFT_MAX_MM - pos_mm) if down else (pos_mm - SOFT_MIN_MM)
        mm = min(mm, max(room, 0.0))
        if mm <= 0:
            print("at the soft limit (%s). No move." % fmt_mm(pos_mm))
            return
    set_current(IRUN_HOME)
    drv_on()
    start_phase("JOG", t_limit(mm, SLOW_MM_S))
    got, why = move(mm, down, SLOW_MM_S, (lambda m: "bottom switch" if bot_sw() else None) if down
                    else (lambda m: "top switch" if top_sw() else None))
    end_phase()
    rest()
    if stage is not None:
        stage = "MID"
    print("jog %s %.1f mm%s. Position %s." % ("down" if down else "up", got, "" if why == "done" else " (stopped by the " + why + ")", fmt_mm(pos_mm)))


def speed_test(v):
    """Speed finding. Leg 1: down slowly, up at v. Leg 2: down at v, up slowly. After each leg the distance to the
    top switch is compared with the count. A stall shows as lost steps. Returns True if both legs are clean."""
    ok = True
    for name, v_down, v_up in (("up at %.0f mm/s" % v, HOME_MM_S, v), ("down at %.0f mm/s" % v, v, HOME_MM_S)):
        lamp("moving")
        goto(SPEED_TEST_MM, v_down, False)
        wait_ms(300)
        go_top(v_up, True)
        good = abs(last_slip_mm) <= LOST_TOL_MM
        ok = ok and good
        print("speed test, %s: top switch %+.1f mm from the count: %s" % (name, last_slip_mm, "clean" if good else "STEPS LOST"))
        wait_ms(300)
    lamp("idle")
    print("speed test at %.0f mm/s: %s. Also listen: a stall is a buzz or a knock."
          % (v, "CLEAN" if ok else "NOT CLEAN. Use a lower speed"))
    return ok


def drop_test():
    """Drop test: driver off for DROP_TEST_MS at the present position, then back to the top switch. The distance
    to the switch against the count is how far the gondola moved with the driver off."""
    global stage
    start = pos_mm
    print("drop test at %s: driver OFF for %d s. Tap the rail. Any key stops the test." % (fmt_mm(start), DROP_TEST_MS // 1000))
    off()
    ran = wait_ms(DROP_TEST_MS, bot_sw)
    if ran:
        print("DROP TEST FAILED: the gondola ran down to the bottom switch with the driver off.")
    drv_on()
    go_top(SLOW_MM_S * 2, True)
    moved = last_slip_mm
    lamp("idle")
    good = (not ran) and abs(moved) <= LOST_TOL_MM
    print("drop test: the gondola moved %+.1f mm with the driver off for %d s (+ = down). %s"
          % (moved, DROP_TEST_MS // 1000, "HELD (inside %.0f mm)" % LOST_TOL_MM if good else "DID NOT HOLD. Keep DRIVER_ON_AT_REST = True"))
    return good


def lamp_test():
    """Each lamp state for 2 s. Any key ends."""
    if leds is None:
        print("USE_LAMPS is False: no lamp output. The states would be: idle dim blue, moving white, ready green, fault red.")
        return
    for name in ("idle", "moving", "ready", "fault", "off"):
        print("lamps:", name, LAMP_COLOURS[name])
        lamp(name)
        wait_ms(2000)
    lamp("idle")


# ============================ MENU ============================

HELP = """
==== Gondola wall lift test ====   board: %s, driver: %s
 x or space  STOP: pulses off, driver off (any key stops a move)
 g  recover after STOP or a fault: homes to the top
 s  status and inputs        w  watch inputs (any key ends)
 q  direction check (5 mm)   0  home to the top
 j  jog 1 mm down            k  jog 1 mm up       J, K  jog 20 mm
 d  down to the pick-up      u  up to the top     e  wait for can taken (at the pick-up)
 1  one delivery cycle       n  N cycles          m  N cycles, Enter before each
 t  go to a typed position (travel test)
 v  speed test at a typed speed                   z  drop test, driver off for 60 s
 p  lamp test                b  can checks on or off
 f  fault log                c  clear counts and log
 h  this list
In Thonny press Enter after the key."""


def show_status():
    print("state %s, stage %s, position %s, driver %s, can checks %s, top clear %s" % (
        state, stage, fmt_mm(pos_mm), "ON" if driver_on else "off", "on" if can_checks else "off", top_ok))
    print("  top switch %s | bottom switch %s | top beam, can at top %s | pick-up beam, can at pick-up %s | STOP %s | lamps %s" % (
        top_sw(), bot_sw(), can_at_top() if USE_BEAM_TOP else "-", can_at_pick() if USE_BEAM_PICK else "-",
        stop_pressed() if USE_STOP_INPUT else "-", lamp_now if USE_LAMPS else "-"))
    print("  cycles run %d, clean %d, faults logged %d, steps-lost notes %d, last top switch offset %s, up %d s" % (
        cycles_run, cycles_ok, fault_count, slip_notes,
        "-" if last_slip_mm is None else "%+.1f mm" % last_slip_mm, time.ticks_diff(time.ticks_ms(), t_start_ms) // 1000))
    print("  %.1f steps per mm, run %.0f mm/s, pick-up at %.0f mm, limits: down %d s, up %d s, home %d s" % (
        STEPS_PER_MM, RUN_MM_S, PICKUP_MM, T_DOWN_MS // 1000, T_UP_MS // 1000, T_HOME_MS // 1000))


def watch_inputs():
    """Print the inputs when one changes. Any key ends. The driver is left as it is."""
    flush_keys()
    last = None
    print("watching inputs. Any key ends.")
    while poll_key() is None:
        feed()
        now = (top_sw(), bot_sw(), can_at_top(), can_at_pick(), stop_pressed())
        if now != last:
            print("  top switch %s | bottom switch %s | top beam blocked %s | pick-up beam blocked %s | STOP %s" % now)
            last = now
        time.sleep_ms(20)
    flush_keys()


def read_number(prompt, lo, hi):
    """Read a number and Enter without blocking the watchdog. None if not valid."""
    flush_keys()
    print(prompt, end=" ")
    buf = ""
    t0 = time.ticks_ms()
    while time.ticks_diff(time.ticks_ms(), t0) < 30000:
        feed()
        k = poll_key()
        if k is None:
            time.sleep_ms(20)
            continue
        if k in "\r\n":
            if buf:
                break
            continue
        buf += k
    print(buf)
    try:
        v = float(buf)
    except ValueError:
        print("not a number")
        return None
    if v < lo or v > hi:
        print("must be %s to %s" % (lo, hi))
        return None
    return v


def ready(need_stage=None):
    """Checks before any motion key."""
    if state != IDLE:
        print("refused: state is %s. Press g to recover." % state)
        return False
    if stop_pressed():
        print("refused: STOP is open. Release the button (or fit the link), then try again.")
        return False
    if need_stage is not None:
        if stage is None:
            print("refused: not homed. Press 0 first.")
            return False
        if stage not in need_stage:
            print("refused: the gondola is at stage %s, this key needs %s." % (stage, " or ".join(need_stage)))
            return False
    flush_keys()
    return True


def recover():
    global state, not_taken
    if stop_pressed():
        print("refused: STOP is open. Release the button, then press g.")
        return
    if not_taken and USE_BEAM_PICK and can_checks and can_at_pick():
        print("refused: the can is still in the gondola at the pick-up. Take it, then press g.")
        return
    state = IDLE
    flush_keys()
    if not_taken and pos_mm is not None:             # waiting at the pick-up, position still good: normal return
        not_taken = False
        if guarded(go_top):
            lamp("idle")
            if not guarded(check_top_clear):
                print("top beam is blocked: take the can out of the gondola.")
            print("recovered: gondola at the top.")
    elif guarded(home):
        print("recovered: gondola at the top.")


def idle_service():
    """Runs between keys."""
    global state, top_ok, top_clear_since, stage, pos_mm
    feed()
    if driver_on and stop_pressed():
        off()
        state = STOPPED
        stage = None
        pos_mm = None
        log_fault("STOP button at the menu with the driver on. Driver off. The gondola may creep down")
        lamp("fault")
    if USE_BEAM_TOP and can_checks and stage == "TOP" and not top_ok:
        if can_at_top():
            top_clear_since = None
        else:
            now = time.ticks_ms()
            if top_clear_since is None:
                top_clear_since = now
            elif time.ticks_diff(now, top_clear_since) >= TOP_CLEAR_MS:
                top_ok = True
                top_clear_since = None
                print("top beam clear: a new can can be accepted.")
    lamp_service()


def do_key(k):
    global can_checks, cycles_run, cycles_ok, fault_count, state, stage, pos_mm, slip_notes, top_ok
    if k in "xX ":
        was = driver_on
        off()
        if was:
            state = STOPPED
            stage = None
            pos_mm = None
            lamp("fault")
        print("STOP: pulses off, driver off." + (" The gondola may creep down. Press g to recover." if state == STOPPED else ""))
    elif k == "h" or k == "?":
        print(HELP % (BOARD, DRIVER))
    elif k == "s":
        show_status()
    elif k == "w":
        watch_inputs()
    elif k == "g":
        recover()
    elif k == "q":
        if ready():
            guarded(first_run)
    elif k == "0":
        if ready():
            guarded(home)
    elif k in "jkJK":
        if ready():
            guarded(jog, k in "jJ", JOG_MM if k in "jk" else JOG_BIG_MM)
    elif k == "d":
        if ready(("TOP", "MID")):
            if guarded(go_pickup):
                print("at the pick-up, position %s." % fmt_mm(pos_mm))
    elif k == "u":
        if ready(("TOP", "MID", "PICKUP")):
            if guarded(go_top):
                print("at the top. Top switch %+.1f mm from the count." % last_slip_mm)
                lamp("idle")
    elif k == "e":
        if ready(("PICKUP",)):
            if not USE_BEAM_PICK:
                print("USE_BEAM_PICK is False: there is no beam to wait on.")
            else:
                took = guarded(wait_taken)
                if took is not None:
                    print("can taken after %.1f s. Press u to return." % (took / 1000))
                    lamp("idle")
    elif k == "1":
        if ready(("TOP",)):
            guarded(cycle)
    elif k == "n" or k == "m":
        if ready(("TOP",)):
            n = read_number("how many cycles (1 to 500), then Enter:", 1, 500)
            if n is not None:
                run_cycles(int(n), k == "m")
    elif k == "t":
        if ready(("TOP", "MID", "PICKUP")):
            mm = read_number("position in mm below the top (%.0f to %.0f), then Enter:" % (SOFT_MIN_MM, SOFT_MAX_MM), SOFT_MIN_MM, SOFT_MAX_MM)
            if mm is not None:
                flush_keys()
                lamp("moving")
                if guarded(goto, mm):
                    print("at %s by count. Measure it." % fmt_mm(pos_mm))
                    lamp("idle")
    elif k == "v":
        if ready(("TOP",)):
            v = read_number("speed in mm/s (5 to %.0f), then Enter:" % SPEED_LIMIT_MM_S, 5, SPEED_LIMIT_MM_S)
            if v is not None:
                flush_keys()
                guarded(speed_test, v)
    elif k == "z":
        if ready(("MID", "PICKUP")):
            guarded(drop_test)
    elif k == "p":
        if ready():
            guarded(lamp_test)
    elif k == "b":
        can_checks = not can_checks
        top_ok = not (USE_BEAM_TOP and can_checks)
        print("can checks", "on" if can_checks else "off", "" if (USE_BEAM_TOP or USE_BEAM_PICK) else "(no beam is fitted in the config, so nothing changes)")
    elif k == "f":
        print("fault log (%d logged, last %d kept):" % (fault_count, len(fault_log)))
        for row in fault_log:
            print("  %d  cycle %d  phase %s  position %s  %s" % (row[0], row[1], row[2], fmt_mm(row[4]), row[3]))
    elif k == "c":
        cycles_run = cycles_ok = fault_count = slip_notes = 0
        while fault_log:
            fault_log.pop()
        print("counts and log cleared")
    else:
        print("unknown key", repr(k), "- h for the list")


def menu():
    global wdt
    off()
    lamp("off")
    print("NOT RUN ON HARDWARE. Hands out of the C-beam and from under the gondola while the driver is on.")
    print("Motor end taken as: %s. DOWN_DIR = %d. Check the direction with key q before key 0." % (MOTOR_END, DOWN_DIR))
    print("The lead 8 screw is not self-locking by calculation (est.). Driver at rest: %s."
          % ("ON, holding" if DRIVER_ON_AT_REST else "off (detent torque only)"))
    if DRIVER == "A4988":
        print("A4988: one current for everything, also at standstill. Keep the trimmer low. The motor gets warm.")
    if USE_HW_WDT:
        from machine import WDT
        wdt = WDT(timeout=HW_WDT_MS)
    print(HELP % (BOARD, DRIVER))
    try:
        while True:
            idle_service()
            k = poll_key()
            if k is None:
                time.sleep_ms(20)
                continue
            if k in "\r\n":
                continue
            do_key(k)
    finally:
        off()                                        # Ctrl-C or any error: pulses off, driver off
        print("driver off. The gondola is held by the motor detent torque only.")


if __name__ == "__main__":
    menu()
