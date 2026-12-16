# BOS-1 RFID test: PN532 over SPI on the ESP32-S3-Zero. No LED ring, no Pi needed.
# Run from Thonny with Run (F5). Do not save it on the board as main.py. Stop button ends it.
# Wiring: SCK GP1, MISO GP2, MOSI GP4, SS GP5, PN532 VCC to 5 V, GND to GND. PN532 switches set to SPI.
from machine import Pin, SPI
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


ss = Pin(SS, Pin.OUT, value=1)
reader, info, only_ff = None, None, True
for hz in SPEEDS:
    spi = SPI(1, baudrate=hz, polarity=0, phase=0, sck=Pin(SCK), mosi=Pin(MOSI), miso=Pin(MISO))
    rd = PN532(spi, ss)
    for attempt in range(3):
        try:
            info = rd.begin()
        except OSError:
            info = None
        if info:
            break
        time.sleep_ms(200)
    only_ff = only_ff and rd.only_ff
    print("SPI %d Hz:" % hz, info or "no answer")
    if info:
        reader = rd
        break
    spi.deinit()

if not reader:
    print("\nReader not responding.")
    if only_ff:
        print("MISO only ever read FF: the PN532 is not driving the line at all. Check:")
    else:
        print("MISO showed some data but no valid reply. Check:")
    print(" 1. PN532 switches: 1 OFF, 2 ON (SPI). Then unplug USB 5 s; soft reboot is not enough")
    print(" 2. PN532 power LED on (5 V at VCC, GND joined)")
    print(" 3. SCK-GP1, MISO-GP2, MOSI-GP4, SS-GP5 by the PN532 printed labels")
    print(" 4. No cold joints at the PN532 header or the Zero sockets")
    raise SystemExit

print("\nReader OK:", info)
print("Tap a card or tag. Each new tap prints its UID.\n")
last, last_t, count = None, 0, 0
while True:
    uid = reader.read_uid()
    now = time.ticks_ms()
    if uid:
        if uid != last or time.ticks_diff(now, last_t) > 2000:
            count += 1
            print("#%d  UID %s  (%d bytes)" % (count, ":".join("%02X" % b for b in uid), len(uid)))
        last, last_t = uid, now
    elif last and time.ticks_diff(now, last_t) > 2000:
        last = None
    time.sleep_ms(100)
