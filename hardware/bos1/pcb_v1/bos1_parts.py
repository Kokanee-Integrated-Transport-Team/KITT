"""BOS-1 station board v1: part placement shared by the build script.

Board 54 x 46 mm, origin top-left, y down. The Zero's USB-C faces the bottom edge.
Coordinates in mm.
"""

W, H = 54.0, 46.0
XL, XR, ZY = 23.38, 38.62, 44.0          # Zero socket columns, pin 1 row (pins go up)

import os
FPLIB = os.environ.get("KICAD10_FOOTPRINT_DIR", "footprints")  # KiCad 10 footprint library folder

# ref: (lib, footprint, x, y, rot, value, nets by pad number, lcsc-free part number)
PARTS = {
    "J1": ("Connector_PinSocket_2.54mm", "PinSocket_1x09_P2.54mm_Vertical", XL, ZY, 180, "Zero left socket",
           {1: "VZ", 2: "GND", 3: "3V3", 4: "SCK", 5: "MISO", 6: "GP3", 7: "MOSI", 8: "SS", 9: "GP6"}),
    "J2": ("Connector_PinSocket_2.54mm", "PinSocket_1x09_P2.54mm_Vertical", XR, ZY, 180, "Zero right socket",
           {1: "GP43", 2: "GP44", 3: "GP13", 4: "GP12", 5: "GP11", 6: "GP10", 7: "GP9", 8: "RXD", 9: "TXD"}),
    "J3": ("Connector_JST", "JST_XH_B6B-XH-A_1x06_P2.50mm_Vertical", 4.0, 31.38, 90, "PN532",
           {1: "SCK", 2: "MISO", 3: "MOSI", 4: "SS", 5: "+5V", 6: "GND"}),
    "J4": ("Connector_JST", "JST_XH_B3B-XH-A_1x03_P2.50mm_Vertical", 17.0, 4.0, 0, "LED ring",
           {1: "+5V", 2: "DIN", 3: "GND"}),
    "J5": ("Connector_JST", "JST_XH_B3B-XH-A_1x03_P2.50mm_Vertical", 45.0, 28.72, 90, "Pi serial",
           {1: "GND", 2: "RXD", 3: "TXD"}),
    "J6": ("Connector_USB", "USB_C_Receptacle_GCT_USB4125-xx-x_6P_TopMnt_Horizontal", 6.2, 42.6, 0, "USB4125-GF-A",
           {"A5": "CC1", "B5": "CC2", "A9": "VEXT", "B9": "VEXT", "A12": "GND", "B12": "GND", "SH": "GND"}),
    "JP1": ("Connector_PinHeader_2.54mm", "PinHeader_1x03_P2.54mm_Vertical", 14.0, 43.5, 90, "Power select",
            {1: "VEXT", 2: "RAIL", 3: "VZ"}),
    "F1": ("Fuse", "Fuse_1206_3216Metric", 17.5, 39.5, 0, "0.75A PTC", {1: "RAIL", 2: "+5V"}),
    "C1": ("Capacitor_SMD", "CP_Elec_8x10", 8.0, 5.0, 180, "470uF 10V", {1: "+5V", 2: "GND"}),
    "C2": ("Capacitor_SMD", "C_0603_1608Metric", 17.1, 12.36, 0, "100nF", {1: "GND", 2: "+5V"}),
    "U1": ("Package_TO_SOT_SMD", "SOT-23-5", 20.5, 13.5, 90, "74AHCT1G125",
           {1: "GND", 2: "GP6", 3: "GND", 4: "LEDY", 5: "+5V"}),
    "R1": ("Resistor_SMD", "R_0603_1608Metric", 21.45, 9.7, 90, "330R", {1: "LEDY", 2: "DIN"}),
    "R2": ("Resistor_SMD", "R_0603_1608Metric", 25.4, 20.0, 0, "10k", {1: "GP6", 2: "GND"}),
    "R3": ("Resistor_SMD", "R_0603_1608Metric", 5.0, 35.9, 90, "5.1k", {1: "CC1", 2: "GND"}),
    "R4": ("Resistor_SMD", "R_0603_1608Metric", 7.6, 35.9, 90, "5.1k", {1: "CC2", 2: "GND"}),
    "Q1": ("Package_TO_SOT_SMD", "SOT-23", 33.5, 38.5, 0, "MMBT3904", {1: "BASE", 2: "GND", 3: "BZN"}),
    "R5": ("Resistor_SMD", "R_0603_1608Metric", 35.2, 34.6, 0, "1k", {1: "BASE", 2: "GP12"}),
    "R6": ("Resistor_SMD", "R_0603_1608Metric", 30.4, 36.0, 0, "10k", {1: "GND", 2: "BASE"}),
    "D1": ("Diode_SMD", "D_SOD-123", 31.0, 42.4, 0, "1N4148W", {1: "+5V", 2: "BZN"}),
    "BZ1": ("Buzzer_Beeper", "Buzzer_12x9.5RM7.6", 51.3, 39.5, 180, "Passive buzzer 12mm", {1: "+5V", 2: "BZN"}),
}
