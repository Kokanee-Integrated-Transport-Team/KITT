# BOS-1 standalone RFID and LED ring test: works without a computer. Saved on the board as main.py so it starts at power-up.
# Wiring: PN532 SCK GP1, MISO GP2, MOSI GP4, SS GP5, VCC to 5 V, GND to GND, switches set to SPI.
#         LED ring DIN to GP6 through resistor R1, ring 5V through diode D1, GND to GND. Ring DOUT is not used.
# The reader and the ring need the station's own 5 V supply. USB alone does not power them.
# Ring: start-up = fills red, then green, then blue; dim blue breathing = ready;
#       card tapped = circles for 3 s, green = good card, red = bad card,
#       then fills, flashes (once = good, three times = bad), holds for 2 s and fades out;
#       red blinking = reader not answering (keeps retrying).
# Choose the bad card: hold it on the reader, turn the power on, keep holding until the ring fills amber and blinks red.
#       It is remembered in bad_card.txt. Doing it again with another card replaces it.
# Small LED on the Zero (GP21): dim blue = ready, white = card read, fast blinking blue = reader not answering.
# To stop it from Thonny: press Stop. To remove it: delete main.py from the board.
from machine import Pin, SPI
from neopixel import NeoPixel
import math
import time

SCK, MISO, MOSI, SS = 1, 2, 4, 5
SPEEDS = (1000000, 400000, 100000)      # tries slower SPI clocks if the reader does not answer

# The PN532 sends SPI bytes least significant bit first; reverse them in software.
REV = bytearray(256)
for i in range(256):
    r = 0
    for b in range(8):
        r = (r << 1) | ((i >> b) & 1)
    REV[i] = r
ACK = b"\x00\xff\x00\xff"


class PN532:
    def __init__(self, spi, ss):
        self.spi, self.ss = spi, ss
        self.only_ff = True             # stays True if MISO never shows anything but FF
        ss.value(1)

    def _write(self, data):
        self.ss.value(0)
        time.sleep_ms(1)
        self.spi.write(bytes(REV[b] for b in data))
        self.ss.value(1)

    def _read(self, n):
        self.ss.value(0)
        time.sleep_ms(1)
        self.spi.write(bytes([REV[0x03]]))
        buf = self.spi.read(n, 0)
        self.ss.value(1)
        if any(b != 0xFF for b in buf):
            self.only_ff = False
        return bytes(REV[b] for b in buf)

    def _ready(self):
        self.ss.value(0)
        time.sleep_ms(1)
        self.spi.write(bytes([REV[0x02]]))
        raw = self.spi.read(1, 0)[0]
        self.ss.value(1)
        if raw != 0xFF:
            self.only_ff = False
        return REV[raw] == 0x01         # valid status is only 00 (busy) or 01 (ready)

    def _wait(self, ms):
        t0 = time.ticks_ms()
        while not self._ready():
            if time.ticks_diff(time.ticks_ms(), t0) > ms:
                return False
            time.sleep_ms(2)
        return True

    def command(self, cmd, params=b"", resp_len=8, timeout_ms=100):
        data = bytes([0xD4, cmd]) + params
        n = len(data)
        self._write(bytes([0x01, 0x00, 0x00, 0xFF, n, (0x100 - n) & 0xFF]) + data +
                    bytes([(0x100 - sum(data)) & 0xFF, 0x00]))
        if not self._wait(timeout_ms) or ACK not in self._read(6):
            return None
        if not self._wait(timeout_ms):
            return None
        r = self._read(resp_len + 8)
        i = 0
        while i < len(r) - 1 and not (r[i] == 0x00 and r[i + 1] == 0xFF):
            i += 1
        if i >= len(r) - 3:
            return None
        n, lcs = r[i + 2], r[i + 3]
        if (n + lcs) & 0xFF or i + 5 + n > len(r):
            return None
        body = r[i + 4:i + 4 + n]
        if (sum(body) + r[i + 4 + n]) & 0xFF or body[0] != 0xD5 or body[1] != cmd + 1:
            return None
        return body[2:]

    def begin(self):
        self.ss.value(0)
        time.sleep_ms(2)
        self.spi.write(b"\x00")                        # wake up
        self.ss.value(1)
        time.sleep_ms(10)
        fw = self.command(0x02, resp_len=4)            # GetFirmwareVersion
        if not fw or len(fw) < 4:
            return None
        if self.command(0x14, b"\x01\x14\x01") is None:            # SAMConfiguration, normal mode
            return None
        if self.command(0x32, b"\x05\xff\x01\x02") is None:        # passive search retries
            return None
        return "PN5%02X firmware %d.%d" % (fw[0], fw[1], fw[2])

    def read_uid(self):
        r = self.command(0x4A, b"\x01\x00", resp_len=20, timeout_ms=200)   # InListPassiveTarget, type A
        if not r or r[0] != 1 or len(r) < 6:
            return None
        n = r[5]
        uid = r[6:6 + n]
        self.command(0x52, b"\x00")                    # InRelease
        return uid if len(uid) == n else None


RING_PIN, RING_LEDS = 6, 24
BLUE, GREEN, RED, OFF = (0, 40, 200), (0, 200, 30), (200, 0, 0), (0, 0, 0)   # about 0.45 A at most for 24 LEDs
AMBER = (200, 80, 0)
READY_BLUE = (0, 10, 50)      # breathing brightness at its peak; lower the numbers to dim it
SPIN_MS = 3000                # how long the ring circles after a tap
HOLD_MS = 2000                # how long the full ring holds green or red afterwards
BAD_CARD = "7E:D0:57:5E"      # the bad card, unless another one was chosen at power-up
BAD_FILE = "bad_card.txt"
Z_BLUE, Z_WHITE = (0, 0, 25), (40, 40, 40)

ring = NeoPixel(Pin(RING_PIN, Pin.OUT), RING_LEDS)
small = NeoPixel(Pin(21, Pin.OUT), 1)


def ring_all(c, b=1.0):
    ring.fill(tuple(int(v * b) for v in c))
    ring.write()


def ring_fill(c, step_ms):
    for i in range(RING_LEDS):
        ring[i] = c
        ring.write()
        time.sleep_ms(step_ms)


def ring_spin(c, ms):
    t0 = time.ticks_ms()
    while time.ticks_diff(time.ticks_ms(), t0) < ms:
        head = time.ticks_diff(time.ticks_ms(), t0) // 40
        ring.fill(OFF)
        for k in range(8):                      # bright head with a fading tail
            f = (1 - k / 8) ** 2
            ring[(head - k) % RING_LEDS] = tuple(int(v * f) for v in c)
        ring.write()
        time.sleep_ms(10)


def ring_result(c, flashes):
    ring_fill(c, 15)                            # the circle closes up into a full ring
    for i in range(flashes):
        ring_all(OFF)
        time.sleep_ms(90)
        ring_all(c)
        time.sleep_ms(140)
    time.sleep_ms(HOLD_MS)
    for i in range(40, -1, -1):                 # smooth fade to off
        ring_all(c, (i / 40) ** 2)
        time.sleep_ms(20)


def uid_text(uid):
    return ":".join("%02X" % b for b in uid)


def load_bad():
    try:
        with open(BAD_FILE) as f:
            return f.read().strip()
    except OSError:
        return BAD_CARD


def learn_bad():
    # A card held on the reader at power-up becomes the bad card. Returns it, or None if no card is held.
    first = None
    for i in range(RING_LEDS):
        uid = None
        for attempt in range(3):
            uid = reader.read_uid()
            if uid:
                break
        if not uid or (first and uid != first):
            return None
        first = uid
        ring[i] = AMBER
        ring.write()
        time.sleep_ms(60)
    with open(BAD_FILE, "w") as f:
        f.write(uid_text(first))
    for i in range(3):
        ring_all(RED)
        time.sleep_ms(400)
        ring_all(OFF)
        time.sleep_ms(250)
    return first


def small_led(c):
    small[0] = c
    small.write()


def find_reader():
    for hz in SPEEDS:
        spi = SPI(1, baudrate=hz, polarity=0, phase=0, sck=Pin(SCK), mosi=Pin(MOSI), miso=Pin(MISO))
        rd = PN532(spi, ss)
        for attempt in range(2):
            try:
                info = rd.begin()
            except OSError:
                info = None
            if info:
                print("Reader OK:", info, "at %d Hz" % hz)
                return rd
        spi.deinit()
    return None


ss = Pin(SS, Pin.OUT, value=1)
print("BOS-1 standalone RFID and LED ring test")
reader, last, last_t, count, checked, polled = None, None, 0, 0, 0, 0
bad, learn = load_bad(), True
print("Bad card:", bad or "not chosen yet")
try:
    for name, c in (("red", RED), ("green", GREEN), ("blue", BLUE)):
        print("Ring test:", name)
        ring_fill(c, 35)
        time.sleep_ms(300)
    while True:
        if reader is None:
            print("Looking for the reader...")
            reader = find_reader()
            if reader is None:
                for i in range(8):
                    on = i % 2 == 0
                    ring_all(RED if on else OFF)
                    small_led(Z_BLUE if on else OFF)
                    time.sleep_ms(120)
                continue
            small_led(Z_BLUE)
            if learn:                                          # only once, at power-up
                learn = False
                ring_all(OFF)
                held = reader.read_uid() and learn_bad()
                if held:
                    bad = uid_text(held)
                    print("Saved as the bad card:", bad)
                    last, last_t = held, time.ticks_ms()
            checked = time.ticks_ms()

        now = time.ticks_ms()
        wave = (1 - math.cos(2 * math.pi * (now % 3000) / 3000)) / 2
        ring_all(READY_BLUE, 0.15 + 0.85 * wave)

        if time.ticks_diff(now, polled) >= 150:
            polled = now
            uid = reader.read_uid()
            now = time.ticks_ms()
            if uid:
                if uid != last or time.ticks_diff(now, last_t) > 2000:
                    count += 1
                    is_bad = uid_text(uid) == bad
                    print("#%d  UID %s  %s" % (count, uid_text(uid), "BAD" if is_bad else "good"))
                    small_led(Z_WHITE)
                    ring_spin(RED if is_bad else GREEN, SPIN_MS)
                    ring_result(RED if is_bad else GREEN, 3 if is_bad else 1)
                    small_led(Z_BLUE)
                    now = time.ticks_ms()
                last, last_t, checked = uid, now, now
            else:
                if last and time.ticks_diff(now, last_t) > 2000:
                    last = None
                if time.ticks_diff(now, checked) > 3000:       # is the reader still there?
                    checked = now
                    if reader.command(0x02, resp_len=4) is None:
                        print("Reader stopped answering")
                        reader = None
        time.sleep_ms(20)
finally:
    ring_all(OFF)
    small_led(OFF)
