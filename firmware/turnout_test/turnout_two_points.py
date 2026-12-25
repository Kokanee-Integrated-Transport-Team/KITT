from machine import Pin, PWM
import time

POINT_1 = 90    # degrees
POINT_2 = 0    # degrees
DELAY = 1       # seconds

servo = PWM(Pin(27), freq=50, duty_u16=0)


def move(degrees):
    degrees = max(40, min(140, degrees))      # safety limits
    pulse_us = 1500 + (degrees - 90) * 10     # 90 degrees = 1500 us
    servo.duty_ns(int(pulse_us * 1000))
    print(degrees, "degrees")


try:
    while True:
        move(POINT_1)
        time.sleep(DELAY)
        move(POINT_2)
        time.sleep(DELAY)
finally:
    servo.duty_ns(0)    # release the servo when stopped
