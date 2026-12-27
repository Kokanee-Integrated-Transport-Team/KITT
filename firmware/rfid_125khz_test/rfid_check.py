# Grove 125KHz RFID reader: signal check + tag reader
# ESP32-WROVER, MicroPython
#
# Reader red    -> 5 V
# Reader black  -> GND (shared with ESP32 GND)
# Reader yellow -> 1k resistor -> GPIO 26, with 2k from GPIO 26 to GND
# Reader white  -> not used (may stay on GPIO 25 through its own 1k and 2k)
# Reader jumper -> UART

from machine import Pin, UART, time_pulse_us
import time

RX_PIN = 26
TX_PIN = 33          # Not wired. Keeps the UART off GPIO 17.
CHECK_SECONDS = 30   # Set to 0 to skip the signal check.


def signal_check():
    pin = Pin(RX_PIN, Pin.IN)
    print("SIGNAL CHECK: move the tag on and off the coil for", CHECK_SECONDS, "seconds")
    count = 0
    longest = 0
    widths = []
    end = time.ticks_add(time.ticks_ms(), CHECK_SECONDS * 1000)
    while time.ticks_diff(end, time.ticks_ms()) > 0:
        width = time_pulse_us(pin, 0, 200000)
        if width > 0:
            count += 1
            longest = max(longest, width)
            if len(widths) < 40:
                widths.append(width)

    print("Pulses:", count)
    print("Widths:", widths)
    if count == 0 and pin.value() == 0:
        print("RESULT: the data wire is stuck low. Check the 5 V power and yellow wire.")
    elif count == 0:
        print("RESULT: no signal. Check the antenna plug and the tag type.")
    elif longest < 90:
        print("RESULT: probably Wiegand mode. Move the jumper, then power off and on.")
    else:
        print("RESULT: the reader is sending data.")
    print()


def decode(message):
    """Return (card number, checksum ok) from 12 hex characters, or None."""
    if len(message) != 12:
        return None
    values = [int(message[i:i + 2], 16) for i in range(0, 12, 2)]
    check = 0
    for value in values[:5]:
        check ^= value
    card = 0
    for value in values[1:5]:
        card = card * 256 + value
    return card, check == values[5]


def show(raw):
    text = "".join(chr(b) for b in raw if 48 <= b <= 57 or 65 <= b <= 70)
    result = decode(text)
    if result is None:
        print("Unknown data:", raw)
    elif result[1]:
        print("Card: %010d   (raw %s)" % (result[0], text))
    else:
        print("Bad read, try again   (raw %s)" % text)


def read_tags():
    uart = UART(2, baudrate=9600, tx=TX_PIN, rx=RX_PIN)
    print("READING TAGS: hold a tag near the coil. Ctrl+C to stop.")
    data = b""
    last = time.ticks_ms()
    while True:
        if uart.any():
            data += uart.read()
            last = time.ticks_ms()
        elif data and time.ticks_diff(time.ticks_ms(), last) > 50:
            for part in data.split(b"\x02"):
                if part:
                    show(part)
            data = b""
        time.sleep_ms(5)


if CHECK_SECONDS:
    signal_check()
read_tags()
