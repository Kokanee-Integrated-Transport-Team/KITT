# Elevator motor test, breadboard (30-pin ESP32 DevKit, right-side pins, A4988)
# Up 12 in, then down 6 in / up 6 in forever, 1 s pause at each change. Stop button in Thonny ends it.
# Run from Thonny with Run (F5). Do not save it on the board as main.py.
# Wiring: STEP 23, DIR 22, ENABLE 21, A4988 VDD and MS1-MS3 to 3V3, RESET jumpered to SLEEP,
# 12 V to VMOT through a 2 A fuse, 470 uF across VMOT and GND, all grounds joined.
from machine import Pin
import time

STEP_PIN, DIR_PIN, EN_PIN = 23, 22, 21
TOP_LIMIT_PIN, BOTTOM_LIMIT_PIN = 19, 18

MICROSTEPS = 16              # MS1, MS2, MS3 all to 3V3
GEAR_RATIO = 2
STEPS_PER_MM = 200 * MICROSTEPS * GEAR_RATIO / (20 * 2)   # 20 tooth GT2 pulley -> 160 steps/mm

FIRST_UP_IN = 12
STROKE_IN = 6
SPEED_MM_S = 20              # slow (6 in takes about 8 s)
START_MM_S = 3
ACCEL_MM_S2 = 50
PAUSE_MS = 1000
CYCLES = 3                   # down/up cycles, then the test ends and the driver turns off
UP = 1                       # change to 0 if the cart goes the wrong way

USE_LIMITS = False           # no limit switches connected yet; True = stop if a limit switch trips
LIMIT_PRESSED_VALUE = 1      # NC switches: pin reads 1 when pressed

step = Pin(STEP_PIN, Pin.OUT, value=0)
direction = Pin(DIR_PIN, Pin.OUT, value=0)
enable = Pin(EN_PIN, Pin.OUT, value=1)          # 1 = driver off
top_limit = Pin(TOP_LIMIT_PIN, Pin.IN, Pin.PULL_UP)
bottom_limit = Pin(BOTTOM_LIMIT_PIN, Pin.IN, Pin.PULL_UP)


def limit_hit(up):
    if not USE_LIMITS:
        return False
    sw = top_limit if up else bottom_limit
    return sw.value() == LIMIT_PRESSED_VALUE


def move(up, inches):
    steps = int(inches * 25.4 * STEPS_PER_MM)
    direction.value(UP if up else 1 - UP)
    time.sleep_us(5)
    ramp = int((SPEED_MM_S ** 2 - START_MM_S ** 2) / (2 * ACCEL_MM_S2) * STEPS_PER_MM)
    ramp = min(ramp, steps // 2)
    print("up" if up else "down", inches, "in")
    t = time.ticks_us()
    for i in range(steps):
        if i % 50 == 0 and limit_hit(up):
            raise RuntimeError(("top" if up else "bottom") + " limit switch pressed (or not wired)")
        n = min(i, steps - 1 - i)
        v = (START_MM_S ** 2 + 2 * ACCEL_MM_S2 * n / STEPS_PER_MM) ** 0.5 if n < ramp else SPEED_MM_S
        step.value(1)
        time.sleep_us(3)
        step.value(0)
        t = time.ticks_add(t, int(1_000_000 / (v * STEPS_PER_MM)))
        while time.ticks_diff(t, time.ticks_us()) > 0:
            pass
    time.sleep_ms(PAUSE_MS)


print("Motor test. Limit switches", "on" if USE_LIMITS else "off")
enable.value(0)                                  # driver on: the shaft should now be stiff
time.sleep_ms(500)
try:
    move(True, FIRST_UP_IN)
    for cycle in range(CYCLES):
        move(False, STROKE_IN)
        move(True, STROKE_IN)
    print("Test finished")
except Exception as e:
    print("Stopped:", e)
finally:
    enable.value(1)                              # driver off, motor free
    print("Driver off")
