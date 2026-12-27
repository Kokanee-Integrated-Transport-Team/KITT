# BOS-1 PN532 SPI diagnostic. Sends GetFirmwareVersion four ways and prints the raw bytes.
# Run from Thonny. Reading: status ending in 01 and data with 00 00 FF 00 FF 00 = reader answers.
# All FF plus MISO pull-up 1 / pull-down 0 = MISO floating: PN532 not in SPI mode or a wire is open.
from machine import Pin, SPI, SoftSPI
import time

SCK, MISO, MOSI, SS = 1, 2, 4, 5

def rev(b):
    r = 0
    for i in range(8):
        r = (r << 1) | ((b >> i) & 1)
    return r

REV = bytes(rev(i) for i in range(256))
FW_CMD = bytes([0x01, 0x00, 0x00, 0xFF, 0x02, 0xFE, 0xD4, 0x02, 0x2A, 0x00])  # GetFirmwareVersion
ss = Pin(SS, Pin.OUT, value=1)

def hexs(b):
    return " ".join("%02X" % x for x in b)

def xfer(spi, out, n_in=0):
    ss.value(0)
    time.sleep_ms(2)
    spi.write(bytes(REV[b] for b in out))
    r = b""
    if n_in:
        r = bytes(REV[b] for b in spi.read(n_in, 0))
    ss.value(1)
    return r

def test(name, spi):
    print("\n---", name, "---")
    xfer(spi, b"\x00")              # wake
    time.sleep_ms(20)
    xfer(spi, FW_CMD)
    st = []
    for _ in range(20):
        st.append(xfer(spi, b"\x02", 1)[0])
        time.sleep_ms(5)
    print("status:", hexs(st))
    print("data:  ", hexs(xfer(spi, b"\x03", 12)))

spi = SPI(1, baudrate=100000, polarity=0, phase=0,
          sck=Pin(SCK), mosi=Pin(MOSI), miso=Pin(MISO))
test("hardware SPI 100 kHz", spi)
spi.deinit()

test("software SPI 50 kHz", SoftSPI(baudrate=50000, polarity=0, phase=0,
     sck=Pin(SCK), mosi=Pin(MOSI), miso=Pin(MISO)))

test("software SPI, MISO/MOSI swapped", SoftSPI(baudrate=50000, polarity=0, phase=0,
     sck=Pin(SCK), mosi=Pin(MISO), miso=Pin(MOSI)))

print("\nMISO pin level, pull-up:", Pin(MISO, Pin.IN, Pin.PULL_UP).value(),
      " pull-down:", Pin(MISO, Pin.IN, Pin.PULL_DOWN).value())
