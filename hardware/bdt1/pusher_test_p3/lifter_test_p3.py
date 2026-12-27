# Train lifter test, layout P3 (two plates hung on steel pins from two carriages on two steel rods over the track; one motor and one pinion
# in the room tower; nothing under the board), Rev H elevator board. The logic is the layout P2 script: the switches, beams and currents are the same.
# NOT RUN ON HARDWARE (written 2026-12-21). Syntax checked only. Run from Thonny. Do not save as main.py on the elevator board.
#
# Layout P3 note: the carriage pins cross light beam 1 between about 12 and 25 mm of travel. Beam 1 is therefore read only with the
# plates at HOME (recover, CHECK, VERIFY) or held closed (DWELL). Do not add a read of can_on_car() inside a move.
#
# What this script does that the layout P script did not:
#   every plate has its own HOME switch and IN switch (made from travel 8.5 to the end); the two plates are compared on every move
#   two current settings: low until BOTH IN switches prove the plates have reached travel 8.5, then higher for the lift;
#   low again for opening and for recovery. A stall on the way in is therefore at the low current and is seen as a missing IN switch
#   the end of the stroke (CLOSED, 29.5) is by step count from the IN switches; the light beams prove the can went
#   light beam 1 says a can is on the car before the cycle and gone after it; light beam 2 says it reached the ramp end
#   a TRAIN OK output that is on only with both plates HOME, both IN switches open, no fault and STOP not pressed
#   start-up and every fault path open the plates slowly at the low current; nothing closes the plates at start-up
#
# The Rev H board can write to the TMC2209 (GP43 through 1 k) and cannot read it. StallGuard and the driver status
# are therefore NOT used. A stall is found by step count against the switches, and by time limits.
# The current is set in two places: the Vref trimmer on the driver sets the LIFT current (the most the motor can get),
# and this script scales it down over UART for the approach. If the UART write does not arrive, the approach runs at
# the lift current: bounded by the trimmer, but not as gentle. The script cannot tell. Check it on the bench (README).
#
# Wiring (README has the table). All switches: common to GND, normally open contact to the input, so the input is LOW
# when the switch is made and a wire that has come off reads "not made".
#   IN1 GP13  HOME, room plate          IN2 GP12  HOME, wall plate
#   IN3 GP11  IN, room plate            IN5 GP9   IN, wall plate (JP3 changed: cut 1-2, bridge 2-3; the fan then runs always)
#   IN4 GP10  light beam 1, over the car        IN6 GP8   light beam 2, ramp end
#   STOP GP44 low = stop                LED2 GP3  TRAIN OK, 5 V when the train may move
# The two loop switches (one per plate) are NOT wired to this board. They are in series as a dry contact for the train
# controller, which should need both that loop closed and TRAIN OK high.
from machine import Pin, UART
import time

STEP_PIN, DIR_PIN, EN_PIN = 6, 5, 4       # EN is active low
HOME_R_PIN, HOME_W_PIN, IN_R_PIN, IN_W_PIN = 13, 12, 11, 9
BEAM1_PIN, BEAM2_PIN, STOP_PIN, TRAIN_OK_PIN, UART_TX_PIN = 10, 8, 44, 3, 43
MADE = 0              # input level with a switch made
BLOCKED = 0           # input level with a light beam blocked (open collector receiver: check on the bench with beams())
STOP_ACTIVE = 0
FORWARD = 1           # DIR level that closes the plates. Found by first_run(); swap to 0 if it reports the wrong direction.

MICROSTEPS = 16
MM_PER_REV = 65.973                       # 14 teeth, module 1.5
STEPS_PER_MM = 200 * MICROSTEPS / MM_PER_REV      # 48.5
STROKE_MM = 29.5      # HOME to CLOSED in the model, each plate. Hard stops at -2.0 and 31.0.
HOME_OFF_MM = 1.0     # HOME switches open here in the model
IN_ON_MM = 8.5        # IN switches close here in the model. Both edges are under the can at 10.3 at the earliest.
IN_EARLY_MM = 6.0             # an IN switch made before this: switch fault (a tall can stalls the plates at 5.75 in the model)
IN_LIMIT_MM = 10.0            # an IN switch not made by this: stall or jam on the way in
HOME_OFF_LIMIT_MM = 3.0       # a HOME switch still made after this travel: that plate is not following
STEP_TOL_MM = 1.0             # most the two plates may differ where their switches change
END_MAX_MM = 30.5             # never step past this (hard stop at 31.0)
APPROACH_MM_S, LIFT_MM_S, OPEN_MM_S, SLOW_MM_S = 20.0, 20.0, 40.0, 10.0

# TMC2209 over UART, write only. Address 3 (MS1 = MS2 = 3V3 on Rev H).
TMC_ADDR = 3
IRUN_LIFT = 31        # the Vref trimmer sets what this is in amps: about 48 N at stall in the model (est.)
IRUN_APPROACH = 7     # 8/32 of the lift current: about 12 N at stall (est.)
IHOLD = 7

# time limits, ms (estimates, set by test)
T_MOVE_MARGIN = 1.6           # time limit = distance / speed x this, plus 300 ms
T_CAN_GONE_MS = 1500          # beam 1 clear after the end of the stroke
T_CAN_RAMP_MS = 3000          # beam 2 blocked after the end of the stroke
CAN_HOLD_MS = 400             # beam 2 must stay blocked this long
MOTOR_ON_MAX_MS = 20000       # longest the motor stays powered in one command (heat)

step = Pin(STEP_PIN, Pin.OUT, value=0)
dirp = Pin(DIR_PIN, Pin.OUT, value=0)
en = Pin(EN_PIN, Pin.OUT, value=1)                    # driver off
train_ok = Pin(TRAIN_OK_PIN, Pin.OUT, value=0)        # train NOT allowed until proved
home_r = Pin(HOME_R_PIN, Pin.IN, Pin.PULL_UP)
home_w = Pin(HOME_W_PIN, Pin.IN, Pin.PULL_UP)
in_r = Pin(IN_R_PIN, Pin.IN, Pin.PULL_UP)
in_w = Pin(IN_W_PIN, Pin.IN, Pin.PULL_UP)
beam1 = Pin(BEAM1_PIN, Pin.IN, Pin.PULL_UP)
beam2 = Pin(BEAM2_PIN, Pin.IN, Pin.PULL_UP)
stop_in = Pin(STOP_PIN, Pin.IN, Pin.PULL_UP)

# states
BOOT, RECOVER, IDLE, CHECK, APPROACH, LIFT, DWELL, OPEN, VERIFY, FAULT = "BOOT", "RECOVER", "IDLE", "CHECK", "APPROACH", "LIFT", "DWELL", "OPEN", "VERIFY", "FAULT"
state = BOOT
last_fault = None
pos_mm = None         # travel by step count since HOME was last found; None = not known
uart = None


# ---------------- inputs ----------------
def hr(): return home_r.value() == MADE
def hw(): return home_w.value() == MADE
def cr(): return in_r.value() == MADE
def cw(): return in_w.value() == MADE
def can_on_car(): return beam1.value() == BLOCKED
def can_at_ramp(): return beam2.value() == BLOCKED
def stop_pressed(): return stop_in.value() == STOP_ACTIVE
def both_home(): return hr() and hw()
def both_in(): return cr() and cw()


def switches():
    """Print every input twice a second. Move the plates by hand with the motor off. Ctrl-C to stop."""
    en.value(1)
    while True:
        print("HOME R", hr(), "W", hw(), " IN R", cr(), "W", cw(), " BEAM1 can on car", can_on_car(), " BEAM2 can at ramp", can_at_ramp(), " STOP", stop_pressed(), " TRAIN OK", train_ok.value())
        time.sleep_ms(500)


beams = switches


# ---------------- driver ----------------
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
    """One write datagram. There is no read back on Rev H: nothing confirms that it arrived."""
    global uart
    if uart is None:
        uart = UART(1, baudrate=115200, tx=UART_TX_PIN)
    d = bytearray([0x05, TMC_ADDR, reg | 0x80, (value >> 24) & 0xFF, (value >> 16) & 0xFF, (value >> 8) & 0xFF, value & 0xFF])
    d.append(_crc(d))
    uart.write(d)
    time.sleep_ms(4)


def set_current(irun):
    """Sent three times because it cannot be read back. GCONF 0x41: Vref still scales the current, PDN pin used for UART."""
    for _ in range(3):
        tmc_write(0x00, 0x41)
        tmc_write(0x10, (4 << 16) | (irun << 8) | IHOLD)


def off():
    """Motor off. With a can lifted the plates hold or open by themselves and the can goes back down (README, power loss)."""
    en.value(1)


def fault(msg, name="FAULT"):
    """Latch a fault: TRAIN OK off, message kept. Cleared only by recover()."""
    global last_fault, state
    train_ok.value(0)
    last_fault = name + ": " + msg
    state = FAULT
    print(last_fault)
    return False


# ---------------- motion ----------------
def move(mm, closing, mm_s, watch=None):
    """Step up to mm. watch(travelled_mm) may return a reason string to stop. Returns (mm travelled, reason).
    Reasons: "done", "time", "stop", or what watch returned. STOP and the time limit are looked at every 16 steps."""
    global pos_mm
    steps = int(mm * STEPS_PER_MM)
    d = int(1_000_000 / (mm_s * STEPS_PER_MM))
    limit_ms = int(mm / mm_s * 1000 * T_MOVE_MARGIN) + 300
    dirp.value(FORWARD if closing else 1 - FORWARD)
    time.sleep_us(50)
    t0 = time.ticks_ms()
    why = "done"
    i = 0
    while i < steps:
        if (i & 15) == 0:
            if stop_pressed():
                why = "stop"
                break
            if time.ticks_diff(time.ticks_ms(), t0) > limit_ms:
                why = "time"
                break
            if watch:
                r = watch(i / STEPS_PER_MM)
                if r:
                    why = r
                    break
        step.value(1)
        time.sleep_us(5)
        step.value(0)
        time.sleep_us(d)
        i += 1
    done = i / STEPS_PER_MM
    if pos_mm is not None:
        pos_mm += done if closing else -done
    return done, why


def open_slow(reason):
    """Safe opening used by start-up and by every fault path. Low current, slow, never toward the track.
    Returns True with both plates HOME. The can, if one was part lifted, goes back down onto the car."""
    global pos_mm
    train_ok.value(0)
    if both_home():
        off()
        pos_mm = 0.0
        return True
    set_current(IRUN_APPROACH)
    en.value(0)
    seen = {"r": None, "w": None}

    def watch(mm):
        if not started_in and (cr() or cw()):
            return "direction"                 # an IN switch closed while opening: the motor is turning the wrong way
        if seen["r"] is None and hr():
            seen["r"] = mm
        if seen["w"] is None and hw():
            seen["w"] = mm
        if hr() and hw():
            return "home"
        return None

    started_in = cr() or cw()
    mm, why = move(STROKE_MM + 4.0, False, SLOW_MM_S, watch)
    off()
    if why == "stop":
        return fault("STOP pressed while opening (%s). Plates are not HOME. The train must not move." % reason, "STOP")
    if why == "direction":
        return fault("an IN switch closed while opening. Swap FORWARD (or two motor wires). The train must not move.", "WRONG DIRECTION")
    if not both_home():
        which = ("room " if not hr() else "") + ("wall" if not hw() else "")
        return fault("HOME not made on: %s after %.1f mm (%s, during %s). The train must not move." % (which, mm, why, reason), "PLATES NOT HOME")
    if seen["r"] is not None and seen["w"] is not None and abs(seen["r"] - seen["w"]) > STEP_TOL_MM + 1.0:
        return fault("HOME made %.1f mm apart (room %.1f, wall %.1f). A plate has slipped on its pins or a rack has jumped." % (abs(seen["r"] - seen["w"]), seen["r"], seen["w"]), "PLATES OUT OF STEP")
    pos_mm = 0.0
    return True


def idle_ok():
    """Everything that must be true before TRAIN OK is given."""
    if stop_pressed():
        return fault("STOP is pressed", "STOP")
    if not both_home():
        return fault("a HOME switch is not made at rest (room %s, wall %s)" % (hr(), hw()), "PLATES NOT HOME")
    if cr() or cw():
        return fault("an IN switch is made with the plates HOME (room %s, wall %s): switch stuck or wire shorted" % (cr(), cw()), "SWITCH FAULT")
    return True


def recover():
    """Start-up and fault recovery. Clears the fault, opens slowly, then decides. Never closes the plates."""
    global state, last_fault
    state = RECOVER
    last_fault = None
    train_ok.value(0)
    off()
    if stop_pressed():
        return fault("STOP is pressed: release it, then recover()", "STOP")
    if not open_slow("recovery"):
        return False
    time.sleep_ms(300)                         # anything rolling comes to rest
    if not idle_ok():
        return False
    where = "on the car or the plates" if can_on_car() else ("at the ramp end" if can_at_ramp() else "not seen")
    print("recover: both plates HOME. Can:", where)
    state = IDLE
    train_ok.value(1)
    return True


def deliver():
    """One can. The caller promises the train is stopped with the car at the station. Returns True if the can reached the ramp end."""
    global state
    if state != IDLE:
        print("refused: state is", state, "- run recover()")
        return False
    # CHECK: nothing moves yet
    state = CHECK
    train_ok.value(0)                          # from here the train must not move
    if not idle_ok():
        return False
    if can_at_ramp():
        state = IDLE
        train_ok.value(1)
        print("RAMP END NOT CLEAR: take the can off the ramp. Nothing moved.")
        return False
    if not can_on_car():
        state = IDLE
        train_ok.value(1)
        print("NO CAN: light beam 1 is clear. Nothing moved.")
        return False

    # APPROACH: low current until both IN switches are made
    state = APPROACH
    t_on = time.ticks_ms()
    set_current(IRUN_APPROACH)
    en.value(0)
    rel = {"r": None, "w": None}
    made = {"r": None, "w": None}

    def watch_a(mm):
        if rel["r"] is None and not hr():
            rel["r"] = mm
        if rel["w"] is None and not hw():
            rel["w"] = mm
        if mm > HOME_OFF_LIMIT_MM and (hr() or hw()):
            return "not following"
        if made["r"] is None and cr():
            made["r"] = mm
        if made["w"] is None and cw():
            made["w"] = mm
        if made["r"] is not None and made["w"] is not None:
            return "in"
        return None

    mm, why = move(IN_LIMIT_MM, True, APPROACH_MM_S, watch_a)
    if why != "in":
        if why == "not following":
            msg, name = "HOME still made at %.1f mm on: %s%s. Pinion screw loose, pin clamp slipped, motor not turning, or switch stuck" % (mm, "room " if hr() else "", "wall" if hw() else ""), "PLATE NOT FOLLOWING"
        elif why == "stop":
            msg, name = "STOP pressed at %.1f mm" % mm, "STOP"
        elif made["r"] is not None or made["w"] is not None:
            msg, name = "only one IN switch made by %.1f mm (room %s, wall %s): a plate has slipped, or a switch or wire has failed" % (mm, made["r"], made["w"]), "PLATES OUT OF STEP"
        else:
            msg, name = "IN switches not made by %.1f mm (%s). Stalled at the low current: tall can, object, derailed car, hand, or approach current too low" % (mm, why), "LIFTER JAM"
        open_slow("approach fault")
        return fault(msg, name)
    if min(made["r"], made["w"]) < IN_EARLY_MM:
        open_slow("in early")
        return fault("an IN switch made at %.1f mm, model says %.1f: switch fault" % (min(made["r"], made["w"]), IN_ON_MM), "SWITCH FAULT")
    if abs(made["r"] - made["w"]) > STEP_TOL_MM or (rel["r"] is not None and rel["w"] is not None and abs(rel["r"] - rel["w"]) > STEP_TOL_MM):
        open_slow("out of step")
        return fault("switches changed more than %.1f mm apart: HOME off room %s wall %s, IN on room %s wall %s" % (STEP_TOL_MM, rel["r"], rel["w"], made["r"], made["w"]), "PLATES OUT OF STEP")
    if hr() or hw():
        open_slow("home and in")
        return fault("a HOME switch is made with the plates IN (room %s, wall %s): switch stuck or wire shorted" % (hr(), hw()), "SWITCH FAULT")

    # LIFT: lift current, by step count from the IN switches to the end of the stroke
    state = LIFT
    set_current(IRUN_LIFT)
    t_in = max(made["r"], made["w"])           # the later of the two is at IN_ON_MM or behind it
    todo = min(STROKE_MM - IN_ON_MM, END_MAX_MM - mm)
    mm2, why = move(todo, True, LIFT_MM_S, lambda m: None if (cr() and cw()) else "in lost")
    set_current(IRUN_APPROACH)
    if why != "done":
        name = {"stop": "STOP", "in lost": "SWITCH FAULT", "time": "LIFTER JAM"}.get(why, "FAULT")
        open_slow("lift fault")                # the can goes back down onto the car
        return fault("lift stopped %.1f mm after the IN switches (%s), IN at %.1f" % (mm2, why, t_in), name)

    # DWELL: plates held closed; the can should be gone from beam 1 and arrive at beam 2
    state = DWELL
    t0 = time.ticks_ms()
    gone_at, ramp_at, arrived = None, None, False
    while time.ticks_diff(time.ticks_ms(), t0) < T_CAN_RAMP_MS + CAN_HOLD_MS:
        now = time.ticks_ms()
        if stop_pressed():
            break
        if gone_at is None and not can_on_car():
            gone_at = now
        if can_at_ramp():
            if ramp_at is None:
                ramp_at = now
            if time.ticks_diff(now, ramp_at) >= CAN_HOLD_MS:
                arrived = True
                break
        else:
            ramp_at = None
        if gone_at is None and time.ticks_diff(now, t0) > T_CAN_GONE_MS:
            break
        time.sleep_ms(10)

    # OPEN
    state = OPEN
    en.value(0)
    mm, why = move(STROKE_MM + 1.0, False, OPEN_MM_S if arrived else SLOW_MM_S, lambda m: "home" if both_home() else None)
    if not both_home():
        if not open_slow("opening"):
            return False
    off()
    lost = (STROKE_MM - HOME_OFF_MM) - mm      # steps lost on the way in show up as a short way back
    if abs(lost) > 2.0:
        print("  note: HOME found after %.1f mm of opening, expected %.1f. Steps were lost (%.1f mm)." % (mm, STROKE_MM - HOME_OFF_MM, lost))
    if time.ticks_diff(time.ticks_ms(), t_on) > MOTOR_ON_MAX_MS:
        print("  note: motor was on for more than %d ms" % MOTOR_ON_MAX_MS)

    # VERIFY
    state = VERIFY
    time.sleep_ms(200)
    if not idle_ok():
        return False
    if gone_at is None:
        return fault("beam 1 still blocked at the end of the stroke. The motor stalled in the lift (steps lost) or the can did not roll over; it is back on the car or on the plates. Plates are HOME. The train must not move until someone has looked.", "CAN STUCK")
    if not arrived:
        return fault("the can left the car and beam 2 did not see it within %d ms. Plates are HOME. Look on the ramp and the wall plate. The train must not move until someone has looked." % T_CAN_RAMP_MS, "CAN LOST")
    if can_on_car():
        return fault("beam 1 is blocked again after the plates opened: something is over the car", "CAN STUCK")
    state = IDLE
    train_ok.value(1)
    print("deliver: can at the ramp end. Both plates HOME. TRAIN OK.")
    return True


def run(n=3):
    """recover(), then n cycles. Waits for the can to be put back on the car and the ramp cleared between cycles."""
    if not recover():
        return
    good = 0
    for i in range(n):
        print("cycle", i + 1, ": put the can on the car and clear the ramp")
        while can_at_ramp() or not can_on_car():
            time.sleep_ms(100)
        time.sleep_ms(3000)
        ok = deliver()
        good += ok
        print("cycle", i + 1, "OK" if ok else "FAILED: " + str(last_fault))
        if not ok:
            break
    off()
    print(good, "of", n, "cycles clean. State:", state)


# ---------------- bench helpers ----------------
def first_run():
    """First power-up, NO CAN, car away. Finds the direction at the low current: moves 3 mm the way FORWARD says is closing."""
    train_ok.value(0)
    if not both_home():
        print("push both plates open by hand until switches() shows both HOME made, then run first_run() again")
        return
    set_current(IRUN_APPROACH)
    en.value(0)
    move(3.0, True, SLOW_MM_S)
    if hr() or hw():
        print("a HOME switch is still made after 3 mm of closing. Either FORWARD is wrong (the plates pushed back on the HOME stops), or a plate is not following. Look, then swap FORWARD and try again.")
    else:
        print("direction is right: both HOME switches opened.")
    move(4.0, False, SLOW_MM_S, lambda m: "home" if both_home() else None)
    off()


def close_to(mm, irun=IRUN_APPROACH, mm_s=SLOW_MM_S):
    """From HOME, close by mm and hold. For the gauge, force, stall and power loss tests. open_slow("test") to go back."""
    global state
    if not both_home():
        print("refused: not HOME. recover() first")
        return False
    state = FAULT                              # no TRAIN OK until recover()
    train_ok.value(0)
    set_current(irun)
    en.value(0)
    done, why = move(min(mm, END_MAX_MM), True, mm_s)
    print("close_to: stopped at %.1f mm (%s). Motor is holding at IRUN %d. open_slow('test') or off(), then recover()." % (done, why, irun))
    return True


print("NOT RUN ON HARDWARE. Try: switches()  first_run()  recover()  deliver()  run(3)")
