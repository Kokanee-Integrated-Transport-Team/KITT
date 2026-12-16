# Elevator shaft follow light on the 5 m strip: only the blue LEDs beside the cart are lit, and only
# while it moves. Same colour, width, spacing and speed profile as main.py. Strip LED 0 = bottom.
# ESP32 dev board, data on GPIO14. Ctrl+C stops it and turns the LEDs off.

from machine import Pin
from neopixel import NeoPixel
import time

# ---------------- Settings (from main.py) ----------------
LED_PIN = 14
NUM_LEDS = 150                # 5 m at 30 LED/m
LED_SPACING_MM = 1000 / 30
FOLLOW_COLOR = (0, 0, 255)    # blue
FOLLOW_BRIGHTNESS = 1.0
FOLLOW_HALF_WIDTH_MM = 150    # lit this far above and below the cart middle (edges fade)
FOLLOW_ON_DOWN = True         # main.py default is False (up only); True shows it both ways

SPEED_FAST_MM_S = 150         # mid-shaft speed
SPEED_SLOW_MM_S = 25          # approach speed for the last part of each trip
SPEED_START_MM_S = 5
ACCEL_MM_S2 = 250
SLOW_ZONE_MM = 100

DEMO_SPEED = 1.0              # 1.0 = real speed (about 35 s per 5 m trip); 3.0 = three times faster
PAUSE_MS = 2000               # wait at the bottom and top (light off)

leds = NeoPixel(Pin(LED_PIN, Pin.OUT), NUM_LEDS)
N = NUM_LEDS
TRAVEL_MM = (N - 1) * LED_SPACING_MM


def draw(cart_mm):
    # Lights the LEDs within FOLLOW_HALF_WIDTH_MM of the cart, brightest at the cart middle
    leds.fill((0, 0, 0))
    if cart_mm is not None:
        first = max(0, int((cart_mm - FOLLOW_HALF_WIDTH_MM) / LED_SPACING_MM))
        last = min(N - 1, int((cart_mm + FOLLOW_HALF_WIDTH_MM) / LED_SPACING_MM) + 1)
        for k in range(first, last + 1):
            d = abs(k * LED_SPACING_MM - cart_mm)
            if d < FOLLOW_HALF_WIDTH_MM:
                b = FOLLOW_BRIGHTNESS * (1 - (d / FOLLOW_HALF_WIDTH_MM) ** 2)
                leds[k] = (int(FOLLOW_COLOR[0] * b), int(FOLLOW_COLOR[1] * b), int(FOLLOW_COLOR[2] * b))
    leds.write()


def trip(up, show):
    # Moves the cart the full strip length with the main.py speed profile
    pos, v = 0.0, SPEED_START_MM_S
    last = time.ticks_ms()
    while pos < TRAVEL_MM:
        now = time.ticks_ms()
        dt = time.ticks_diff(now, last) / 1000 * DEMO_SPEED
        last = now
        left = TRAVEL_MM - pos
        brake = (v * v - SPEED_SLOW_MM_S ** 2) / (2 * ACCEL_MM_S2)
        target = SPEED_SLOW_MM_S if left <= SLOW_ZONE_MM + max(0, brake) else SPEED_FAST_MM_S
        if v < target:
            v = min(target, v + ACCEL_MM_S2 * dt)
        else:
            v = max(target, v - ACCEL_MM_S2 * dt)
        pos = min(TRAVEL_MM, pos + v * dt)
        draw((pos if up else TRAVEL_MM - pos) if show else None)
        time.sleep_ms(10)
    draw(None)                # light off when the cart stops


print("Follow light:", N, "LEDs, GPIO", LED_PIN, "- trip", int(TRAVEL_MM), "mm")
try:
    while True:
        draw(None)
        time.sleep_ms(PAUSE_MS)
        print("Going up")
        trip(True, True)
        time.sleep_ms(PAUSE_MS)
        print("Going down")
        trip(False, FOLLOW_ON_DOWN)
finally:
    leds.fill((0, 0, 0))
    leds.write()
    print("LEDs off")
