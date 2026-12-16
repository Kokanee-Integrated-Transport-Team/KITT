"""KITT node board (BOS-1, readers, turnouts): one description used for both the schematic and the PCB."""
R, C = "Resistor_SMD:R_0603_1608Metric", "Capacitor_SMD:C_0805_2012Metric"
H = "Connector_PinHeader_2.54mm:PinHeader_1x0%d_P2.54mm_Vertical"
S = "Connector_PinSocket_2.54mm:PinSocket_1x09_P2.54mm_Vertical"
# ref: (symbol, value, footprint, x, y, rotation, {pin: net}, who fits it, factory part number)
F, Y = "factory", "you"
PARTS = {
 "J1": ("Conn_01x09", "ESP32-S3-Zero left", S, 12.38, 5.85, 0, dict(enumerate(["VZERO","GND","+3V3","SCK_A","MISO_A","SERVO1","MOSI_A","SS_A","LED_3V3"],1)), Y, ""),
 "J2": ("Conn_01x09", "ESP32-S3-Zero right", S, 27.62, 5.85, 0, dict(enumerate([None,"BUZZER","SCK_B","MISO_B","MOSI_B","SS_B","SERVO2","PI_RX","PI_TX"],1)), Y, ""),
 "J3": ("Conn_01x06", "Reader A PN532", H%6, 2.6, 10.93, 0, dict(enumerate(["GND","SCK_A","MISO_A","+5V","MOSI_A","SS_A"],1)), Y, ""),
 "J4": ("Conn_01x06", "Reader B PN532", H%6, 37.4, 10.93, 0, dict(enumerate(["GND","SCK_B","MISO_B","+5V","MOSI_B","SS_B"],1)), Y, ""),
 "J5": ("Conn_01x03", "Pi serial", H%3, 37.4, 27.25, 0, {1:"PI_TXD",2:"PI_RXD",3:"GND"}, Y, ""),
 "J6": ("Conn_01x03", "LED ring", H%3, 2.6, 27.25, 0, {1:"LED_DIN",2:"GND",3:"+5V"}, Y, ""),
 "J7": ("Conn_01x03", "Servo 1", H%3, 8.0, 36.9, 90, {1:"SV1_SIG",2:"+5V",3:"GND"}, Y, ""),
 "J8": ("Conn_01x03", "Servo 2", H%3, 16.7, 36.9, 90, {1:"SV2_SIG",2:"+5V",3:"GND"}, Y, ""),
 "J9": ("Conn_01x02", "5V IN", "Connector_Wire:SolderWire-0.75sqmm_1x02_P4.8mm_D1.25mm_OD2.3mm", 27.2, 36.9, 0, {1:"GND",2:"VIN"}, Y, ""),
 "J10":("Conn_01x02", "Buzzer (optional)", H%2, 31.2, 3.3, 90, {1:"BUZ_OUT",2:"GND"}, Y, ""),
 "F1": ("Polyfuse", "2.6A hold", "Fuse:Fuse_1812_4532Metric", 31.2, 32.0, 0, {1:"VIN_F",2:"VIN"}, F, "C49318461"),
 "Q1": ("AO3401A", "AO3401A", "Package_TO_SOT_SMD:SOT-23", 25.6, 29.7, 0, {1:"GATE",2:"+5V",3:"VIN_F"}, F, "C15127"),
 "Q2": ("AO3401A", "AO3401A", "Package_TO_SOT_SMD:SOT-23", 25.6, 33.2, 0, {1:"GATE",2:"+5V",3:"VIN_F"}, F, "C15127"),
 "D1": ("D_TVS", "SMAJ5.0A", "Diode_SMD:D_SMA", 16.2, 31.2, 90, {1:"+5V",2:"GND"}, F, "C10758"),
 "D2": ("D_Schottky", "SS34", "Diode_SMD:D_SMA", 7.0, 5.6, 180, {1:"VZERO",2:"+5V"}, F, "C8678"),
 "U2": ("74AHCT1G125", "74AHCT1G125", "Package_TO_SOT_SMD:SOT-23-5", 17.0, 17.0, 0, {1:"GND",2:"LED_3V3",3:"GND",4:"LED_5V",5:"+5V"}, F, "C7484"),
 "C1": ("C_Polarized", "220uF 6.3V", "Capacitor_SMD:CP_Elec_6.3x5.4", 20.0, 7.6, 0, {1:"+5V",2:"GND"}, F, "C970693"),
 "C2": ("C_Polarized", "470uF 10V", "Capacitor_THT:CP_Radial_D8.0mm_P3.50mm", 6.65, 31.0, 0, {1:"+5V",2:"GND"}, Y, ""),
 "C3": ("C", "22uF", C, 8.0, 8.9, 0, {1:"GND",2:"VZERO"}, F, "C45783"),
 "C4": ("C", "100nF", "Capacitor_SMD:C_0603_1608Metric", 20.8, 16.2, 90, {1:"GND",2:"+5V"}, F, "C14663"),
 "C5": ("C", "10uF", C, 8.6, 18.55, 180, {1:"GND",2:"+5V"}, F, "C15850"),
 "C6": ("C", "10uF", C, 31.4, 18.55, 0, {1:"GND",2:"+5V"}, F, "C15850"),
 "C7": ("C", "22uF", C, 20.2, 30.0, 90, {1:"GND",2:"+5V"}, F, "C45783"),
 "R1": ("R", "330", R, 17.0, 19.6, 180, {1:"LED_5V",2:"LED_DIN"}, F, "C23138"),
 "R2": ("R", "10k", R, 8.6, 12.2, 0, {1:"SS_A",2:"+3V3"}, F, "C25804"),
 "R3": ("R", "10k", R, 22.8, 12.6, 0, {1:"+3V3",2:"SS_B"}, F, "C25804"),
 "R4": ("R", "330", R, 31.8, 28.6, 180, {1:"PI_RXD",2:"PI_TX"}, F, "C23138"),
 "R5": ("R", "330", R, 31.8, 26.4, 180, {1:"PI_TXD",2:"PI_RX"}, F, "C23138"),
 "R6": ("R", "10k", R, 23.6, 18.8, 0, {1:"+3V3",2:"PI_RX"}, F, "C25804"),
 "R7": ("R", "220", R, 16.6, 12.4, 180, {1:"SERVO1",2:"SV1_SIG"}, F, "C22962"),
 "R8": ("R", "220", R, 23.6, 21.0, 180, {1:"SERVO2",2:"SV2_SIG"}, F, "C22962"),
 "R9": ("R", "10k", R, 16.6, 14.0, 0, {1:"SERVO1",2:"GND"}, F, "C25804"),
 "R10":("R", "10k", R, 23.6, 16.6, 180, {1:"SERVO2",2:"GND"}, F, "C25804"),
 "R11":("R", "10k", R, 22.4, 31.4, 90, {1:"GND",2:"GATE"}, F, "C25804"),
 "R12":("R", "100", R, 32.4, 7.2, 0, {1:"BUZZER",2:"BUZ_OUT"}, F, "C22775"),
 "R13":("R", "10k", R, 17.0, 21.4, 0, {1:"LED_3V3",2:"GND"}, F, "C25804"),
}
HOLES = [(2.0,2.0),(38.0,2.0),(3.5,36.4),(36.5,36.4)]
W, HT = 40.0, 38.9
