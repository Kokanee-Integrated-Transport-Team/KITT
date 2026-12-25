# BOS-1 RFID test with tap sounds and a simulated light readout.
# Good card: Wookiee-style roar. Bad card: fart. Unknown card: three chirps.
# PN532 over SPI on the ESP32-S3-Zero. Run from Thonny with Run (F5); Stop ends it.
# Wiring: SCK GP1, MISO GP2, MOSI GP4, SS GP5, PN532 VCC to 5 V, GND to GND. PN532 switch: SPI.
# Buzzer: PASSIVE piezo + to GP6, - to GND. Set BUZZER = None if you have none.
from machine import Pin, SPI, PWM
import time
import math
import random

SCK, MISO, MOSI, SS = 1, 2, 4, 5
SPEEDS = (1000000, 400000, 100000)

# ---- Settings you can change -------------------------------------------
BUZZER = 6              # GPIO for a piezo buzzer, or None
BEEP_HZ = 2700          # tone for a passive piezo
BEEP_MS = 80

# Tags you know, written exactly as this script prints them.
# "good" = accepted, "bad" = refused. Any tag not listed is reported as unknown.
KNOWN = {
    "65:D9:57:5E": ("Good tag", "good"),
    "A9:0A:D0:E6": ("Bad tag", "bad"),
}
FLASH_MS = 1500         # how long the "tag" light effect lasts before going back to idle
# -------------------------------------------------------------------------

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
        return bytes(REV[b] for b in buf)

    def _ready(self):
        self.ss.value(0)
        time.sleep_ms(1)
        self.spi.write(bytes([REV[0x02]]))
        raw = self.spi.read(1, 0)[0]
        self.ss.value(1)
        return REV[raw] == 0x01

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
        if (n + lcs) & 0xFF or n < 2 or i + 5 + n > len(r):
            return None
        body = r[i + 4:i + 4 + n]
        if (sum(body) + r[i + 4 + n]) & 0xFF or body[0] != 0xD5 or body[1] != cmd + 1:
            return None
        return body[2:]

    def begin(self):
        self.ss.value(0)
        time.sleep_ms(2)
        self.spi.write(b"\x00")
        self.ss.value(1)
        time.sleep_ms(10)
        fw = self.command(0x02, resp_len=4)
        if not fw or len(fw) < 4:
            return None
        if self.command(0x14, b"\x01\x14\x01") is None:
            return None
        if self.command(0x32, b"\x05\xff\x01\x02") is None:
            return None
        return "PN5%02X firmware %d.%d" % (fw[0], fw[1], fw[2])

    def read_uid(self):
        r = self.command(0x4A, b"\x01\x00", resp_len=48, timeout_ms=200)
        if not r or r[0] != 1 or len(r) < 6:
            return None
        n = r[5]
        uid = r[6:6 + n]
        self.command(0x52, b"\x00")
        return uid if len(uid) == n else None


# ---- Sounds ---------------------------------------------------------------
# Needs a PASSIVE piezo (one that can play different pitches). An active buzzer only
# makes one fixed tone, so the roar and the fart would both sound like plain beeps.
buzzer = PWM(Pin(BUZZER), freq=BEEP_HZ, duty_u16=0) if BUZZER is not None else None


def _noise(amount):
    return (random.getrandbits(8) / 127.5 - 1) * amount          # -amount .. +amount


def _tone(hz, duty=32768):
    if buzzer:
        buzzer.freq(max(40, int(hz)))
        buzzer.duty_u16(duty)


def _quiet(ms=0):
    if buzzer:
        buzzer.duty_u16(0)
    if ms:
        time.sleep_ms(ms)


def sweep(f0, f1, ms, wobble=0, wobble_hz=20, rough=0, duty=32768, duty_rough=0):
    # Slide the pitch from f0 to f1, with an optional wobble (vibrato) and roughness.
    steps = max(1, ms // 5)
    for s in range(steps):
        f = f0 + (f1 - f0) * s / steps
        f += wobble * math.sin(2 * math.pi * wobble_hz * s * 5 / 1000)
        f += _noise(rough)
        d = int(duty + _noise(duty_rough))
        _tone(f, max(2000, min(60000, d)))
        time.sleep_ms(5)


def beep(times=1, ms=BEEP_MS, hz=BEEP_HZ):
    for k in range(times):
        _tone(hz)
        time.sleep_ms(ms)
        _quiet()
        if k < times - 1:
            time.sleep_ms(80)


def wookiee_roar():
    # Good card: a warbling growl that rises, holds, then falls, plus a short grunt.
    sweep(260, 470, 260, wobble=35, wobble_hz=28, rough=15)
    sweep(470, 540, 320, wobble=45, wobble_hz=30, rough=20)
    sweep(540, 320, 380, wobble=40, wobble_hz=26, rough=25)
    _quiet(70)
    sweep(400, 290, 220, wobble=30, wobble_hz=24, rough=20)
    _quiet()


def fart():
    # Bad card: a low, rough, sputtering slide downwards, then two little "pfft"s.
    sweep(140, 65, 750, wobble=18, wobble_hz=14, rough=28, duty=30000, duty_rough=18000)
    _quiet(90)
    for f in (95, 80):
        sweep(f, f - 20, 70, rough=20, duty=26000, duty_rough=15000)
        _quiet(70)
    _quiet()


# ---- Simulated lights: prints what the ring would do -----------------------
light_state = None


def lights(state, detail=""):
    global light_state
    if state != light_state:
        light_state = state
        print("   [LIGHTS] %-8s %s" % (state, detail))


# ---- Start the reader ------------------------------------------------------
ss = Pin(SS, Pin.OUT, value=1)
reader, info = None, None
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
    if info:
        reader = rd
        break
    spi.deinit()

if not reader:
    print("Reader not responding. Check the SPI switch, power and wiring.")
    raise SystemExit

print("Reader OK:", info)
print("Buzzer:", "GP%d" % BUZZER if BUZZER is not None else "none")
for k, (n, kind) in KNOWN.items():
    print("Tag %s = %s (%s)" % (k, n, kind))
print("Tap a card or tag.\n")
beep(2)                                             # startup chirp
lights("IDLE", "dim white, slow breathing")

last, last_t, flash_until, count = None, 0, 0, 0
while True:
    try:
        uid = reader.read_uid()
    except Exception:
        uid = None
    now = time.ticks_ms()

    if uid:
        if uid != last or time.ticks_diff(now, last_t) > 2000:
            count += 1
            key = ":".join("%02X" % b for b in uid)
            light_state = None                           # always show the readout for a new tap
            name, kind = KNOWN.get(key, ("unknown tag", "unknown"))
            if kind == "good":
                print("#%d  UID %s  GOOD: %s" % (count, key, name))
                lights("GOOD", "flash green x2, then hold green")
                wookiee_roar()
            elif kind == "bad":
                print("#%d  UID %s  BAD: %s" % (count, key, name))
                lights("BAD", "flash red x3")
                fart()
            else:
                print("#%d  UID %s  (%d bytes)  UNKNOWN" % (count, key, len(uid)))
                lights("UNKNOWN", "pulse amber x2")
                beep(3, ms=50)                           # three quick chirps
            flash_until = time.ticks_add(now, FLASH_MS)
        last, last_t = uid, now
    else:
        if last and time.ticks_diff(now, last_t) > 2000:
            last = None
        if light_state != "IDLE" and time.ticks_diff(now, flash_until) > 0:
            lights("IDLE", "dim white, slow breathing")
    time.sleep_ms(100)
