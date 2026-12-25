"""Write the Rev H parts lists from board.net: the full list, and the list of parts the factory fits."""
import csv
import os
import re
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
text = open(os.path.join(HERE, "board.net"), encoding="utf-8").read()
comps = re.findall(r'\(comp\s+\(ref "([^"]+)"\)\s+\(value "([^"]*)"\)\s+(?:\(description "[^"]*"\)\s+)?\(footprint "([^"]*)"\)', text)

# (value or "*", footprint text) -> (manufacturer, part number, description, package, fitted by)
F, U = "Factory (SMD)", "Riley (through-hole)"
INFO = {
    ("100nF", "C_0603"): ("Any", "", "Ceramic capacitor 100 nF 50 V X7R 10%", "0603", F),
    ("100nF 50V", "C_0603"): ("Any", "", "Ceramic capacitor 100 nF 50 V X7R 10%", "0603", F),
    ("4.7uF 50V", "C_1206"): ("Any", "", "Ceramic capacitor 4.7 uF 50 V X7R 10%", "1206", F),
    ("22uF 25V", "C_1206"): ("Any", "", "Ceramic capacitor 22 uF 25 V X7R (X5R accepted) 20%", "1206", F),
    ("3A slow", "NANO2"): ("Littelfuse", "0452003.MRL", "SMD fuse 3 A slow-blow (Nano2 452 series)", "Nano2 6.1 x 2.7 mm", F),
    ("SS54", "D_SMC"): ("Any", "SS54", "Schottky diode 5 A 40 V", "SMC (DO-214AB)", F),
    ("1N4148WS", "SOD-323"): ("Any", "1N4148WS", "Switching diode 75 V 150 mA", "SOD-323", F),
    ("AO3400A", "SOT-23"): ("Alpha & Omega", "AO3400A", "N-channel MOSFET 30 V, logic level gate (on at 2.5 V)", "SOT-23", F),
    ("SS14", "D_SMA"):("Any", "SS14", "Schottky diode 1 A 40 V", "SMA (DO-214AC)", F),
    ("6.8uH 5A", "L_Bourns"): ("Bourns", "SRP6060FA-6R8M", "Shielded power inductor 6.8 uH, 9 A rated (needs 4 A RMS, 5 A saturation)", "6.6 x 6.4 mm", F),
    ("100k", "R_0603"): ("Any", "", "Resistor 100 k 1%", "0603", F),
    ("13.7k", "R_0603"): ("Any", "", "Resistor 13.7 k 1%", "0603", F),
    ("10k", "R_0603"): ("Any", "", "Resistor 10 k 1%", "0603", F),
    ("4.7k", "R_0603"): ("Any", "", "Resistor 4.7 k 1%", "0603", F),
    ("330R", "R_0603"): ("Any", "", "Resistor 330 R 1%", "0603", F),
    ("1k", "R_0603"): ("Any", "", "Resistor 1 k 1%", "0603", F),
    ("LMR51430XDDCR", "TSOT"): ("Texas Instruments", "LMR51430XDDCR", "Buck regulator 36 V 3 A 500 kHz", "SOT-23-THIN 6 pin", F),
    ("74AHCT125", "SOIC-14"): ("Texas Instruments", "SN74AHCT125DR", "Quad buffer, 5 V supply, 3.3 V inputs accepted", "SOIC-14", F),
    ("ISO7742DWR", "SOIC-16W"): ("Texas Instruments", "ISO7742DWR", "Digital isolator, 2 forward 2 reverse, default high", "SOIC-16 wide", F),
    ("470uF 35V", "CP_Radial"): ("Any", "", "Electrolytic capacitor 470 uF 35 V, 10 mm dia, 5 mm lead spacing, 105 C", "Radial", U),
    ("24V IN", "TerminalBlock"): ("Phoenix Contact", "MKDS 1,5/2-5,08", "Screw terminal 2 pin 5.08 mm (or equivalent)", "Through-hole", U),
    ("*", "PinSocket_1x09"): ("Any", "", "Female header 1x9, 2.54 mm (for the ESP32-S3-Zero)", "Through-hole", U),
    ("*", "B2B-XH-A"): ("JST", "B2B-XH-A", "XH header 2 pin top entry", "Through-hole", U),
    ("*", "B3B-XH-A"): ("JST", "B3B-XH-A", "XH header 3 pin top entry", "Through-hole", U),
    ("*", "B4B-XH-A"): ("JST", "B4B-XH-A", "XH header 4 pin top entry", "Through-hole", U),
    ("BTT TMC2209 V1.3", "Pololu_Breakout"): ("BigTreeTech", "TMC2209 V1.3", "Stepper driver module, in 2 x female header 1x8, 2.54 mm", "Through-hole sockets", U),
}


def info(value, fp):
    for (v, tail), row in INFO.items():
        if tail in fp and v in (value, "*"):
            return row
    return None


def nat(r):
    m = re.match(r"([A-Z]+)(\d+)", r)
    return (m.group(1), int(m.group(2)))


groups = defaultdict(list)
for ref, value, fp in comps:
    if fp.startswith("MountingHole") or fp.startswith("Jumper"):
        continue
    row = info(value, fp)
    assert row, (ref, value, fp)
    groups[row].append(ref)

rows = []
for row, refs in groups.items():
    refs.sort(key=nat)
    rows.append((refs, row))
rows.sort(key=lambda r: (r[1][4] != F, nat(r[0][0])))

HEAD = ["Item", "Designator", "Qty", "Manufacturer", "Mfg Part #", "Description / Value", "Package", "Fitted by"]
for name, factory_only in (("BOM_RevH_full.csv", False), ("BOM_RevH_factory_assembly.csv", True)):
    with open(os.path.join(HERE, name), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(HEAD)
        n = 0
        for refs, row in rows:
            if factory_only and row[4] != F:
                continue
            n += 1
            w.writerow([n, ",".join(refs), len(refs), row[0], row[1], row[2], row[3], row[4]])
fa = [r for r in rows if r[1][4] == F]
print("factory lines:", len(fa), "factory parts:", sum(len(r[0]) for r in fa),
      "| hand lines:", len(rows) - len(fa), "hand parts:", sum(len(r[0]) for r in rows if r[1][4] != F))
