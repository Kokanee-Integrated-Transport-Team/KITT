# BOS-1 Beer Order Station (MicroPython for the Waveshare ESP32-S3-Zero)
#
# A card tapped on the window is read by the PN532 and sent to the Raspberry Pi as an order request.
# The Pi decides; the station only shows the answer on the 16-LED ring. Message list: BOS1_PROTOCOL.md.
#
# Wiring (prototype board, see order_station\perfboard):
#   PN532 (switches set to SPI): SCK GP1, MISO GP2, MOSI GP4, SS GP5, VCC 5 V, GND
#   LED ring DIN: GP6 through the 330 ohm resistor (R1); ring 5 V through D1
#   Pi link, 3-wire serial cable to a 3.3 V USB-to-serial adapter on the Pi:
#     station TX GP7 -> adapter RX,  station RX GP8 <- adapter TX,  GND -> adapter GND
#   Power: the station's own 5 V outlet on the 5V IN leads
#
# Ring: blue breathing = ready, blue spin = card read, waiting for the Pi,
#   green fill then green chase = order accepted (until the Pi sends DONE),
#   amber spin = order queued, two red flashes = refused, slow dim red pulse = no link to the Pi,
#   steady dim red = reader fault.
#
# Save this file on the Zero as main.py so it runs at power-up.

from machine import Pin, SPI, UART
from neopixel import NeoPixel
import math
import time

# ---------------- Settings ----------------
PN532_SCK, PN532_MISO, PN532_MOSI, PN532_SS = 1, 2, 4, 5
PN532_SPI_HZ = 1000000        # PN532 allows up to 5 MHz
LED_PIN = 6
PI_TX_PIN, PI_RX_PIN = 7, 8   # UART1
PI_BAUD = 9600                # low speed for a reliable 5 m run; the Pi side must match

RING_LEDS = 16
BRIGHTNESS = 0.6              # overall, 0.0 to 1.0
LED_LIMIT_MA = 300            # LED current cap (outlet supplies the ring)
LED_MA_PER_CHANNEL = 20       # approx. current of one colour channel at full brightness
IDLE_BREATHE = True           # False = steady dim blue when ready

BLUE = (0, 60, 255)
GREEN = (0, 255, 40)
RED = (255, 0, 0)
AMBER = (255, 110, 0)
OFF = (0, 0, 0)

HEARTBEAT_MS = 1000           # "HB" to the Pi this often
PI_TIMEOUT_MS = 3500          # no line from the Pi for this long = offline
REPLY_TIMEOUT_MS = 4000       # no answer to a TAP in this time = shown as refused
ACCEPT_MAX_MS = 120000        # green chase stops after this if DONE never comes
QUEUED_MAX_MS = 300000        # amber spin stops after this if nothing more comes
POLL_MS = 150                 # card check interval
SAME_CARD_MS = 1500           # the same card must be away this long before it counts again
READER_RETRY_MS = 5000        # retry a reader that did not answer

# ---------------- PN532 over SPI ----------------
# The PN532 sends and receives SPI bytes least significant bit first. The bytes are reversed in
# software so the standard (MSB first) SPI driver can be used.
REV = bytearray(256)
for _i in range(256):
    _r = 0
    for _b in range(8):
        _r = (_r << 1) | ((_i >> _b) & 1)
    REV[_i] = _r

ACK_MARK = b"\x00\xff\x00\xff"


class PN532:
    def __init__(self, spi, ss):
        self.spi = spi
        self.ss = ss
        self.ss.value(1)

    def _write(self, data):
        self.ss.value(0)
        time.sleep_us(100)
        self.spi.write(bytes(REV[b] for b in data))
        self.ss.value(1)

    def _read(self, n):
        self.ss.value(0)
        time.sleep_us(100)
        self.spi.write(bytes([REV[0x03]]))         # data read
        buf = self.spi.read(n, 0)
        self.ss.value(1)
        return bytes(REV[b] for b in buf)

    def _ready(self):
        self.ss.value(0)
        time.sleep_us(100)
        self.spi.write(bytes([REV[0x02]]))         # status read
        s = REV[self.spi.read(1, 0)[0]]
        self.ss.value(1)
        return s & 1

    def _wait_ready(self, timeout_ms):
        t0 = time.ticks_ms()
        while not self._ready():
            if time.ticks_diff(time.ticks_ms(), t0) > timeout_ms:
                return False
            time.sleep_ms(2)
        return True

    def command(self, cmd, params=b"", resp_len=8, timeout_ms=100):
        # Sends one command; returns the response data after the command code, or None
        data = bytes([0xD4, cmd]) + params
        n = len(data)
        frame = bytes([0x01, 0x00, 0x00, 0xFF, n, (0x100 - n) & 0xFF]) + data + \
            bytes([(0x100 - sum(data)) & 0xFF, 0x00])
        self._write(frame)                         # first byte 0x01 = data write
        if not self._wait_ready(timeout_ms):
            return None
        if ACK_MARK not in self._read(6):
            return None
        if not self._wait_ready(timeout_ms):
            return None
        r = self._read(resp_len + 8)
        i = 0
        while i < len(r) - 1 and not (r[i] == 0x00 and r[i + 1] == 0xFF):
            i += 1
        if i >= len(r) - 3:
            return None
        n, lcs = r[i + 2], r[i + 3]
        if (n + lcs) & 0xFF or i + 4 + n + 1 > len(r):
            return None
        body = r[i + 4:i + 4 + n]
        if (sum(body) + r[i + 4 + n]) & 0xFF:
            return None
        if body[0] != 0xD5 or body[1] != cmd + 1:
            return None
        return body[2:]

    def begin(self):
        # Wakes the reader and sets it up; returns the firmware version text, or None
        self.ss.value(0)
        time.sleep_ms(2)
        self.spi.write(b"\x00")
        self.ss.value(1)
        time.sleep_ms(10)
        fw = self.command(0x02, resp_len=4)                          # GetFirmwareVersion
        if not fw or len(fw) < 4:
            return None
        if self.command(0x14, b"\x01\x14\x01") is None:              # SAMConfiguration: normal mode
            return None
        if self.command(0x32, b"\x05\xff\x01\x02") is None:          # retry passive search twice, then give up
            return None
        return "PN5%02X %d.%d" % (fw[0], fw[1], fw[2])

    def read_uid(self):
        # Returns the UID of a card on the reader as bytes, or None
        r = self.command(0x4A, b"\x01\x00", resp_len=20, timeout_ms=200)   # InListPassiveTarget, 106 kbps type A
        if not r or r[0] != 1 or len(r) < 6:
            return None
        n = r[5]
        uid = r[6:6 + n]
        self.command(0x52, b"\x00")                                  # InRelease
        return uid if len(uid) == n else None


# ---------------- Hardware ----------------
ss = Pin(PN532_SS, Pin.OUT, value=1)
spi = SPI(1, baudrate=PN532_SPI_HZ, polarity=0, phase=0,
          sck=Pin(PN532_SCK), mosi=Pin(PN532_MOSI), miso=Pin(PN532_MISO))
reader = PN532(spi, ss)
leds = NeoPixel(Pin(LED_PIN, Pin.OUT), RING_LEDS)
pi = UART(1, baudrate=PI_BAUD, tx=PI_TX_PIN, rx=PI_RX_PIN)

# ---------------- Ring ----------------
frame = [OFF] * RING_LEDS


def scale(c, b):
    b *= BRIGHTNESS
    return (int(c[0] * b), int(c[1] * b), int(c[2] * b))


def show():
    total = sum(sum(c) for c in frame) * LED_MA_PER_CHANNEL / 255
    f = LED_LIMIT_MA / total if total > LED_LIMIT_MA else 1.0
    for i in range(RING_LEDS):
        c = frame[i]
        leds[i] = (int(c[0] * f), int(c[1] * f), int(c[2] * f))
    leds.write()


def all_(c, b=1.0):
    v = scale(c, b)
    for i in range(RING_LEDS):
        frame[i] = v


def breathe(c, t, period, low, high):
    s = (1 - math.cos(2 * math.pi * (t % period) / period)) / 2
    all_(c, low + (high - low) * s)


def spin(c, t, step_ms, length=6):
    head = t // step_ms
    for i in range(RING_LEDS):
        frame[i] = OFF
    for k in range(length):
        frame[(head - k) % RING_LEDS] = scale(c, (1 - k / length) ** 2)


def render(now):
    t = time.ticks_diff(now, state_since)
    if state == "IDLE":
        if IDLE_BREATHE:
            breathe(BLUE, t, 3000, 0.05, 0.35)
        else:
            all_(BLUE, 0.2)
    elif state == "READING":
        spin(BLUE, t, 35)
    elif state == "ACCEPTED":
        fill = min(RING_LEDS, t // 40 + 1)
        if t < RING_LEDS * 40 + 400:
            for i in range(RING_LEDS):
                frame[i] = scale(GREEN, 1.0) if i < fill else OFF
        else:
            spin(GREEN, t, 60)
    elif state == "QUEUED":
        spin(AMBER, t, 80)
    elif state == "REJECTED":
        all_(RED if (t // 250) % 2 == 0 and t < 1000 else OFF)
    elif state == "OFFLINE":
        breathe(RED, t, 4000, 0.02, 0.15)
    elif state == "FAULT":
        all_(RED, 0.08)
    show()


# ---------------- State ----------------
state = None
state_since = time.ticks_ms()
order_id = 0          # id of the order being shown
pending = None        # id of the TAP waiting for an answer
last_rx = None        # time of the last line from the Pi (None = never)
reader_ok = False
reader_info = None
taps = 0


def set_state(s):
    global state, state_since
    if s != state:
        state = s
        state_since = time.ticks_ms()
        send("STATE " + s)


def send(line):
    pi.write((line + "\n").encode())


def online(now):
    return last_rx is not None and time.ticks_diff(now, last_rx) < PI_TIMEOUT_MS


def handle(line):
    global order_id, pending
    parts = line.split()
    if not parts:
        return
    word = parts[0].upper()
    arg = parts[1] if len(parts) > 1 else ""
    if word == "HB":
        return
    if word == "PING":
        send("PONG")
    elif word == "STATUS":
        send("STATUS {} reader={} taps={} order={}".format(state, int(reader_ok), taps, order_id))
    elif word in ("OK", "QUEUED", "NO", "DONE", "CANCEL"):
        try:
            rid = int(arg)
        except ValueError:
            send("NAK " + word + " BAD_ID")
            return
        if rid not in (pending, order_id):
            send("NAK " + word + " UNKNOWN_ID")
            return
        if rid == pending:
            pending = None
            order_id = rid
        send("ACK " + word + " " + arg)
        if word == "OK":
            set_state("ACCEPTED")
        elif word == "QUEUED":
            set_state("QUEUED")
        elif word in ("NO", "CANCEL"):
            set_state("REJECTED")
        else:
            set_state("IDLE")
    elif word == "TEST":
        s = arg.upper()
        if s in ("IDLE", "READING", "ACCEPTED", "QUEUED", "REJECTED", "OFFLINE", "FAULT"):
            send("ACK TEST " + s)
            set_state(s)
        else:
            send("NAK TEST UNKNOWN_STATE")
    else:
        send("NAK " + word + " UNKNOWN")


rx_buf = b""


def poll_pi(now):
    global rx_buf, last_rx
    n = pi.any()
    if not n:
        return
    rx_buf += pi.read(n)
    while b"\n" in rx_buf:
        line, rx_buf = rx_buf.split(b"\n", 1)
        try:
            text = line.decode().strip()
        except UnicodeError:
            continue
        last_rx = now
        handle(text)
    if len(rx_buf) > 200:
        rx_buf = b""                           # junk with no newline


def start_reader():
    global reader_ok, reader_info
    try:
        reader_info = reader.begin()
    except OSError:
        reader_info = None
    reader_ok = reader_info is not None
    send("READER OK " + reader_info if reader_ok else "READER FAULT not responding")
    print("Reader:", reader_info or "not responding (check SPI switches and wiring)")


# ---------------- Main ----------------
print("BOS-1 order station")
all_(OFF)
show()
send("HELLO BOS-1 1.0")
start_reader()
last_hb = time.ticks_ms()
last_poll = last_try = time.ticks_ms()
last_uid, last_seen = None, 0

try:
    while True:
        now = time.ticks_ms()
        poll_pi(now)

        if time.ticks_diff(now, last_hb) >= HEARTBEAT_MS:
            last_hb = now
            send("HB")

        if not reader_ok:
            if time.ticks_diff(now, last_try) >= READER_RETRY_MS:
                last_try = now
                start_reader()

        # what the ring should show when nothing else is going on
        if not reader_ok:
            if state not in ("ACCEPTED", "QUEUED"):
                set_state("FAULT")
        elif not online(now):
            if state != "OFFLINE":
                pending = None
                set_state("OFFLINE")
        elif state in ("OFFLINE", "FAULT", None):
            set_state("IDLE")

        t = time.ticks_diff(now, state_since)
        if state == "READING" and t > REPLY_TIMEOUT_MS:
            print("No answer from the Pi for order", pending)
            pending = None
            set_state("REJECTED")
        elif state == "REJECTED" and t > 1200:
            set_state("IDLE")
        elif state == "ACCEPTED" and t > ACCEPT_MAX_MS:
            set_state("IDLE")
        elif state == "QUEUED" and t > QUEUED_MAX_MS:
            set_state("IDLE")

        # card check: only while the link and reader are up and no answer is awaited
        if reader_ok and online(now) and state != "READING" and \
                time.ticks_diff(now, last_poll) >= POLL_MS:
            last_poll = now
            try:
                uid = reader.read_uid()
            except OSError:
                uid = None
            if uid:
                same = uid == last_uid and time.ticks_diff(now, last_seen) < SAME_CARD_MS
                last_uid, last_seen = uid, now
                if not same:
                    taps += 1
                    pending = (taps - 1) % 9999 + 1    # order id, 1 to 9999
                    hexid = "".join("%02X" % b for b in uid)
                    print("Card", hexid, "order", pending)
                    send("TAP {} {}".format(pending, hexid))
                    set_state("READING")

        render(now)
        time.sleep_ms(10)
finally:
    all_(OFF)
    show()
    print("Stopped, LEDs off")
