# BOS-1 LED ring test at full brightness. No card reader needed. Saved on the board as main.py it starts at power-up.
# Wiring: ring DIN to GP6 through R1, ring 5V through D1, GND to GND. DOUT is not used.
# The ring needs the station's own 5 V supply. USB alone does not power it.
# Repeats: all red, all green, all blue (2 s each), then one white LED running round the ring, then off for 1 s.
# The small LED on the Zero (GP21) blinks in step, so you can see the program is running even if the ring is dark.
# One colour at a time on purpose: full white on every LED would draw about 1 A, the limit of diode D1.
from machine import Pin
from neopixel import NeoPixel
import time

RING_PIN = 6
RING_LEDS = 24          # the design has 16; 24 also covers a larger ring, extra data is harmless

ring = NeoPixel(Pin(RING_PIN, Pin.OUT), RING_LEDS)
small = NeoPixel(Pin(21, Pin.OUT), 1)


def show(ring_colour, small_colour):
    ring.fill(ring_colour)
    ring.write()
    small[0] = small_colour
    small.write()


print("BOS-1 LED ring test, full brightness")
try:
    while True:
        for name, c in (("RED", (255, 0, 0)), ("GREEN", (0, 255, 0)), ("BLUE", (0, 0, 255))):
            print("All", name)
            show(c, (0, 0, 60))
            time.sleep(2)
            show((0, 0, 0), (0, 0, 0))
            time.sleep_ms(300)
        print("One white LED running round")
        for i in range(RING_LEDS * 2):
            ring.fill((0, 0, 0))
            ring[i % RING_LEDS] = (255, 255, 255)
            ring.write()
            time.sleep_ms(80)
        show((0, 0, 0), (0, 0, 0))
        time.sleep(1)
finally:
    show((0, 0, 0), (0, 0, 0))
