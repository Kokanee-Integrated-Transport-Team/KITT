# Grove 125KHz RFID reader test: ESP32-WROVER (MicroPython)
# Reader yellow (data out) -> 1k resistor -> GPIO 26, with 2k from GPIO 26 to GND.
# Reader red -> 5 V, black -> GND, white not connected. Reader jumper set to UART.

from machine import UART
import time

RX_PIN = 26
TX_PIN = 33     # Not wired. Set so the UART stays off GPIO 17, which the WROVER uses.


def decode(message):
    """Return (card number, checksum ok) from 12 hex characters, or None."""
    try:
        values = [int(message[i:i + 2], 16) for i in range(0, 12, 2)]
    except ValueError:
        return None
    if len(message) != 12:
        return None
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


def main():
    uart = UART(2, baudrate=9600, tx=TX_PIN, rx=RX_PIN)
    print("Hold a 125 kHz tag near the antenna. Ctrl+C to stop.")
    data = b""
    last = time.ticks_ms()
    while True:
        if uart.any():
            data += uart.read()
            last = time.ticks_ms()
        elif data and time.ticks_diff(time.ticks_ms(), last) > 50:
            for part in data.split(b"\x02"):      # Each message starts with 0x02.
                if part:
                    show(part)
            data = b""
        time.sleep_ms(5)


if __name__ == "__main__":
    main()
