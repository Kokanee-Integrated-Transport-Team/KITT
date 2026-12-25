# Servo test: moves between 102 and 115 degrees and holds 2 seconds at each side.
# Board: Freenove ESP32-WROVER. Servo: signal to GPIO 27, red to 5 V, brown to GND.
# GPIO 34 does not work for a servo: on this ESP32 it is input only.
# Bench use only: there is no check for a train on the turnout.
from machine import Pin, PWM
import time

SERVO_PIN = 27
SIDE_A = 102        # degrees
SIDE_B = 115        # degrees
HOLD = 2            # seconds at each side

servo = PWM(Pin(SERVO_PIN), freq=50, duty_u16=0)


def move(degrees):
    pulse_us = 1500 + (degrees - 90) * 10     # 90 degrees = 1500 us, about 10 us per degree
    servo.duty_ns(pulse_us * 1000)
    print(degrees, "degrees")


try:
    while True:
        move(SIDE_A)
        time.sleep(HOLD)
        move(SIDE_B)
        time.sleep(HOLD)
finally:
    servo.duty_ns(0)    # release the servo when stopped
