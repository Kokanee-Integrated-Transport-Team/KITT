# BOS-1 wiring check: switches SCK, MOSI and SS high and low every 2 s.
# Meter black probe on PN532 GND, red probe on each PN532 pin: expect about 3.3 V / 0 V in step.
from machine import Pin
import time
pins = {"SCK GP1": 1, "MOSI GP4": 4, "SS GP5": 5}
outs = {k: Pin(n, Pin.OUT, value=0) for k, n in pins.items()}
while True:
    for name, p in outs.items():
        p.value(1)
        print(name, "HIGH: measure ~3.3 V at the PN532", name.split()[0], "pin")
        time.sleep(2)
        p.value(0)
        print(name, "LOW: measure ~0 V")
        time.sleep(2)
