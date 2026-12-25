# Train pusher bench test, layout G (motor lying flat, 14 tooth pinion), using the beer elevator's driver and inputs.
# Copy of pusher_test/pusher_test.py. Only MM_PER_REV (steps per mm) and these comments are changed.
# SET THE DRIVER CURRENT LOW BEFORE THE FIRST RUN. At full current a jam is pushed with about 56 N (estimate).
# Aim: the bar stalls against about 14 N, which is about 25 % of the motor's rated current (estimate, set by test).
# The current is set on the TMC2209 driver (Vref trimmer or UART), not in this script. See README.md.
# Motor on the elevator motor connector.
# HOME switch on IN1, ramp end switch on IN2, EXTENDED switch on IN3.
# Run from Thonny. Do not save as main.py on the elevator board.
# NOT RUN ON HARDWARE (written 2026-12-20). Modelled on fridge_unloader/firmware/fridge_test.py.
#
# Follows steps 3 to 7 of train_unloader_sequence_checks.png with the three jig switches:
#   3 interlocks, 4 push, 5 and 6 can arrived, 7 pusher back. Every move has a time limit.
from machine import Pin
import time

STEP_PIN = 6
DIR_PIN = 5
EN_PIN = 4            # active low
HOME_PIN = 13         # board IN1, S7 pusher HOME
RAMP_PIN = 12         # board IN2, S9 can at ramp end
EXT_PIN = 11          # board IN3, S8 pusher EXTENDED
PRESSED = 1           # same as the elevator limit switches. Change to 0 if reversed.
RAMP_SWITCH_FITTED = True   # False = run without the ramp end switch (the can check is skipped)

MICROSTEPS = 16
MM_PER_REV = 65.973           # pinion 14 teeth, module 1.5: pitch diameter 21 mm
STEPS_PER_MM = 200 * MICROSTEPS / MM_PER_REV      # 48.5
STROKE_MM = 50.0              # HOME to EXTENDED in the model. The hard stop is at 52.
PUSH_MM_S = 20.0              # slow default
BACK_MM_S = 40.0
HOME_MM_S = 10.0
FORWARD = 1           # DIR level that moves the bar toward the track. Swap to 0 if wrong.

# time limits, ms (estimates, set by test)
T_PUSH_MS = 4000      # push 2.5 s plus margin
T_BACK_MS = 2800      # return 1.25 s plus margin
T_HOME_MS = 8000      # slow homing over the full travel
T_CAN_MS = 3000       # can at the ramp end after EXTENDED
CAN_HOLD_MS = 500     # ramp end switch must stay made this long
EXTRA_MM = 1.5        # search past the model stroke for a switch before giving up (hard stop at 2)
EARLY_FRACTION = 0.5  # EXTENDED before this part of the stroke is a switch fault

step = Pin(STEP_PIN, Pin.OUT, value=0)
dirp = Pin(DIR_PIN, Pin.OUT, value=0)
en = Pin(EN_PIN, Pin.OUT, value=1)          # driver off
home_sw = Pin(HOME_PIN, Pin.IN, Pin.PULL_UP)
ext_sw = Pin(EXT_PIN, Pin.IN, Pin.PULL_UP)
ramp_sw = Pin(RAMP_PIN, Pin.IN, Pin.PULL_UP)

last_fault = None


def at_home():
    return home_sw.value() == PRESSED


def at_ext():
    return ext_sw.value() == PRESSED


def can_at_ramp_end():
    return ramp_sw.value() == PRESSED


def fault(msg):
    """Motor off, message printed, fault kept for run()."""
    global last_fault
    en.value(1)
    last_fault = msg
    print("FAULT:", msg)
    return False


def switches():
    """Print the three switches twice a second. Move the sled by hand. Ctrl-C to stop."""
    en.value(1)
    while True:
        print("HOME", at_home(), " EXTENDED", at_ext(), " RAMP END", can_at_ramp_end())
        time.sleep_ms(500)


def delay_us(mm_s):
    return int(1_000_000 / (mm_s * STEPS_PER_MM))


def move(mm, toward_track, mm_s, stop_when=None, limit_ms=None):
    """Step the motor. Returns (steps taken, reason): reason is "done", "switch" or "time"."""
    steps = int(mm * STEPS_PER_MM)
    d = delay_us(mm_s)
    dirp.value(FORWARD if toward_track else 1 - FORWARD)
    time.sleep_us(50)
    t0 = time.ticks_ms()
    for i in range(steps):
        if stop_when and stop_when():
            return i, "switch"
        if limit_ms is not None and (i & 31) == 0 and time.ticks_diff(time.ticks_ms(), t0) > limit_ms:
            return i, "time"
        step.value(1)
        time.sleep_us(5)
        step.value(0)
        time.sleep_us(d)
    return steps, "done"


def home():
    """Run back slowly until HOME closes. Never moves toward the track."""
    if at_home() and at_ext():
        return fault("SWITCH FAULT: HOME and EXTENDED are both made")
    en.value(0)
    if at_home():
        print("already at HOME")
        return True
    n, why = move(STROKE_MM + 6, False, HOME_MM_S, stop_when=at_home, limit_ms=T_HOME_MS)
    if not at_home():
        return fault("PUSHER NOT HOME: HOME not made after %d steps (%s)" % (n, why))
    print("home: found after", n, "steps")
    return True


def push(mm_s=PUSH_MM_S):
    """HOME to EXTENDED. Stops on the EXTENDED switch. Returns True if it was reached in time and at the right count."""
    if not at_home():
        return fault("PUSHER NOT HOME: push refused, run home() first")
    if at_ext():
        return fault("SWITCH FAULT: EXTENDED made while at HOME")
    if RAMP_SWITCH_FITTED and can_at_ramp_end():
        return fault("RAMP END NOT CLEAR: take the can off the ramp")
    en.value(0)
    limit = T_PUSH_MS * PUSH_MM_S / mm_s
    n, why = move(STROKE_MM + EXTRA_MM, True, mm_s, stop_when=at_ext, limit_ms=limit)
    mm = n / STEPS_PER_MM
    if why == "time":
        return fault("PUSHER JAM: EXTENDED not made in %d ms (%.1f mm travelled)" % (limit, mm))
    if not at_ext():
        return fault("PUSHER JAM or steps lost: EXTENDED not made after %.1f mm" % mm)
    if at_home():
        return fault("SWITCH FAULT: HOME still made at EXTENDED")
    if mm < STROKE_MM * EARLY_FRACTION:
        return fault("SWITCH FAULT: EXTENDED made after only %.1f mm" % mm)
    if abs(mm - STROKE_MM) > STROKE_MM * 0.10:
        print("  note: EXTENDED made at %.1f mm, model says %.1f. Move the switch or change STROKE_MM." % (mm, STROKE_MM))
    print("push: EXTENDED after %.1f mm" % mm)
    return True


def wait_for_can():
    """Ramp end switch made within the time limit and held. True if the can arrived."""
    if not RAMP_SWITCH_FITTED:
        return True
    t0 = time.ticks_ms()
    made_at = None
    while time.ticks_diff(time.ticks_ms(), t0) < T_CAN_MS + CAN_HOLD_MS:
        if can_at_ramp_end():
            if made_at is None:
                made_at = time.ticks_ms()
            if time.ticks_diff(time.ticks_ms(), made_at) >= CAN_HOLD_MS:
                print("can at ramp end after %d ms" % time.ticks_diff(made_at, t0))
                return True
        else:
            made_at = None
        time.sleep_ms(10)
    return False


def retract(mm_s=BACK_MM_S):
    """EXTENDED (or anywhere) back to HOME. Stops on the HOME switch."""
    en.value(0)
    limit = T_BACK_MS * BACK_MM_S / mm_s
    n, why = move(STROKE_MM + EXTRA_MM, False, mm_s, stop_when=at_home, limit_ms=limit)
    if not at_home():
        extra, why = move(6, False, HOME_MM_S, stop_when=at_home, limit_ms=2000)
        if not at_home():
            return fault("PUSHER NOT HOME: HOME not made on the way back (%s)" % why)
        print("  HOME not made at the end of the stroke, found %d steps later" % extra)
    return True


def cycle(mm_s=PUSH_MM_S):
    """One can: push, check the can arrived, return. Returns True if every check passed."""
    if not push(mm_s):
        if last_fault and last_fault.startswith("PUSHER JAM"):
            en.value(0)
            retract()
            en.value(1)
        return False
    arrived = wait_for_can()
    back = retract()
    if not back:
        return False
    if not arrived:
        return fault("CAN LOST: ramp end switch not made within %d ms of EXTENDED. Pusher is HOME." % T_CAN_MS)
    return True


def run(n=3, mm_s=PUSH_MM_S):
    """Home, then n cycles. Waits for the can to be put back on the car between cycles."""
    global last_fault
    last_fault = None
    if not home():
        return
    good = 0
    for i in range(n):
        if RAMP_SWITCH_FITTED:
            print("cycle", i + 1, ": put the can on the car and clear the ramp")
            while can_at_ramp_end():
                time.sleep_ms(100)
            time.sleep_ms(3000)
        ok = cycle(mm_s)
        good += ok
        print("cycle", i + 1, "OK" if ok else "FAILED: " + str(last_fault))
        if not ok:
            break
        time.sleep_ms(1500)
    en.value(1)                  # motor off at HOME
    print(good, "of", n, "cycles clean")


print("NOT RUN ON HARDWARE. Try: switches()  then  home()  then  push()  retract()  then  run(1)")
