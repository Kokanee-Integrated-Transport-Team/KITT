"""
Beer Elevator Controller, Rev H - schematic as code (SKiDL 3.0, KiCad 10 libraries).

100 x 40 mm, 2 layers. Small parts are surface mount (factory fitted); sockets, connectors and the
bulk capacitor are through-hole (owner fits them). 24 V supply.
  - Waveshare ESP32-S3-Zero in two 1x9 sockets. Its USB-C port is the main link to the Pi
    (Ron D-267: nothing is wired to the Pi header pins).
  - Backup link (Ron D-266): UART on GP1/GP2 through an ISO7742 digital isolator to J5, for a
    USB-to-serial adapter. The adapter powers the isolated side (VISO, GND_ISO).
  - STOP on GP44: local stop button J6 wired closed to run. Low = stop. Open wire, unplugged
    button or unpowered board reads low.
  - BTT TMC2209 V1.3 in a StepStick socket, MS1 = MS2 = 3V3, UART write-only from GP43 through 1k.
  - LMR51430 5 V buck from 24 V. 5 V feeds the LED and fan connectors and, through D2 and JP1,
    the Zero's 5V pin (the Zero ties that pin straight to USB VBUS).
  - Six inputs on JST-XH: 10k pull-up to 3V3, 4.7k series, 100 nF. IN4 has a third pin for sensor
    power, chosen with solder jumper JP2 (3V3 or 5V).
  - Two WS2812 outputs through a 74AHCT125 (3.3 V to 5 V), 330R series.

Zero header pins (USB end = pin 1 of each socket row):
  J11 (module right header): TX43 RX44 GP13 GP12 GP11 GP10 GP9 GP8 GP7
  J10 (module left header):  5V   GND  3V3  GP1  GP2  GP3  GP4 GP5 GP6
"""
import os

KICAD = r"C:/Users/riley/AppData/Local/Programs/KiCad/10.0/share/kicad"
os.environ.setdefault("KICAD10_SYMBOL_DIR", KICAD + "/symbols")
os.environ.setdefault("KICAD10_FOOTPRINT_DIR", KICAD + "/footprints")

from skidl import *  # noqa: E402

FP_R = "Resistor_SMD:R_0603_1608Metric"
FP_C = "Capacitor_SMD:C_0603_1608Metric"
FP_C1206 = "Capacitor_SMD:C_1206_3216Metric"
XH = {2: "Connector_JST:JST_XH_B2B-XH-A_1x02_P2.50mm_Vertical",
      3: "Connector_JST:JST_XH_B3B-XH-A_1x03_P2.50mm_Vertical",
      4: "Connector_JST:JST_XH_B4B-XH-A_1x04_P2.50mm_Vertical"}


def xh(ref, n, label):
    return Part("Connector_Generic", f"Conn_01x0{n}", ref=ref, value=label, footprint=XH[n])


def R(value, a, b, ref=None):
    r = Part("Device", "R", value=value, footprint=FP_R, **({"ref": ref} if ref else {}))
    r[1] += a
    r[2] += b
    return r


def C(value, a, b, fp=FP_C, ref=None):
    c = Part("Device", "C", value=value, footprint=fp, **({"ref": ref} if ref else {}))
    c[1] += a
    c[2] += b
    return c


def custom(name, ref, value, footprint, pins):
    p = Part(tool=SKIDL, name=name, ref_prefix=ref[0], value=value, footprint=footprint, dest=TEMPLATE)
    for num, pname in pins:
        p += Pin(num=str(num), name=pname, func=Pin.types.PASSIVE)
    return p(ref=ref)


gnd, v24, vin, vm, v5, v3, z5 = (Net("GND"), Net("V24"), Net("VIN"), Net("VM"), Net("+5V"), Net("+3V3"),
                                 Net("ZERO_5V"))
viso, gnd_iso = Net("VISO"), Net("GND_ISO")
for n in (gnd, v24, vin, vm, v5, v3, z5, viso, gnd_iso):
    n.drive = POWER

# ---------------------------------------------------------------- 24 V input
j_pwr = Part("Connector_Generic", "Conn_01x02", ref="J1", value="24V IN",
             footprint="TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-2-5.08_1x02_P5.08mm_Horizontal")
j_pwr[1] += v24
j_pwr[2] += gnd
d1 = Part("Device", "D_Schottky", ref="D1", value="SS54", footprint="Diode_SMD:D_SMC")   # reverse polarity
v24f = Net("V24F")
v24f.drive = POWER
f1 = Part("Device", "Fuse", ref="F1", value="3A slow", footprint="Fuse:Fuse_Littelfuse-NANO2-451_453")   # on-board fuse
f1[1] += v24
f1[2] += v24f
d1["A"] += v24f
d1["K"] += vin
j_msw = xh("J2", 2, "MOTOR SW")
j_msw[1] += vin
j_msw[2] += vm
cp = Part("Device", "C_Polarized", ref="C1", value="470uF 35V", footprint="Capacitor_THT:CP_Radial_D10.0mm_P5.00mm")
cp[1] += vm
cp[2] += gnd

# ---------------------------------------------------------------- 5 V buck, LMR51430 (values: see BUCK below)
BUCK = {"L": "6.8uH 5A", "RFBT": "100k", "RFBB": "13.7k", "CIN": "4.7uF 50V", "COUT": "22uF 25V", "CBOOT": "100nF"}
sw, cb, fb = Net("SW"), Net("CB"), Net("FB")
u1 = Part("Regulator_Switching", "LMR51430", ref="U1", value="LMR51430XDDCR", footprint="Package_TO_SOT_SMD:TSOT-23-6")
u1["GND"] += gnd
u1["VIN"] += vin
u1["EN"] += vin
u1["SW"] += sw
u1["CB"] += cb
u1["FB"] += fb
C(BUCK["CIN"], vin, gnd, FP_C1206, "C2")
C(BUCK["CIN"], vin, gnd, FP_C1206, "C3")
C("100nF 50V", vin, gnd, FP_C, "C4")
C(BUCK["CBOOT"], cb, sw, FP_C, "C5")
l1 = Part("Device", "L", ref="L1", value=BUCK["L"], footprint="Inductor_SMD:L_Bourns_SRP6060FA")
l1[1] += sw
l1[2] += v5
C(BUCK["COUT"], v5, gnd, FP_C1206, "C6")
C(BUCK["COUT"], v5, gnd, FP_C1206, "C7")
R(BUCK["RFBT"], v5, fb, "R1")
R(BUCK["RFBB"], fb, gnd, "R2")

# 5 V to the Zero's 5V pin through a diode and a solder jumper (bridged = board powers the Zero)
z5a = Net("Z5A")
d2 = Part("Device", "D_Schottky", ref="D2", value="SS14", footprint="Diode_SMD:D_SMA")
d2["A"] += v5
d2["K"] += z5a
jp1 = Part("Jumper", "SolderJumper_2_Bridged", ref="JP1", value="ZERO 5V",
           footprint="Jumper:SolderJumper-2_P1.3mm_Bridged_RoundedPad1.0x1.5mm")
jp1[1] += z5a
jp1[2] += z5

# ---------------------------------------------------------------- ESP32-S3-Zero sockets
top = ["GP43", "GP44", "GP13", "GP12", "GP11", "GP10", "GP9", "GP8", "GP7"]
bot = ["ZERO_5V", "GND", "+3V3", "GP1", "GP2", "GP3", "GP4", "GP5", "GP6"]
j_top = Part("Connector_Generic", "Conn_01x09", ref="J11", value="ZERO TX RX 13-7",
             footprint="Connector_PinSocket_2.54mm:PinSocket_1x09_P2.54mm_Vertical")
j_bot = Part("Connector_Generic", "Conn_01x09", ref="J10", value="ZERO 5V GND 3V3 1-6",
             footprint="Connector_PinSocket_2.54mm:PinSocket_1x09_P2.54mm_Vertical")
io = {}
for part, names in ((j_top, top), (j_bot, bot)):
    for i, name in enumerate(names, start=1):
        if name == "GND":
            part[i] += gnd
        elif name == "+3V3":
            part[i] += v3
        elif name == "ZERO_5V":
            part[i] += z5
        else:
            io[name] = Net(name)
            part[i] += io[name]
C("100nF", v3, gnd, ref="C8")

PIN = {"EN": "GP4", "DIR": "GP5", "STEP": "GP6", "LED1": "GP7", "LED2": "GP3", "TMC_UART": "GP43",
       "IN1": "GP13", "IN2": "GP12", "IN3": "GP11", "IN4": "GP10", "IN5": "GP9", "IN6": "GP8",
       "TX": "GP1", "RX": "GP2", "STOP": "GP44"}

# ---------------------------------------------------------------- TMC2209 module (StepStick socket)
# Pin numbers follow KiCad's Pololu_Breakout-16 footprint: 1-8 power row, 9-16 logic row.
drv = custom("TMC2209_BTT_V1.3", "U2", "BTT TMC2209 V1.3", "Module:Pololu_Breakout-16_15.2x20.3mm",
             [(1, "GND"), (2, "VIO"), (3, "B2"), (4, "B1"), (5, "A1"), (6, "A2"), (7, "GND2"), (8, "VM"),
              (9, "EN"), (10, "MS1"), (11, "MS2"), (12, "PDN_UART"), (13, "PDN_1K"), (14, "CLK"),
              (15, "STEP"), (16, "DIR")])
drv[1] += gnd
drv[7] += gnd
drv["VIO"] += v3
drv["VM"] += vm
drv["EN"] += io[PIN["EN"]]
R("10k", v3, io[PIN["EN"]], "R3")            # driver off while the ESP32 boots (EN is active low)
drv["STEP"] += io[PIN["STEP"]]
drv["DIR"] += io[PIN["DIR"]]
drv["MS1"] += v3                             # UART address 3; 1/16 step if run without UART
drv["MS2"] += v3
tmc_uart = Net("TMC_UART")
drv["PDN_UART"] += tmc_uart
R("1k", io[PIN["TMC_UART"]], tmc_uart, "R4")
drv["PDN_1K"] += NC
drv["CLK"] += gnd                            # internal clock
C("100nF", v3, gnd, ref="C9")
j_mot = xh("J3", 4, "MOTOR B1 B2 A1 A2")   # same pad order as Rev G
j_mot[1] += drv["B1"]
j_mot[2] += drv["B2"]
j_mot[3] += drv["A1"]
j_mot[4] += drv["A2"]

# ---------------------------------------------------------------- inputs
vsens = Net("VSENS")
jp2 = Part("Jumper", "SolderJumper_3_Open", ref="JP2", value="IN4 PWR 3V3|5V",
           footprint="Jumper:SolderJumper-3_P1.3mm_Open_RoundedPad1.0x1.5mm")
jp2[1] += v3
jp2[2] += vsens
jp2[3] += v5
in5_g = Net("IN5_G")
for i in range(1, 7):
    sig = Net(f"IN{i}_C")                    # connector side
    if i == 4:
        j = xh("J24", 3, "IN4 V SIG GND")
        j[1] += vsens
        j[2] += sig
        j[3] += gnd
    else:
        j = xh(f"J{20 + i}", 2, f"IN{i} SIG GND")
        j[1] += sig
        j[2] += gnd
    # IN5 shares GP9 with the fan switch: its filter sits behind solder jumper JP3 (see fan below)
    pin_net = in5_g if i == 5 else io[PIN[f"IN{i}"]]
    R("10k", v3, sig, f"R{10 + i}")
    R("4.7k", sig, pin_net, f"R{20 + i}")
    C("100nF", pin_net, gnd, ref=f"C{10 + i}")

# ---------------------------------------------------------------- local STOP button (closed = run)
stop_v, stop_c = Net("STOP_V"), Net("STOP_C")
j_stop = xh("J6", 2, "STOP BTN")
j_stop[1] += stop_v
j_stop[2] += stop_c
R("330R", v3, stop_v, "R5")                  # limits current if the button lead shorts to ground
R("4.7k", stop_c, gnd, "R6")                 # open wire = low = stop
R("1k", stop_c, io[PIN["STOP"]], "R7")
C("100nF", io[PIN["STOP"]], gnd, ref="C10")

# ---------------------------------------------------------------- LEDs and fan
buf = custom("74AHCT125", "U3", "74AHCT125", "Package_SO:SOIC-14_3.9x8.7mm_P1.27mm",
             [(1, "1OE"), (2, "1A"), (3, "1Y"), (4, "2OE"), (5, "2A"), (6, "2Y"), (7, "GND"),
              (8, "3Y"), (9, "3A"), (10, "3OE"), (11, "4Y"), (12, "4A"), (13, "4OE"), (14, "VCC")])
buf["GND"] += gnd
buf["VCC"] += v5
C("100nF", v5, gnd, ref="C17")
for k, (g, jref) in enumerate((("1", "J8"), ("2", "J9")), start=1):
    data = io[PIN[f"LED{k}"]]
    R("10k", data, gnd, f"R{30 + k}")        # data low while the ESP32 boots
    buf[g + "OE"] += gnd
    buf[g + "A"] += data
    y, out = Net(f"LED{k}_5V"), Net(f"LED{k}_OUT")
    buf[g + "Y"] += y
    R("330R", y, out, f"R{32 + k}")
    j = xh(jref, 3, f"LED{k} 5V DAT GND")
    j[1] += v5
    j[2] += out
    j[3] += gnd
for p_ in ("3OE", "3A", "4OE", "4A"):
    buf[p_] += gnd
for p_ in ("3Y", "4Y"):
    buf[p_] += NC
j_fan = xh("J7", 2, "FAN 5V GND")
j_fan[1] += v5
# Fan switched on its low side by Q1 from GP9, so the ESP32 can turn it on and off or PWM it.
# JP3 (bridged 1-2 as made): GP9 drives the fan. Cut 1-2 and bridge 2-3: GP9 reads IN5 again and
# the fan runs all the time (R36 holds the gate high). R36 also runs the fan while the ESP32 boots.
fan_n, fan_g, fan_en = Net("FAN_N"), Net("FAN_G"), Net("FAN_EN")
j_fan[2] += fan_n
q1 = custom("AO3400A", "Q1", "AO3400A", "Package_TO_SOT_SMD:SOT-23", [(1, "G"), (2, "S"), (3, "D")])
q1["G"] += fan_g
q1["S"] += gnd
q1["D"] += fan_n
R("330R", fan_en, fan_g, "R35")
R("10k", v3, fan_en, "R36")
d3 = Part("Device", "D", ref="D3", value="1N4148WS", footprint="Diode_SMD:D_SOD-323")   # across the fan
d3["A"] += fan_n
d3["K"] += v5
jp3 = Part("Jumper", "SolderJumper_3_Bridged12", ref="JP3", value="GP9 FAN|IN5",
           footprint="Jumper:SolderJumper-3_P1.3mm_Bridged12_RoundedPad1.0x1.5mm")
jp3[1] += fan_en
jp3[2] += io["GP9"]
jp3[3] += in5_g

# ---------------------------------------------------------------- backup serial link, isolated
# ISO7742 (DW): side 1 = this board (3V3, GND), side 2 = the USB-to-serial adapter (VISO, GND_ISO).
iso = custom("ISO7742", "U4", "ISO7742DWR", "Package_SO:SOIC-16W_7.5x10.3mm_P1.27mm",
             [(1, "VCC1"), (2, "GND1"), (3, "INA"), (4, "INB"), (5, "OUTC"), (6, "OUTD"), (7, "EN1"), (8, "GND1B"),
              (9, "GND2B"), (10, "EN2"), (11, "IND"), (12, "INC"), (13, "OUTB"), (14, "OUTA"), (15, "GND2"),
              (16, "VCC2")])
iso["VCC1"] += v3
iso[2] += gnd
iso[8] += gnd
iso["VCC2"] += viso
iso[9] += gnd_iso
iso[15] += gnd_iso
iso["EN1"] += v3
iso["EN2"] += viso
iso["INA"] += io[PIN["TX"]]                  # board TX -> OUTA -> adapter RX
iso["OUTC"] += io[PIN["RX"]]                 # adapter TX -> INC -> board RX
iso["INB"] += gnd
iso["IND"] += gnd_iso
iso["OUTB"] += NC
iso["OUTD"] += NC
txo, rxi = Net("ISO_TXO"), Net("ISO_RXI")
iso["OUTA"] += txo
iso["INC"] += rxi
C("100nF", v3, gnd, ref="C18")
C("100nF", viso, gnd_iso, ref="C19")
R("10k", viso, rxi, "R8")                    # idle high when the adapter TX is not connected
j_ser = xh("J5", 4, "SERIAL V GND TXO RXI")
j_ser[1] += viso
j_ser[2] += gnd_iso
j_ser[3] += txo
j_ser[4] += rxi

for i in range(1, 5):
    Part("Mechanical", "MountingHole", ref=f"H{i}", footprint="MountingHole:MountingHole_3.2mm_M3")

if __name__ == "__main__":
    ERC()
    generate_netlist(file_="board.net")
