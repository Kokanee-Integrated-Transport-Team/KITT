# Glacier Station (train can unloader, layout P3) BENCH TEST.
# One NEMA 17, one 14 tooth pinion between two racks, two plates that close on the can, lift it and let it roll off.
#
# NOT RUN ON HARDWARE (written 2026-12-22). Syntax checked and run against a desktop mock only.
# BENCH ONLY: no train running, no track power, hands out of the plates while the driver is on.
# Run from Thonny with Run (F5). Do not save it on any board as main.py. This is not the elevator firmware
# and it changes nothing in it.
#
# Pinch control (owner's choice): SOFTWARE TIME LIMIT ONLY. Every phase has a time limit. If a phase runs
# past its limit the stepping stops and the plates reopen slowly at the low current, then the driver turns off.
# What this does NOT do: it does not sense a hand or a stall. A stalled stepper keeps pushing until the phase
# ends. The limits only bound how long the force is applied (est.: about 12 N for up to 0.6 s, about 48 N for up
# to 1.3 s, then held for up to 1.5 s).
#
# STOP at any time:
#   any key while the plates move or hold (x and the space bar also work at the menu)
#   the STOP button (wired closed to run, open = stop)
#   Ctrl-C, or the red Stop button in Thonny
# STOP turns the driver off at once and does not reopen. The plates are then free to push open by hand
# (about 3.7 N, est.). Press g to recover.
# Thonny sends what you type only when you press Enter: type the key, then Enter. For a faster STOP use the
# STOP button or Ctrl-C. A plain serial terminal (PuTTY, mpremote) sends single keys with no Enter.
#
# Two hardware options. Set BOARD below. Pin tables are in PINS; wiring is in wiring_bench.png.
#   "REVH"        Rev H control board: ESP32-S3-Zero, TMC2209 (current set over UART, write only), 24 V
#   "BREADBOARD"  what is on hand now: 30 pin ESP32-WROOM-32 DevKit and A4988 on a breadboard, 12 V
#
# (est.) marks a value that is a model estimate or a first guess. None of them has been measured.
from machine import Pin, UART
import sys
import time

# ============================ CONFIG ============================

BOARD = "REVH"                # "REVH" or "BREADBOARD"

PINS = {
    # Rev H board (from the Rev H netlist board.py; board not built yet)
    "REVH": dict(STEP=6, DIR=5, EN=4,
                 HOME_R=13,       # J21 IN1  HOME switch, room plate
                 HOME_W=12,       # J22 IN2  HOME switch, wall plate
                 IN_R=11,         # J23 IN3  IN switch, room plate (optional)
                 IN_W=9,          # J25 IN5  IN switch, wall plate (optional; needs JP3 cut 1-2, bridged 2-3)
                 BEAM1=10,        # J24 IN4  light beam 1, over the car (optional)
                 BEAM2=8,         # J26 IN6  light beam 2, ramp end (optional)
                 STOP=44,         # J6       STOP button, closed to run
                 OK=3,            # J9 LED2  "plates HOME and idle" output, 5 V. Indicator only, not an interlock
                 TMC_TX=43),      # to the TMC2209 PDN_UART through 1 k, write only
    # 30 pin ESP32-WROOM-32 DevKit, right side header, A4988 on the breadboard (as motor_test_breadboard.py)
    "BREADBOARD": dict(STEP=23, DIR=22, EN=21,   # EN: add 10 k from A4988 ENABLE to 3V3 (driver off when the pin floats)
                       HOME_R=19,
                       HOME_W=18,
                       IN_R=17,       # optional
                       IN_W=16,       # optional
                       BEAM1=4,       # optional
                       BEAM2=15,      # optional
                       STOP=5,        # normally closed button between this pin and 3V3
                       OK=2,          # the blue LED on most DevKits. Indicator only
                       TMC_TX=None),
}
DRIVERS = {"REVH": "TMC2209", "BREADBOARD": "A4988"}

# What is fitted. The script runs with every sensor absent.
USE_HOME_R = True             # HOME switch on the room plate. The design homes to a switch on each plate
USE_HOME_W = True             # HOME switch on the wall plate
                              # both False: home against the hard stop at the low current (2.0 behind HOME)
USE_IN_SWITCHES = False       # IN switches (made from travel 8.5). Rev H: IN_W needs the JP3 change
USE_BEAM1 = False             # light beam 1 fitted: can on the car before, gone after
USE_BEAM2 = False             # light beam 2 fitted: can at the ramp end
USE_STOP_INPUT = True         # STOP button or a wire link fitted. An open input reads STOP
USE_OK_OUT = True
USE_HW_WDT = False            # True: the ESP32 hardware watchdog resets the board if the script hangs (2 s).
                              # It cannot be turned off again: when the script ends the board resets. Thonny
                              # then reconnects. Leave False until the rest works.

# Input levels
MADE = 0                      # switches: common to GND, normally open contact to the input. A wire off reads not made
BLOCKED = 0                   # beam receiver (open collector) with the beam blocked. NOT verified: check with key w
STOP_ACTIVE = 0               # open STOP loop reads low
FORWARD = 1                   # DIR level that closes the plates. Key q checks it. Swap to 0 if wrong

# Mechanics (layout P3 model)
PINION_TEETH = 14
RACK_MODULE = 1.5             # mm
MM_PER_REV = 3.14159265 * RACK_MODULE * PINION_TEETH      # 65.97 mm of plate travel per motor turn
MICROSTEPS = 16               # Rev H: MS1 = MS2 = 3V3. A4988: MS1, MS2, MS3 all to 3V3
STEPS_PER_MM = 200 * MICROSTEPS / MM_PER_REV              # 48.50

# Travel of each plate from HOME, mm (model values, not measured)
HOME_OFF_MM = 1.0             # the HOME switches open here on the way in (est.)
IN_ON_MM = 8.5                # end of the approach. Both edges are under the can at 10.3 at the earliest
TOUCH_MM = 11.0               # both edges meet a centred can (for information)
ROLL_MM = 27.2                # the can rolls over the wall edge (for information)
STROKE_MM = 29.5              # HOME to CLOSED
END_MAX_MM = 30.5             # never step past this. Hard stop (steel collars) at 31.0
BACK_MM = 2.0                 # hard stop this far behind HOME
HOME_OFF_LIMIT_MM = 4.5       # a HOME switch still made after this much closing: the plate is not following
STEP_TOL_MM = 1.0             # most the two plates may differ where their switches change
IN_EARLY_MM = 6.0             # an IN switch made before this: switch fault
IN_LIMIT_MM = 10.0            # an IN switch not made by this: stall or jam on the way in
RELEASE_MM = 3.0              # release: back off this far, slowly, before the fast opening (est.)
JOG_MM = 1.0

# Speeds, mm/s of each plate (P3 values, not run on hardware)
APPROACH_MM_S = 20.0
LIFT_MM_S = 20.0
OPEN_MM_S = 40.0
SLOW_MM_S = 10.0              # homing, release, reopening after a fault, jog

# Currents.
# TMC2209 (Rev H): the Vref trimmer on the driver sets the LIFT current, which is the most the motor can get.
#   The script scales it down over UART for the approach, the hold and the opening. The board cannot read
#   the driver, so nothing confirms that a write arrived. If it did not, everything runs at the lift current.
# A4988 (breadboard): ONE current for everything, set by its trimmer. The approach is then as strong as the lift.
# Set the trimmer by scale (bench_test_procedure.md), not by these numbers.
IRUN_LIFT = 31                # 32/32 of the trimmer current: about 48 N at stall (est.)
IRUN_APPROACH = 7             # 8/32: about 12 N at stall (est.)
IRUN_HOLD = 7                 # hold after the lift
IRUN_OPEN = 7                 # opening and reopening. The pinch study proposes 3 (about 6 N, est.): try it later
IHOLD = 7
TMC_ADDR = 3

# TIME LIMITS, ms. The pinch control. All (est.): first values from the pinch study, to be set by test.
T_HOME_MS = 6000              # home open: up to 33.5 mm at 10 mm/s takes 3.4 s
T_APPROACH_MS = 600           # close to approach: 8.5 mm at 20 mm/s takes 0.43 s (0.53 s from the back stop)
T_LIFT_MS = 1300              # lift: 21.0 mm at 20 mm/s takes 1.05 s
T_HOLD_MS = 1500              # longest hold with the plates closed
T_RELEASE_MS = 800            # 3.0 mm at 10 mm/s takes 0.3 s
T_OPEN_MS = 2500              # opening: 26.5 mm at 40 mm/s takes 0.7 s, plus the slow end
T_REOPEN_MS = 6000            # slow reopening after a fault
HOLD_MS = 1000                # hold used in a cycle when no can sensor is fitted. Must be less than T_HOLD_MS
MANUAL_HOLD_MS = 5000         # single phase keys and jog: the driver stays on this long waiting for the next key,
                              # then the plates reopen by themselves. Longer than T_HOLD_MS on purpose: bench only
TEST_HOLD_MS = 5000           # key t (scale and power cut tests): hold this long, then reopen
T_CAN_RAMP_MS = 3000          # beam 2 must see the can within this time after the lift
CAN_HOLD_MS = 400             # beam 2 must stay blocked this long
PAUSE_BETWEEN_MS = 3000       # key n: pause between cycles, driver off
HW_WDT_MS = 2000

CHECK_EVERY = 16              # STOP, the time limit and the switches are looked at every 16 steps (0.33 mm)
STEP_PULSE_US = 5
LOG_MAX = 40

# ============================ HARDWARE ============================

P = PINS[BOARD]
DRIVER = DRIVERS[BOARD]
HOME_SW = USE_HOME_R or USE_HOME_W

step = Pin(P["STEP"], Pin.OUT, value=0)
dirp = Pin(P["DIR"], Pin.OUT, value=0)
en = Pin(P["EN"], Pin.OUT, value=1)                  # EN is active low: driver off
home_r = Pin(P["HOME_R"], Pin.IN, Pin.PULL_UP) if USE_HOME_R else None
home_w = Pin(P["HOME_W"], Pin.IN, Pin.PULL_UP) if USE_HOME_W else None
in_r = Pin(P["IN_R"], Pin.IN, Pin.PULL_UP) if USE_IN_SWITCHES else None
in_w = Pin(P["IN_W"], Pin.IN, Pin.PULL_UP) if USE_IN_SWITCHES else None
beam1 = Pin(P["BEAM1"], Pin.IN, Pin.PULL_UP) if USE_BEAM1 else None
beam2 = Pin(P["BEAM2"], Pin.IN, Pin.PULL_UP) if USE_BEAM2 else None
stop_in = Pin(P["STOP"], Pin.IN, Pin.PULL_DOWN) if USE_STOP_INPUT else None
ok_out = Pin(P["OK"], Pin.OUT, value=0) if USE_OK_OUT else None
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
stage = None              # where the plates are in the sequence: None (not homed), HOME, APPROACH, CLOSED, RELEASED
pos_mm = None             # travel by step count; None = not known
phase = "IDLE"            # phase the watchdog is timing
deadline = None           # ticks_ms at which the phase is out of time
driver_on = False
last_move_ms = 0
can_checks = USE_BEAM1 or USE_BEAM2
cycles_run = 0
cycles_ok = 0
fault_log = []            # (number, cycle, phase, what, travel mm)
fault_count = 0
t_start_ms = time.ticks_ms()


class Stop(Exception):
    pass


class Limit(Exception):
    pass


class Fault(Exception):
    pass


# ============================ INPUTS ============================

def hr(): return home_r is not None and home_r.value() == MADE
def hw(): return home_w is not None and home_w.value() == MADE
def cr(): return in_r is not None and in_r.value() == MADE
def cw(): return in_w is not None and in_w.value() == MADE
def can_on_car(): return beam1 is not None and beam1.value() == BLOCKED
def can_at_ramp(): return beam2 is not None and beam2.value() == BLOCKED
def stop_pressed(): return stop_in is not None and stop_in.value() == STOP_ACTIVE


def all_home():
    """Every fitted HOME switch is made."""
    return HOME_SW and (hr() or not USE_HOME_R) and (hw() or not USE_HOME_W)


def any_home():
    return hr() or hw()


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
    """One write datagram (as lifter_test_p3.py). There is no read back on Rev H."""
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


def drv_on():
    global driver_on, last_move_ms
    en.value(0)
    driver_on = True
    last_move_ms = time.ticks_ms()
    time.sleep_ms(2)


def off():
    """Driver off. The plates can then be pushed open by hand. A lifted can settles back onto the car (model)."""
    global driver_on
    en.value(1)
    driver_on = False
    if ok_out is not None:
        ok_out.value(0)


def set_ok():
    """OK output on only with the plates HOME, the driver off, no fault and STOP not pressed."""
    if ok_out is None:
        return
    good = state == IDLE and stage == "HOME" and not driver_on and not stop_pressed() and (all_home() or not HOME_SW)
    ok_out.value(1 if good else 0)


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
    """Called every 16 steps and in every wait loop. STOP first, then the time limit of the phase."""
    feed()
    if stop_pressed():
        en.value(1)                                  # driver off before anything else
        raise Stop("STOP button")
    k = poll_key()
    if k is not None and k not in "\r\n":
        en.value(1)
        raise Stop("key")
    if deadline is not None and time.ticks_diff(time.ticks_ms(), deadline) > 0:
        raise Limit(phase)


def wait_ms(ms, until=None):
    """Wait without blocking STOP. until() may end the wait early by returning True."""
    t0 = time.ticks_ms()
    while time.ticks_diff(time.ticks_ms(), t0) < ms:
        check()
        if until is not None and until():
            return True
        time.sleep_ms(5)
    return False


def log_fault(what):
    global fault_count
    fault_count += 1
    row = (fault_count, cycles_run, phase, what, pos_mm)
    fault_log.append(row)
    if len(fault_log) > LOG_MAX:
        fault_log.pop(0)
    print("FAULT %d (cycle %d, phase %s, travel %s): %s" % (row[0], row[1], row[2], fmt_mm(row[4]), what))


def fmt_mm(v):
    return "unknown" if v is None else "%.1f mm" % v


# ============================ MOTION ============================

def move(mm, closing, mm_s, until=None):
    """Step up to mm. until(travelled_mm) may return a reason string to stop. Returns (mm travelled, reason).
    The step times follow a fixed schedule, so the time taken by check() does not slow the move."""
    global pos_mm, last_move_ms
    if closing and pos_mm is not None:
        mm = min(mm, END_MAX_MM - pos_mm)            # never past the end
    steps = int(mm * STEPS_PER_MM + 0.5)
    if steps <= 0:
        return 0.0, "done"
    period = int(1_000_000 / (mm_s * STEPS_PER_MM))
    dirp.value(FORWARD if closing else 1 - FORWARD)
    time.sleep_us(50)
    why = "done"
    i = 0
    t = time.ticks_us()
    try:
        while i < steps:
            if i % CHECK_EVERY == 0:
                check()
                if until is not None:
                    r = until(i / STEPS_PER_MM)
                    if r:
                        why = r
                        break
                if time.ticks_diff(time.ticks_us(), t) > period:
                    t = time.ticks_us()              # fell behind: do not catch up with a burst of fast steps
            step.value(1)
            time.sleep_us(STEP_PULSE_US)
            step.value(0)
            i += 1
            t = time.ticks_add(t, period)
            while time.ticks_diff(t, time.ticks_us()) > 0:
                pass
    finally:
        if pos_mm is not None:
            pos_mm += (i / STEPS_PER_MM) if closing else -(i / STEPS_PER_MM)
        last_move_ms = time.ticks_ms()
    return i / STEPS_PER_MM, why


def home_open():
    """HOME OPEN. With HOME switches (the design): open slowly at the low current until every fitted HOME switch
    is made, then HOME_OFF_MM more. It never closes the plates.
    With no HOME switch: drive open into the hard stop at the low current (the motor stalls there for a moment),
    then close BACK_MM. On the A4988 there is no low current: turn the trimmer down first."""
    global pos_mm, stage
    stage = None
    set_current(IRUN_OPEN)
    drv_on()
    start_phase("HOME", T_HOME_MS)
    if HOME_SW:
        if all_home():
            print("home: HOME already made. Travel taken as 0 (true position between -2 and +1, est.)")
        else:
            mm, why = move(STROKE_MM + BACK_MM + 2.0, False, SLOW_MM_S, lambda m: "home" if all_home() else None)
            if why != "home":
                raise Fault("HOME not found after %.1f mm of opening (room %s, wall %s). Wrong direction (key q), "
                            "pinion loose, switch or wire" % (mm, hr(), hw()))
            move(HOME_OFF_MM, False, SLOW_MM_S)
            print("home: HOME found after %.1f mm" % mm)
    else:
        move(STROKE_MM + BACK_MM + 2.0, False, SLOW_MM_S)
        move(BACK_MM, True, SLOW_MM_S)
        print("home: driven against the hard stop, then %.1f mm in. No switch proves it" % BACK_MM)
    pos_mm = 0.0
    stage = "HOME"
    end_phase()
    off()
    return True


def close_to_approach():
    """CLOSE TO APPROACH: low current from HOME to travel 8.5 (or to both IN switches if fitted).
    The travel is counted from where the HOME switch opens, so each cycle starts from the same place."""
    global pos_mm, stage
    set_current(IRUN_APPROACH)
    drv_on()
    start_phase("APPROACH", T_APPROACH_MS)
    start = pos_mm
    rel = {"r": None, "w": None}
    made = {"r": None, "w": None}

    def trav(m):
        ref = rel["r"] if USE_HOME_R else rel["w"]
        if not HOME_SW or ref is None:
            return start + m
        return HOME_OFF_MM + (m - ref)

    def watch(m):
        if USE_HOME_R and rel["r"] is None and not hr():
            rel["r"] = m
        if USE_HOME_W and rel["w"] is None and not hw():
            rel["w"] = m
        if HOME_SW and m > HOME_OFF_LIMIT_MM and any_home():
            return "not following"
        t = trav(m)
        if USE_IN_SWITCHES:
            if made["r"] is None and cr():
                made["r"] = t
            if made["w"] is None and cw():
                made["w"] = t
            if made["r"] is not None and made["w"] is not None:
                return "in"
            if t >= IN_LIMIT_MM:
                return "no in"
        elif t >= IN_ON_MM:
            return "there"
        return None

    mm, why = move(IN_LIMIT_MM + BACK_MM + 1.0, True, APPROACH_MM_S, watch)
    pos_mm = trav(mm)
    if why == "not following":
        raise Fault("HOME still made after %.1f mm of closing (room %s, wall %s). Pinion screw loose, pin clamp "
                    "slipped, motor not turning, wrong direction, or switch stuck" % (mm, hr(), hw()))
    if why == "no in":
        raise Fault("IN switches not made by %.1f mm (room %s, wall %s): stalled on the way in, or a switch or wire"
                    % (IN_LIMIT_MM, made["r"], made["w"]))
    if why == "done":
        raise Fault("approach ran %.1f mm and did not reach its end point" % mm)
    if rel["r"] is not None and rel["w"] is not None and abs(rel["r"] - rel["w"]) > STEP_TOL_MM:
        raise Fault("HOME switches opened %.1f mm apart (room at %.1f, wall at %.1f): plates out of step"
                    % (abs(rel["r"] - rel["w"]), rel["r"], rel["w"]))
    if USE_IN_SWITCHES:
        if min(made["r"], made["w"]) < IN_EARLY_MM:
            raise Fault("an IN switch made at %.1f mm, model says %.1f: switch fault" % (min(made["r"], made["w"]), IN_ON_MM))
        if abs(made["r"] - made["w"]) > STEP_TOL_MM:
            raise Fault("IN switches made %.1f mm apart: plates out of step" % abs(made["r"] - made["w"]))
        pos_mm = IN_ON_MM                              # the later switch is at IN_ON_MM or just past it
    stage = "APPROACH"
    end_phase()
    return True


def lift():
    """LIFT: lift current, by step count to CLOSED (29.5). The can rolls over at about 27.2 (model)."""
    global stage
    set_current(IRUN_LIFT)
    start_phase("LIFT", T_LIFT_MS)
    mm, why = move(STROKE_MM - pos_mm, True, LIFT_MM_S,
                   (lambda m: None if (cr() and cw()) else "in lost") if USE_IN_SWITCHES else None)
    set_current(IRUN_HOLD)
    if why != "done":
        raise Fault("lift stopped after %.1f mm (%s)" % (mm, why))
    stage = "CLOSED"
    end_phase()
    return True


def hold(ms=None):
    """HOLD: plates held closed at the hold current. With can sensors the hold ends as soon as beam 1 is clear
    and beam 2 has seen the can. Returns (can gone, can arrived); None where the sensor is not fitted or checks are off."""
    set_current(IRUN_HOLD)
    want = HOLD_MS if ms is None else ms
    start_phase("HOLD", T_HOLD_MS)
    use1 = USE_BEAM1 and can_checks
    use2 = USE_BEAM2 and can_checks
    seen = {"gone": None, "ramp_at": None, "arrived": None}
    if use1:
        seen["gone"] = False
    if use2:
        seen["arrived"] = False
    if use1 or use2:
        want = T_HOLD_MS - 100                       # sensors decide; this is the longest

    def look():
        now = time.ticks_ms()
        if use1 and not can_on_car():
            seen["gone"] = True
        if use2:
            if can_at_ramp():
                if seen["ramp_at"] is None:
                    seen["ramp_at"] = now
                if time.ticks_diff(now, seen["ramp_at"]) >= CAN_HOLD_MS:
                    seen["arrived"] = True
            else:
                seen["ramp_at"] = None
        if not (use1 or use2):
            return False
        return (seen["gone"] or not use1) and (seen["arrived"] or not use2)

    wait_ms(want, look)
    end_phase()
    return seen["gone"], seen["arrived"]


def release():
    """RELEASE: opening current, back off RELEASE_MM slowly so the plates leave the can or the object gently."""
    global stage
    set_current(IRUN_OPEN)
    start_phase("RELEASE", T_RELEASE_MS)
    move(min(RELEASE_MM, max(pos_mm - HOME_OFF_MM - 1.0, 0.0)), False, SLOW_MM_S)
    stage = "RELEASED"
    end_phase()
    return True


def open_plates():
    """OPEN: back to HOME at the opening speed and current, then driver off.
    With HOME switches the distance is compared with the step count: steps lost on the way in show up here."""
    global pos_mm, stage
    set_current(IRUN_OPEN)
    drv_on()
    start_phase("OPEN", T_OPEN_MS)
    if HOME_SW and all_home():
        pass                                         # already HOME: nothing to do
    elif HOME_SW:
        expect = pos_mm - HOME_OFF_MM
        mm, why = move(pos_mm + BACK_MM + 1.0, False, OPEN_MM_S, lambda m: "home" if all_home() else None)
        if why != "home":
            raise Fault("HOME not made after %.1f mm of opening (room %s, wall %s). PLATES NOT HOME" % (mm, hr(), hw()))
        move(HOME_OFF_MM, False, SLOW_MM_S)
        if abs(expect - mm) > 2.0:
            print("  note: HOME found after %.1f mm of opening, expected %.1f. Steps lost or slipped: %.1f mm"
                  % (mm, expect, expect - mm))
    else:
        move(pos_mm, False, OPEN_MM_S)
    pos_mm = 0.0
    stage = "HOME"
    end_phase()
    off()
    return True


def reopen(why):
    """Used by the watchdog and by every fault while the plates are closing or closed: slow, low current,
    toward HOME only. Then the driver is turned off and the fault stays latched until key g."""
    global state, pos_mm, stage
    state = FAULT
    stage = None
    print("reopening slowly (%s)" % why)
    try:
        set_current(IRUN_OPEN)
        drv_on()
        start_phase("REOPEN", T_REOPEN_MS)
        if HOME_SW:
            if not all_home():
                mm, r = move(STROKE_MM + BACK_MM + 2.0, False, SLOW_MM_S, lambda m: "home" if all_home() else None)
                if r != "home":
                    log_fault("PLATES NOT HOME after reopening %.1f mm. Driver off" % mm)
                else:
                    move(HOME_OFF_MM, False, SLOW_MM_S)
                    pos_mm = 0.0
            else:
                pos_mm = 0.0
        else:
            move((pos_mm if pos_mm is not None else STROKE_MM) + BACK_MM + 1.0, False, SLOW_MM_S)
            pos_mm = None                            # on or near the hard stop; key g homes again
    except Stop as e:
        state = STOPPED
        log_fault("STOP (%s) while reopening. Plates may not be HOME" % e)
    except Limit:
        log_fault("TIME LIMIT while reopening. PLATES NOT HOME. Driver off")
    finally:
        end_phase()
        off()
    print("driver off. Plates: %s. Press g to recover." % ("HOME" if (all_home() and HOME_SW) else "look"))


def guarded(fn, *args):
    """Run one action. Turns STOP, a time limit or a fault into the right safe state. Returns None if it did not finish."""
    global state
    try:
        return fn(*args)
    except Stop as e:
        off()
        state = STOPPED
        log_fault("STOP (%s). Driver off, plates free by hand. They were NOT reopened" % e)
        end_phase()
    except Limit as e:
        log_fault("TIME LIMIT: phase %s ran past its limit" % e)
        if str(e) in ("HOME", "OPEN", "REOPEN"):
            end_phase()
            off()
            state = FAULT
            print("driver off. PLATES NOT HOME. Press g to recover.")
        else:
            reopen("time limit in " + str(e))
    except Fault as e:
        log_fault(str(e))
        if phase in ("HOME", "OPEN"):
            end_phase()
            off()
            state = FAULT
            print("driver off. Press g to recover.")
        else:
            reopen("fault")
    return None


# ============================ SEQUENCES ============================

def cycle():
    """One cycle: approach, lift, hold, release, open. Returns True if it ran clean (and the can went, if sensed)."""
    global cycles_run, cycles_ok
    use1 = USE_BEAM1 and can_checks
    use2 = USE_BEAM2 and can_checks
    if use2 and can_at_ramp():
        print("RAMP END NOT CLEAR: take the can off the ramp. Nothing moved.")
        return False
    if use1 and not can_on_car():
        print("NO CAN: light beam 1 is clear. Nothing moved. (key b turns the can checks off for a dry run)")
        return False
    cycles_run += 1
    t0 = time.ticks_ms()
    flush_keys()
    close_to_approach()
    lift()
    t_lift = time.ticks_ms()
    gone, arrived = hold()
    release()
    open_plates()
    took = time.ticks_diff(time.ticks_ms(), t0)
    if use2 and not arrived:                         # plates are open and the driver is off: no pinch while waiting
        left = T_CAN_RAMP_MS - time.ticks_diff(time.ticks_ms(), t_lift)
        seen = {"at": None}

        def at_ramp():
            if can_at_ramp():
                if seen["at"] is None:
                    seen["at"] = time.ticks_ms()
                return time.ticks_diff(time.ticks_ms(), seen["at"]) >= CAN_HOLD_MS
            seen["at"] = None
            return False

        arrived = wait_ms(max(left, CAN_HOLD_MS + 50), at_ramp)
    if use1 and (gone is False or can_on_car()):
        log_fault("CAN STUCK: beam 1 still blocked. The can is on the car or on the plates. Plates are HOME")
        return False
    if use2 and not arrived:
        log_fault("CAN LOST: beam 2 did not see the can within %d ms. Plates are HOME" % T_CAN_RAMP_MS)
        return False
    cycles_ok += 1
    print("cycle %d clean, %.1f s%s" % (cycles_run, took / 1000, "" if (use1 or use2) else " (no can sensors: look)"))
    return True


def run_cycles(n, wait_enter):
    """n cycles. wait_enter: wait for Enter (or for the can, if the beams are fitted) before each cycle."""
    good = 0
    for i in range(n):
        if state != IDLE:
            break
        if wait_enter:
            print("cycle %d of %d: put the can on the car, clear the ramp, then press Enter (x ends the run)" % (i + 1, n))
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
    off()
    print("%d of %d cycles clean in this run. Totals: %d run, %d clean, %d faults logged" % (good, n, cycles_run, cycles_ok, fault_count))


def wait_for_enter():
    """True on Enter, False on any other key or STOP. Driver is off while waiting."""
    off()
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
    """Direction check, no can, no car. 3 mm the way FORWARD says is closing, at the low current, then back."""
    if HOME_SW and not all_home():
        print("push both plates open by hand until key s shows HOME made, then press q again")
        return
    set_current(IRUN_APPROACH)
    drv_on()
    start_phase("JOG", 3000)
    move(3.0, True, SLOW_MM_S)
    if HOME_SW:
        if any_home():
            print("a HOME switch is still made after 3 mm of closing. FORWARD is wrong (the plates pushed on the "
                  "back stops) or a plate is not following. Look, then set FORWARD = %d and try again." % (1 - FORWARD))
        else:
            print("direction is right: the HOME switches opened.")
        move(4.0, False, SLOW_MM_S, lambda m: "home" if all_home() else None)
    else:
        print("did the plates move 3 mm TOWARD the track? If not, set FORWARD = %d." % (1 - FORWARD))
        move(3.0, False, SLOW_MM_S)
    end_phase()
    off()


def jog(closing):
    """1 mm at the slow speed and the low current. Works before homing (travel unknown): take care near the ends."""
    global stage
    set_current(IRUN_APPROACH if closing else IRUN_OPEN)
    drv_on()
    start_phase("JOG", 1000)
    mm, why = move(JOG_MM, closing, SLOW_MM_S)
    end_phase()
    stage = None                                     # after a jog press 0 to home again before a cycle
    print("jog %s %.1f mm. Travel %s. Driver stays on %d s. Press 0 before a cycle." % ("in" if closing else "out", mm, fmt_mm(pos_mm), MANUAL_HOLD_MS // 1000))


def test_hold(travel, lift_current):
    """Scale and power cut tests: from HOME close to a travel and hold TEST_HOLD_MS, then reopen.
    Approach current to travel 8.5 at most; the lift current comes on after 8.5 only (as in a cycle)."""
    global stage
    travel = min(max(travel, 0.0), END_MAX_MM)
    close_first = min(travel, IN_ON_MM)
    set_current(IRUN_APPROACH)
    drv_on()
    start_phase("TEST", TEST_HOLD_MS + 4000)
    move(close_first - pos_mm, True, SLOW_MM_S)
    if travel > IN_ON_MM:
        set_current(IRUN_LIFT if lift_current else IRUN_APPROACH)
        move(travel - pos_mm, True, SLOW_MM_S)
    else:
        lift_current = False                         # up to 8.5 the plates never get the lift current
    stage = "CLOSED"
    print("holding at %.1f mm, %s current, for %d s. Read the scale now." % (pos_mm, "LIFT" if lift_current else "APPROACH", TEST_HOLD_MS // 1000))
    wait_ms(TEST_HOLD_MS)
    release()
    open_plates()


# ============================ MENU ============================

HELP = """
==== Glacier Station unloader bench test ====   board: %s, driver: %s
 x or space  STOP: driver off (any key stops a move)
 g  recover after STOP or a fault: opens slowly to HOME
 s  status and inputs        w  watch inputs (any key ends)
 q  direction check (3 mm)   0  home open
 j  jog 1 mm in              k  jog 1 mm out
 a  close to approach        l  lift        d  hold
 r  release                  o  open to HOME
 1  one cycle                n  N cycles    m  N cycles, Enter before each
 t  close to a travel and hold 5 s (scale and power cut tests)
 b  can checks on or off     f  fault log   c  clear counts and log
 h  this list
In Thonny press Enter after the key."""


def show_status():
    print("state %s, stage %s, travel %s, driver %s, can checks %s" % (state, stage, fmt_mm(pos_mm), "ON" if driver_on else "off", "on" if can_checks else "off"))
    print("  HOME room %s  wall %s | IN room %s  wall %s | beam 1 can on car %s | beam 2 can at ramp %s | STOP %s" % (
        hr() if USE_HOME_R else "-", hw() if USE_HOME_W else "-",
        cr() if USE_IN_SWITCHES else "-", cw() if USE_IN_SWITCHES else "-",
        can_on_car() if USE_BEAM1 else "-", can_at_ramp() if USE_BEAM2 else "-",
        stop_pressed() if USE_STOP_INPUT else "-"))
    print("  cycles run %d, clean %d, faults logged %d, up %d s" % (cycles_run, cycles_ok, fault_count, time.ticks_diff(time.ticks_ms(), t_start_ms) // 1000))


def watch_inputs():
    """Print the inputs when one changes. Driver off: move the plates by hand. Any key ends."""
    off()
    flush_keys()
    last = None
    print("watching inputs, driver off. Any key ends.")
    while poll_key() is None:
        feed()
        now = (hr(), hw(), cr(), cw(), can_on_car(), can_at_ramp(), stop_pressed())
        if now != last:
            print("  HOME R %s W %s | IN R %s W %s | beam 1 %s | beam 2 %s | STOP %s" % now)
            last = now
        time.sleep_ms(20)
    flush_keys()


def read_number(prompt, lo, hi):
    """Read a number and Enter without blocking the watchdog. Driver off while waiting. None if not valid."""
    off()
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
            print("refused: plates are at stage %s, this key needs %s." % (stage, " or ".join(need_stage)))
            return False
    flush_keys()
    return True


def recover():
    global state
    if stop_pressed():
        print("refused: STOP is open. Release the button, then press g.")
        return
    state = IDLE
    flush_keys()
    if guarded(home_open):
        print("recovered: plates HOME, driver off.")


def idle_service():
    """Runs between keys. The driver never stays on at the menu longer than MANUAL_HOLD_MS."""
    global state
    feed()
    if driver_on:
        if stop_pressed():
            off()
            state = STOPPED
            log_fault("STOP button at the menu with the driver on. Driver off")
        elif time.ticks_diff(time.ticks_ms(), last_move_ms) > MANUAL_HOLD_MS:
            print("no key for %d s with the driver on:" % (MANUAL_HOLD_MS // 1000))
            if stage in ("APPROACH", "CLOSED", "RELEASED") and state == IDLE:
                guarded(open_plates)
            else:
                off()
                print("driver off.")
    set_ok()


def do_key(k):
    global can_checks, cycles_run, cycles_ok, fault_count, state
    if k in "xX ":
        was = driver_on
        off()
        if was and stage != "HOME":
            state = STOPPED
        print("STOP: driver off." + (" Press g to recover." if state == STOPPED else ""))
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
            guarded(home_open)
    elif k == "j" or k == "k":
        if ready():
            guarded(jog, k == "j")
    elif k == "a":
        if ready(("HOME",)):
            if guarded(close_to_approach):
                print("at approach, travel %s. Driver on: next key within %d s (l lift, o open)." % (fmt_mm(pos_mm), MANUAL_HOLD_MS // 1000))
    elif k == "l":
        if ready(("APPROACH",)):
            if guarded(lift):
                print("closed, travel %s. Driver on: next key within %d s (d hold, r release, o open)." % (fmt_mm(pos_mm), MANUAL_HOLD_MS // 1000))
    elif k == "d":
        if ready(("CLOSED", "APPROACH")):
            if guarded(hold) is not None:
                print("held %d ms. Next key within %d s (r release, o open)." % (HOLD_MS, MANUAL_HOLD_MS // 1000))
    elif k == "r":
        if ready(("CLOSED", "APPROACH")):
            guarded(release)
    elif k == "o":
        if ready(("HOME", "APPROACH", "CLOSED", "RELEASED")):
            if guarded(open_plates):
                print("open: plates HOME, driver off.")
    elif k == "1":
        if ready(("HOME",)):
            guarded(cycle)
    elif k == "n" or k == "m":
        if ready(("HOME",)):
            n = read_number("how many cycles (1 to 500), then Enter:", 1, 500)
            if n is not None:
                run_cycles(int(n), k == "m")
    elif k == "t":
        if ready(("HOME",)):
            mm = read_number("travel in mm (0 to %.1f), then Enter:" % END_MAX_MM, 0, END_MAX_MM)
            if mm is None:
                return
            c = read_number("current: 1 = approach, 2 = lift (lift only acts past %.1f mm), then Enter:" % IN_ON_MM, 1, 2)
            if c is None:
                return
            flush_keys()
            guarded(test_hold, mm, c == 2)
    elif k == "b":
        can_checks = not can_checks
        print("can checks", "on" if can_checks else "off", "" if (USE_BEAM1 or USE_BEAM2) else "(no beam is fitted in the config, so nothing changes)")
    elif k == "f":
        print("fault log (%d logged, last %d kept):" % (fault_count, len(fault_log)))
        for row in fault_log:
            print("  %d  cycle %d  phase %s  travel %s  %s" % (row[0], row[1], row[2], fmt_mm(row[4]), row[3]))
    elif k == "c":
        cycles_run = cycles_ok = fault_count = 0
        while fault_log:
            fault_log.pop()
        print("counts and log cleared")
    else:
        print("unknown key", repr(k), "- h for the list")


def menu():
    global wdt
    off()
    print("NOT RUN ON HARDWARE. Bench only, no train running. Hands out of the plates while the driver is on.")
    if DRIVER == "A4988":
        print("A4988: one current for everything. The approach is as strong as the lift. Set the trimmer by scale.")
    if not HOME_SW:
        print("No HOME switch in the config: homing drives against the hard stop.")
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
        off()                                        # Ctrl-C or any error: driver off
        print("driver off")


if __name__ == "__main__":
    menu()
