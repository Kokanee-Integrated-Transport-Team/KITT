# Elevator limit loop: up to TOP switch, hold 2 s, down to BOTTOM switch, hold 2 s, 2 times.
# Breadboard ESP32 DevKit + A4988. Run from Thonny. Do not save as main.py. Stop button ends it.
# Limit switches (NC): COM to GND, NC to D19 (top) and D18 (bottom).
from machine import Pin
import time

STEP_PIN, DIR_PIN, EN_PIN = 23, 22, 21
TOP_LIMIT_PIN, BOTTOM_LIMIT_PIN = 19, 18

STEPS_PER_MM = 160        # 200 steps x 16 microsteps x 2 gear / 40 mm per pulley turn
SPEED_MM_S = 10           # cruising speed
START_MM_S = 1            # soft start speed
RAMP_S = 0.8              # seconds to reach cruising speed
HOLD_TOP_MS = 2000        # time to stay at the top
HOLD_BOTTOM_MS = 2000     # time to stay at the bottom
HOLD_MS = 1000            # pause after enabling the driver, before moving
CYCLES = 2                # number of up/down loops
MAX_TRAVEL_MM = 500       # safety: stop if a switch is not reached within this distance
UP = 1                    # 1 = up on this setup

LIMIT_PRESSED_VALUE = 1   # NC switch to GND: reads 1 when pressed (or wire broken)
CHECK_EVERY = 20          # check the switch every 20 steps (about 12 ms at 10 mm/s)

step = Pin(STEP_PIN, Pin.OUT, value=0)
direction = Pin(DIR_PIN, Pin.OUT, value=0)
enable = Pin(EN_PIN, Pin.OUT, value=1)       # 1 = driver off
top_limit = Pin(TOP_LIMIT_PIN, Pin.IN, Pin.PULL_UP)
bottom_limit = Pin(BOTTOM_LIMIT_PIN, Pin.IN, Pin.PULL_UP)


def pressed(sw):
    # pressed only if two reads 1 ms apart agree (ignores a single glitch)
    if sw.value() != LIMIT_PRESSED_VALUE:
        return False
    time.sleep_ms(1)
    return sw.value() == LIMIT_PRESSED_VALUE


def move_to_limit(up):
    sw = top_limit if up else bottom_limit
    name = "TOP" if up else "BOTTOM"
    if pressed(sw):
        print("  Already at %s" % name)
        return True
    direction.value(UP if up else 1 - UP)
    time.sleep_us(5)
    print("  Moving %s to the %s switch..." % ("UP" if up else "DOWN", name))
    max_steps = int(MAX_TRAVEL_MM * STEPS_PER_MM)
    t0 = time.ticks_us()
    t = t0
    steps = 0
    while steps < max_steps:
        if steps % CHECK_EVERY == 0 and pressed(sw):
            print("    %s switch hit after %.1f mm, %.1f s" %
                  (name, steps / STEPS_PER_MM, time.ticks_diff(time.ticks_us(), t0) / 1_000_000))
            return True
        elapsed = time.ticks_diff(t, t0) / 1_000_000
        v = min(SPEED_MM_S, START_MM_S + (SPEED_MM_S - START_MM_S) * elapsed / RAMP_S)
        step.value(1)
        time.sleep_us(3)
        step.value(0)
        steps += 1
        t = time.ticks_add(t, int(1_000_000 / (v * STEPS_PER_MM)))
        while time.ticks_diff(t, time.ticks_us()) > 0:
            pass
    print("    SAFETY STOP: %s switch not reached within %d mm" % (name, MAX_TRAVEL_MM))
    return False


top_now, bottom_now = pressed(top_limit), pressed(bottom_limit)
print("Switches now: TOP", "PRESSED" if top_now else "open",
      "  BOTTOM", "PRESSED" if bottom_now else "open")
if top_now and bottom_now:
    print("Both switches read pressed: check wiring (an unplugged NC switch reads pressed). Not running.")
    raise SystemExit

print("Driver ON, holding for %d ms..." % HOLD_MS)
enable.value(0)                              # driver on: motor locks in place
time.sleep_ms(HOLD_MS)
try:
    for cycle in range(1, CYCLES + 1):
        print("Cycle %d of %d" % (cycle, CYCLES))
        if not move_to_limit(True):
            break
        print("  At TOP, waiting %d ms" % HOLD_TOP_MS)
        time.sleep_ms(HOLD_TOP_MS)
        if not move_to_limit(False):
            break
        if cycle < CYCLES:
            print("  At BOTTOM, waiting %d ms" % HOLD_BOTTOM_MS)
            time.sleep_ms(HOLD_BOTTOM_MS)
    else:
        print("Done: %d loops, stopped at BOTTOM" % CYCLES)
except KeyboardInterrupt:
    print("Stopped by user")
finally:
    enable.value(1)                          # driver off
    print("Driver off")