# WS2812 strip test for an ESP32 dev board, data on GPIO14.
# Part 1 plays the elevator light sequence (same colours and timing as main.py).
# Part 2 shows the strip's full capacity: every LED, every colour, then full white.
# Copy to the board as main.py (or run it from Thonny). Ctrl+C stops it and turns the strip off.

from machine import Pin
from neopixel import NeoPixel
import time

# ---------------- Settings ----------------
LED_PIN = 14
NUM_LEDS = 30             # first metre only (30 LED/m); LEDs after this stay off
LED_LIMIT_MA = 400        # LED current cap; 400 for USB power (raise to about 80 % of a separate 5 V supply's rating)
LED_MA_PER_CHANNEL = 20   # approx. current of one colour channel at full brightness
LOOP = True               # False = run the sequence once

# Strip layout for the elevator demo (same order as the real chain)
NUM_LOGO_LEDS = 6
NUM_STATUS = 8
SHAFT_AT = NUM_LOGO_LEDS + NUM_STATUS
SHAFT_LEDS = max(NUM_LEDS - SHAFT_AT, 0)

BRIGHTNESS = 0.3              # status LEDs
LOGO_COLOR = (255, 160, 80)   # warm white
LOGO_BRIGHTNESS = 0.5
FOLLOW_COLOR = (0, 0, 255)
LED_SPACING_MM = 1000 / 30    # 30 LED/m
FOLLOW_HALF_WIDTH_MM = 150
SPEED_MM_S = 150

OFF = (0, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
WHITE = (255, 255, 255)
RED = (255, 0, 0)

leds = NeoPixel(Pin(LED_PIN, Pin.OUT), NUM_LEDS)


def scale(c, b):
    return (int(c[0] * b), int(c[1] * b), int(c[2] * b))


def show():
    # Dims the whole strip if the estimated current is over the cap, then writes it
    total = sum(sum(leds[i]) for i in range(NUM_LEDS)) * LED_MA_PER_CHANNEL / 255
    if total > LED_LIMIT_MA:
        f = LED_LIMIT_MA / total
        for i in range(NUM_LEDS):
            leds[i] = scale(leds[i], f)
    leds.write()
    return total


def frame(status, cart_mm=None):
    # One elevator frame: logo, status block, follow light beside the cart
    leds.fill(OFF)
    for i in range(NUM_LOGO_LEDS):
        leds[i] = scale(LOGO_COLOR, LOGO_BRIGHTNESS)
    for i in range(NUM_LOGO_LEDS, SHAFT_AT):
        leds[i] = scale(status, BRIGHTNESS)
    if cart_mm is not None:
        for k in range(SHAFT_LEDS):
            d = abs(k * LED_SPACING_MM - cart_mm)
            if d <= FOLLOW_HALF_WIDTH_MM:
                b = 1.0 - (d / FOLLOW_HALF_WIDTH_MM) ** 2      # fades at the edges
                leds[SHAFT_AT + k] = scale(FOLLOW_COLOR, b)
    show()


def hold(status, ms):
    frame(status)
    time.sleep_ms(ms)


def flashing(color, period_ms, ms):
    t0 = time.ticks_ms()
    while time.ticks_diff(time.ticks_ms(), t0) < ms:
        on = (time.ticks_diff(time.ticks_ms(), t0) // period_ms) % 2 == 0
        frame(color if on else OFF)
        time.sleep_ms(20)


def trip(up, follow):
    # Cart travels the length of the shaft strip; status flashes blue
    length = max(SHAFT_LEDS - 1, 1) * LED_SPACING_MM
    t0 = time.ticks_ms()
    while True:
        t = time.ticks_diff(time.ticks_ms(), t0)
        mm = SPEED_MM_S * t / 1000
        if mm > length:
            break
        pos = mm if up else length - mm
        on = (t // 300) % 2 == 0
        frame(BLUE if on else OFF, pos if follow else None)
        time.sleep_ms(20)


def elevator_demo():
    print("Elevator: off")
    hold(OFF, 2000)
    print("Elevator: ready, waiting for a beer (green)")
    hold(GREEN, 3000)
    print("Elevator: beer accepted (solid blue)")
    hold(BLUE, 1000)
    print("Elevator: going up, follow light on the shaft")
    trip(up=True, follow=True)
    print("Elevator: at the top, beer leaving (white)")
    hold(WHITE, 2000)
    print("Elevator: going down (no follow light)")
    trip(up=False, follow=False)
    print("Elevator: back at the bottom, ready (green)")
    hold(GREEN, 2000)
    print("Elevator: fault (flashing red until reset)")
    flashing(RED, 500, 4000)


def wheel(pos):
    pos &= 255
    if pos < 85:
        return (255 - pos * 3, pos * 3, 0)
    if pos < 170:
        pos -= 85
        return (0, 255 - pos * 3, pos * 3)
    pos -= 170
    return (pos * 3, 0, 255 - pos * 3)


def capacity_demo():
    print("Capacity: colour wipe, one LED at a time (checks every LED)")
    for c in (RED, GREEN, BLUE):
        leds.fill(OFF)
        for i in range(NUM_LEDS):
            leds[i] = c
            show()
            time.sleep_ms(15)
    print("Capacity: rainbow")
    for j in range(0, 256 * 2, 4):
        for i in range(NUM_LEDS):
            leds[i] = wheel(i * 256 // NUM_LEDS + j)
        show()
        time.sleep_ms(10)
    print("Capacity: full white ramp (capped at", LED_LIMIT_MA, "mA)")
    for level in range(0, 256, 5):
        leds.fill((level, level, level))
        ma = show()
    print("  asked for about", int(ma), "mA; cap applied" if ma > LED_LIMIT_MA else "")
    time.sleep_ms(3000)
    leds.fill(OFF)
    leds.write()
    time.sleep_ms(1000)


print("LED test:", NUM_LEDS, "LEDs on GPIO", LED_PIN, "- shaft section", SHAFT_LEDS, "LEDs")
try:
    while True:
        elevator_demo()
        capacity_demo()
        if not LOOP:
            break
finally:
    leds.fill(OFF)
    leds.write()
    print("Strip off")
