# Grove 125KHz RFID reader: check both data wires at once
# ESP32-WROVER, MicroPython
#
# Yellow -> GPIO 26, white -> GPIO 25.
# Each wire needs its own 1k in series and 2k to GND if it carries 5 V.

from machine import ADC, Pin, UART
import time

YELLOW = 26
WHITE = 25
CHECK_SECONDS = 30

count = {YELLOW: 0, WHITE: 0}


def voltage(number):
    adc = ADC(Pin(number, Pin.IN), atten=ADC.ATTN_11DB)
    time.sleep_ms(50)
    return sum(adc.read_uv() for i in range(50)) // 50000


def pulse(number):
    def handler(pin):
        count[number] += 1
    return handler


uart = UART(2)
uart.deinit()       # Make sure neither pin is being driven.
print("Yellow (26):", voltage(YELLOW), "mV   White (25):", voltage(WHITE), "mV")

pins = []
for number in (YELLOW, WHITE):
    pin = Pin(number, Pin.IN, Pin.PULL_DOWN)
    time.sleep_ms(20)
    down = pin.value()
    pin = Pin(number, Pin.IN, Pin.PULL_UP)
    time.sleep_ms(20)
    up = pin.value()
    print("GPIO", number, "floating (not connected?)" if down != up else "held high" if up else "held low")
    pin = Pin(number, Pin.IN, None)
    pin.irq(pulse(number), Pin.IRQ_FALLING)
    pins.append(pin)

count[YELLOW] = count[WHITE] = 0
print("Move the tag on and off the coil for", CHECK_SECONDS, "seconds")
time.sleep(CHECK_SECONDS)
for pin in pins:
    pin.irq(None)
print("Yellow pulses:", count[YELLOW])
print("White pulses:", count[WHITE])
