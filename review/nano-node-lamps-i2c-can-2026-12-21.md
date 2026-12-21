# Nano + I2C turnout node: lamps, hung I2C, CAN over Cat cable (2026-12-21)

Research only. No files were changed and nothing was powered (D-215). Figures were checked against the primary-source text extracts in `C:\Users\matt\AppData\Local\Temp\claude\s\306567943786\scratchpad\` (pca.txt, mcp.txt, i2c.txt, m328.txt, mcp2515.txt, iso1042.txt, slla270.txt, s971.txt, tn971.txt, sn65hvd230.txt) and against these fetched on 2026-12-20: ArduinoCore-avr `Wire.h`, `Wire.cpp`, `utility/twi.c` (master), Servo `src/avr/Servo.cpp` (master), MCP23017 DS20001952D (June 2022), and the Adafruit 815 pinouts page. **(est.)** means not read from a source; **(computed)** means arithmetic on sourced figures; **unverified** means cited by the drafts but not rechecked here.

## Answer

1. **Nano + I2C, one per turnout, with Cat cable and CAN:** yes. CAN uses SPI on D10 to D13 and I2C uses A4 and A5. These are separate AVR peripherals with no shared pins. CAN at 125 kbit/s on Cat5e is NMRA S-9.7.1.1 (adopted). The conditions are listed in section 4.
2. **Hung I2C:** this can be made safe when all of the following are in place: the Wire timeout is set, every return code is checked, the keep-alive and the PCA9685 OE are gated in hardware, the lamps are wired so that LEDn LOW means dark, and the frog route relay follows the points in hardware. The frog item is required by D-328, not optional (section 3).
3. **Lamps with 3 IR beam pairs on the turnout:** the IR pairs use no lamp channels; they add 0.10 A to the 5 V load.
   - Single node as designed: **19 lamps** (12 signal and 4 block lights on one PCA9685 at 10 mA each, plus 3 street lamps at 20 mA each on one MCP23017 output). 5 V worst case **0.71 A**.
   - Electrical ceiling per single node: **67 lamps** (4 PCA9685 = 64, plus 3 street lamps), **1.19 A**, against the 1.5 A regulator derated to 1.2 A (est.). This needs the owner to change D-320's rule of one PCA9685 per controller.
   - Pair node (3 IR pairs on each turnout): **35 lamps** (32 plus 3). 5 V worst case is **1.16 A**, which leaves 0.04 A of the 1.2 A derated limit (computed). There is no room for more lamps.

## 1. Pin budget

The owner sections (`review/turnout-interlock-2026-12-21.md` lines 608 to 652) give a single-turnout node 15 of 18 pins (D2 to D13 and A0 to A5; A6 and A7 are analog-only), with D8, A1 and A3 spare. This was checked by count.

**Emitters.** All three emitters share A2 through one logic-level N-MOSFET, at about 60 mA (est., 20 mA each). The ATmega328P absolute maximum is 40 mA DC per I/O pin and 200 mA on the VCC and GND pins (7810D Table 28-1), so a transistor is required.
- With the shared drive, the self-test still works: with the emitters off, each receiver must read BLOCKED.
- The shared drive cannot detect crosstalk. Testing each beam on its own needs three drives, for example 3 MCP23017 outputs through transistors.
- The emitters should not go on the PCA9685. It sources only 10 mA per output, and its PWM range of 24 Hz to 1526 Hz cannot make a 38 kHz carrier (PCA9685 Rev. 4).

**Receivers** go on Nano pins, so the foul check and its CAN report still work while I2C is hung. Pin-change interrupts: D5 = PCINT21, D8 = PCINT0, A1 = PCINT9 (7810D pinout). Polling in `loop()` is enough for the foul check. A short pin-change ISR can latch "beam broken" while `loop()` is stalled.
- If the receivers go on the MCP23017 instead (9 of 16 pins), a hung bus makes them read UNKNOWN. That counts as fouled (D-001), but the node can then no longer tell a real foul from a bus fault.

**Modulated (38 kHz) receivers.** The carrier needs a Timer2 output: D3 (OC2B) or D11 (OC2A, which is MOSI). The servo library uses Timer1 on the ATmega328P (`TIMER1_COMPA_vect` branch in Servo.cpp). Moving CAN INT from D3 to A3 would take the MCP23017 RESET pin. Alternatives (est.): poll the MCP2515 over SPI and drop CAN INT, or generate the carrier with a separate oscillator gated by A2.

**MCP23017 GPA7 and GPB7 are output only** (DS20001952D, Features and Table 2-1, verified). Keep all inputs on GPA0 to GPA6 and GPB0 to GPB6.

| Resource | Single turnout, 3 IR pairs |
|---|---|
| D0, D1 | Serial (programming), reserved |
| D2 | DCC opto (INT0) |
| D3 | MCP2515 INT (INT1) |
| D4 | MCP23017 INTA (MIRROR = 1) |
| D5, D8, A1 | IR receivers 1, 2, 3 (polled, plus a PCINT latch) |
| A2 | IR emitters 1 to 3, one N-MOSFET |
| D6 | Keep-alive pulse |
| D7 | PCA9685 OE request (gated by the keep-alive, section 3) |
| D9 | Servo |
| D10 to D13 | SPI to the MCP2515 |
| A0 | District-live input |
| A3 | MCP23017 RESET (with a pull-down) |
| A4, A5 | I2C |
| A6, A7 | Analog-only, spare |
| **Nano total** | **18 of 18, no pin used twice** |
| MCP23017 (0x20) | GPA0 to GPA2: closed, thrown and presence contacts. GPB0, GPB1: route relay and frog-enable relay drivers. GPB2: street lamp transistor. **6 of 16** (9 with one drive per emitter) |
| PCA9685 (0x40) | Ch 0 to 11: 4 heads of 3 lamps. Ch 12 to 15: block lights 2 to 5. **16 of 16** |

**Pair node, 3 IR pairs on each turnout.**
- Nano: turnout A's receivers on D5, D8 and A1, and servo B moves to A3, which makes 18 of 18.
- MCP23017: turnout B's receivers go on GPA3 to GPA5, which makes 14 of 16 (9 inputs, 5 outputs).
- All 6 emitters share A2, about 120 mA (est.).
- Consequences: no pin is left for MCP23017 RESET, and turnout B's foul state depends on I2C.
- Option (est.): read two of turnout B's receivers on A6 and A7 with `analogRead`. These pins have no pin-change latch and no pull-up.

## 2. Lamps and the 5 V budget

| Item | Figure | Source |
|---|---|---|
| Channels per PCA9685 | 16 | PCA9685 Rev. 4 |
| PCA9685 per bus | 62 (64 hardware addresses, less Software Reset and LED All Call). Avoid 0x70 | Rev. 4, 7.1 |
| Per output | 25 mA absolute maximum. IOL typical 25 mA, minimum 12 mA at VOL 0.5 V (VDD 2.3 V to 4.5 V). Totem pole sources 10 mA at 5 V. VOH at least 4.0 V at 10 mA with VDD 4.5 V | Tables 13, 14 |
| Whole chip | IOL(tot) 400 mA, ISS 400 mA, Ptot 400 mW. Table 13 gives no IDD maximum | Tables 13, 14 |
| Above 25 mA or 5.5 V | External driver needed | Rev. 4, 7.7 |
| Adafruit 815 board | OE "pulled low by default" (value not published). 10 kohm pull-ups on SDA and SCL. 220 ohm in series with every output. Outputs are powered from VCC; V+ is not used by the chip | Adafruit pinouts page |

**Fail-safe dark depends on how the lamps are wired.** At power-on reset (POR) the LEDn pins are LOW. With OE HIGH and OUTNE = 00 (the default), LEDn = 0 (Rev. 4 Table 11).
- **Sink wiring** (anode to 5 V, cathode to the pin): every lamp is ON at power-up, at every PCA9685 POR, and whenever OE goes HIGH while OUTNE = 00. Firmware can write OUTNE = 01 (LEDn = 1 with OUTDRV = 1) or 1X (high impedance), but a POR loses that setting. This contradicts D-320 ("every lamp dark at power-up") and D-329 layer 4, which darkens lamps through the lamp driver's output enable.
- **Source wiring** (pin to anode, cathode to GND): dark at POR and with OE HIGH. This is consistent with D-320 and layer 4, at a limit of 10 mA per lamp.
  - Chip dissipation at 16 lamps x 10 mA, with up to 0.5 V across each output, is 80 mW, plus 50 mW for IDD: **130 mW against 400 mW** (computed).
  - A red LED on the board's 220 ohm alone may exceed 10 mA (est.: (4.5 V − 2.0 V) / 220 ohm = 11 mA). Size an added series resistor for each lamp colour.
- **Alternative:** sink wiring at up to 20 mA per lamp, with the lamp 5 V rail switched by the keep-alive. Every POR still turns the lamps on whenever that rail is live.

**5 V load, worst case (all lit), estimates from part A section 2:**

| Case | Lamps | 5 V current |
|---|---|---|
| Single node, 1 IR pair (owner table) | 19 | 0.61 A |
| Single node, 3 IR pairs | **19** | 0.20 board + 0.15 IR + 0.14 relays + 0.16 lamps + 0.06 street lamps = **0.71 A** |
| Ceiling, single node | 4 PCA9685 (0x40 to 0x43) = 64, plus 3 street lamps = **67** | 0.49 A non-lamp + 0.70 A lamps = **1.19 A** against 1.2 A (OKI-78SR-5/1.5 at 80 %, est. derating) |
| Pair node, 3 IR pairs each | 32 + 3 = **35** | 0.20 + 0.30 + 0.28 + 0.24 + 0.08 + 0.06 = **1.16 A** (0.04 A margin) |

In service a head lights one of its 3 lamps, so signal current is about a third of the all-lit figure. The supply is sized for all lit because a firmware fault can light every lamp. Every case above one PCA9685 per controller needs an owner change to D-320.

**RAM (2,048 B SRAM).**
- Wire buffers: 2 x 32 B in Wire.cpp plus 3 x 32 B in twi.c = 160 B (`BUFFER_LENGTH 32` verified).
- Each added PCA9685: about 70 B (est.).
- NmraDcc and the CAN library are the larger users (est.).
- Total about 0.8 kB to 1.1 kB (est.). Compile the full sketch and keep about 25 % free (est.).

**I2C pull-ups.**
- Rp(min) = (5.5 V − 0.4 V) / 3 mA = **1.7 kohm**: UM10204 7.2.4 uses VDD = 5 V ± 10 %.
- Board count with 10 kohm each: five boards in parallel give 2.0 kohm, which is acceptable. Six give 1.67 kohm, which is too low.
- Count any pull-ups on the MCP23017 module too. The Nano's internal pull-ups, which `twi_init()` enables, are also in parallel.
- At 1.7 kohm, Fast-mode allows about 200 pF of bus capacitance. An on-board bus with 5 chips is about 150 pF (est., at 30 pF per board; PCA9685 Ci is 10 pF maximum).

## 3. Hung I2C: risks and mitigations

**Facts (verified).**

*Arduino Wire library (ArduinoCore-avr):*
- `setWireTimeout(uint32_t timeout = 25000, bool reset_with_timeout = false)` is declared in `Wire.h`, and `twi_timeout_us` starts at 0 (disabled). The `Wire.cpp` comment calls 25 ms the SMBus maximum clock stretch and says a timeout will be enabled by default in future versions.
- `twi_handleTimeout()` sets the flag. With reset enabled, it saves TWBR and TWAR, runs `twi_disable(); twi_init();` and restores them.
- The library has no nine-clock bus clear.
- `twi_writeTo` return codes: 0 OK, 1 too long, 2 address NACK, 3 data NACK, 4 other error, 5 timeout.
- `Wire.h` on master defines only `WIRE_HAS_END`; `WIRE_HAS_TIMEOUT` is not defined there. Pin the core version (first release with `setWireTimeout`: 1.8.3, unverified here).

*NXP UM10204, section 3.1.16:*
- SDA stuck LOW: the controller sends nine clocks, and the device should release the line within them. If it does not, use the hardware reset or cycle power.
- SCL stuck LOW: use the hardware reset, or cycle power when the devices have no reset input.
- The section does not mention a STOP.

*PCA9685:*
- No reset pin. SWRST (General Call 00h, then 06h) needs a working bus.
- POR again only after VDD falls below 0.2 V.

*MCP23017:*
- RESET LOW for at least 1 µs (TRSTL) puts the outputs in high impedance within 1 µs (TIOZ).
- POR is guaranteed only from VSS (VPOR), with a rise rate of at least 0.05 V/ms.
- Every pin is an input after POR or RESET.

*ATmega328P (7810D, automotive part):*
- The watchdog runs from 16 ms to 8 s.
- After a watchdog reset the watchdog stays enabled. The datasheet warns of "an eternal loop of time-out resets" unless WDRF and WDE are cleared at start-up.
- BOD fuse 101 = 2.5, 2.7 or 2.9 V (minimum, typical, maximum); 100 = 4.0, 4.3 or 4.6 V.
- The TWI pins have a 50 ns spike filter.

*Servo library (Servo.cpp):* the 1500 µs default is set in the constructor, and `attach()` does not change it. `writeMicroseconds()` before `attach()` stores the pulse.

**Hazards in the design as drafted.**
- The PCA9685 keeps showing the last aspect while the bus is hung. On the Adafruit board, OE is pulled low, so the outputs stay enabled while the Nano is in reset.
- The point contacts are on the MCP23017. While the bus is hung, a points movement is not read and the route relay is stale. That gives the wrong frog polarity and a short (D-323).
- Sink-wired lamps all light at POR and on OE HIGH (section 2).

| Failure | Effect | Detection | Mitigation | D-329 layer |
|---|---|---|---|---|
| Slave holds SDA LOW after a Nano reset mid-transfer | Bus dead. Last aspect and relay states remain; contacts unreadable | Return code 4 or 5; timeout flag; SDA reads LOW at boot | At boot and after any error: TWEN = 0, nine SCL pulses at 100 kHz or slower until SDA reads HIGH, then STOP (common practice, not in UM10204), then re-init. If SDA is still LOW, pulse MCP23017 RESET. If still LOW, stay in FAULT | 3 |
| SCL or SDA held by a dead chip | As above, permanent | Bus clear fails | FAULT: no keep-alive pulse, so OE goes HIGH (lamps dark with source wiring), servo power off, frog dead. Report FAULT on CAN, or the heartbeat stops | 3, 4 |
| A Wire call blocks (timeout not set) | `loop()` stops; keep-alive stops; watchdog resets the node | WDRF in MCUSR | Call `Wire.setWireTimeout(10000, true)` first in `setup()`. The longest 32-byte write is 33 x 9 bits at 100 kHz = 2.97 ms (computed). Pulse the keep-alive only from `loop()` | 3, 4 |
| Timeout fires and firmware ignores it (**the unsafe case**) | Loop keeps pulsing the keep-alive while the aspect and relays are stale | None | Check every return code and the flag. On any failure, stop the keep-alive pulse, stop feeding the watchdog and report FAULT. Feed the watchdog only after a pass in which every I2C and CAN check succeeded | 3, 4 |
| Brown-out | Stock fuse 0xFD gives BOD 2.7 V. 7810D rates 16 MHz only at 4.5 V to 5.5 V; the commercial ATmega328P datasheet was not read. Expander registers survive or corrupt (PCA9685 resets only below 0.2 V, MCP23017 only at VSS) | BORF; read-back mismatch | BOD 4.3 V (extended fuse 0xFC). BOD can trip anywhere from 4.0 V to 4.6 V, so bench-check that the 5 V rail does not sag below 4.6 V under relay load. After any reset, rewrite and read back every expander register | 3 |
| Noise corrupts a write (servo or coils) | Wrong lamp (possibly proceed) or wrong relay until the next refresh. A flipped IOCON.BANK remaps the MCP23017 registers | Read-back mismatch | 100 kHz; flyback diodes; bus kept on the board. Read back after each write. Rewrite and verify IOCON, MODE1 and MODE2 every 100 ms (est.) | 6, 1 |
| Dead MCP23017 (NACK) | Contacts unreadable, relays stuck | Code 2 or 3 | UNKNOWN (D-001). Stop the keep-alive so the frog-enable coil drops | 1, 4 |
| Dead PCA9685 (NACK) | Cannot force red | Code 2 or 3 | Stop the keep-alive so OE goes HIGH: dark with source wiring only | 4, 6 |
| Points move while the bus is hung | Stale route relay: wrong frog polarity, then a short | MCP23017 INT on D4 (driven by the chip; needs a running loop) | INT edge with I2C unhealthy = UNKNOWN. **Required:** the route relay coil switched by a throwbar contact, and the frog-enable coil fed from the keep-alive output through a position-proving contact and the MCP23017 transistor in series. D-328 requires that a mismatched pair "cannot short", and layer 5 says each frog relay "switches from its own points". The owner should confirm this against D-328's "driven by an MCP23017" | 1, 2, 4, 5 |
| Nano in reset or bootloader; OE pulled low on the board | Last aspect shown | None | Pull OE up to 5 V with a resistor stronger than the board's pull-down (value from the schematic). Pull OE LOW only through two series N-MOSFETs, gated by the keep-alive output and by D7 (D7 with a pull-down) | 4, 6 |
| Sink-wired lamps | All lit at POR and on OE HIGH | Bench | Source wiring (section 2) | 4, 6 |
| MCP23017 not reset with the Nano | Relays keep their state through the reset | None | MCP23017 RESET on A3 with a pull-down; a pull-down on each relay driver input (so high impedance means off) | 4 |
| Heartbeat sent from a timer ISR | CAN shows the node alive while `loop()` is hung | None | Send the heartbeat from `loop()` only, with an I2C health bit and a sequence count | 3 |
| Watchdog reset loop | Repeated resets; safe but silent | Pi sees no heartbeat: UNKNOWN | Optiboot ("ATmega328P" board setting; unverified here). Clear MCUSR and disable the watchdog in an `.init3` function, before C++ constructors and `setup()` (est.: after a watchdog reset the prescaler may default to 16 ms; WDTCSR initial value not read). Boot lock after N consecutive resets | 3 |
| Servo pulse after a reset | The 1500 µs constructor default drives the points toward mid-travel (D-204) | Contacts read MOVING | Global `Servo` object; call `writeMicroseconds(sensed end)` before `attach()`. Do not use `write(angle)` before `attach()`: it clamps against min and max, which only `attach()` sets. Attach only after the contacts prove a position. Servo power stays off until the keep-alive runs | 3 (D-204) |
| PCA9685 power cycle used as a bus clear | Needed, because the chip has no reset pin | n/a | Switch the board's VCC (est.). Back-feeding through SDA and SCL (the other pull-ups, the Nano's internal pull-ups) can keep VDD above 0.2 V and stop a POR (est.). Release SDA and SCL as inputs with pull-ups off while VCC is off | 3 |
| I2C extended off the board | Capacitance, noise, ground offsets (D-327) | Errors | Keep both expanders in the hut (D-250); run only lamp wires out. If a run is unavoidable, a buffer or isolator (P82B96, PCA9615, ISO1540; unverified) | 3 |

Keep-alive hold time is about 100 ms and the watchdog period about 250 ms (est.). The keep-alive must drop before the watchdog fires.

**Residual risk after the mitigations.**
1. A corrupted write can show a wrong lamp, including proceed, until the next read-back: milliseconds after each write, or up to one refresh period (about 100 ms, est.) for a silent register flip. I2C has no CRC.
2. A fault in the keep-alive or OE-gate hardware itself, such as a MOSFET that fails short, defeats layer 4. The bench test must cover it.
3. With the hardware frog path, I2C no longer decides frog polarity. Without it, a stale route relay can short the frog for up to the keep-alive hold time. That is not acceptable under D-328.

No mitigation relies on timing separation between trains, so there is no conflict with D-222. The keep-alive and watchdog times are hardware timeouts.

**Bench tests (layer 8, no track power).**
1. Hold SDA LOW, then SCL LOW. The keep-alive stops, OE goes HIGH, the lamps are dark, servo power is off, the frog-enable relay is open, and the heartbeat stops or reports FAULT.
2. Reset the Nano during a PCA9685 burst. The bus clear recovers the bus, and the node rewrites and reads back every register before it pulses the keep-alive.
3. Run firmware with the timeout disabled, then with the flag ignored. The hardware still forces the safe state.
4. Remove the PCA9685, then the MCP23017. The node reports FAULT or UNKNOWN and the lamps are dark.
5. Ramp the 5 V rail down to 4.0 V and back. BOD resets the Nano between 4.0 V and 4.6 V, and the node re-verifies expander state.
6. Hold the Nano in reset. OE stays HIGH against the board's pull-down, MCP23017 RESET is LOW, the relays are off and the lamps are dark.
7. Cold power-up as wired. Every lamp is dark, then shows red only after a fresh aspect (D-320).
8. Move the points by hand with the bus held. The frog stays dead or follows the points, and never stays live at the wrong polarity.
9. Trigger 10 watchdog resets in a row. There is no loop, the boot lock engages, the servo never moves, and the Pi marks the turnout UNKNOWN each time.
10. Run the servo and both relay coils continuously with error counters logged. The result must be zero read-back mismatches.
11. Ramp the PCA9685 VCC off with the bus pulled up. Measure VDD and confirm it falls below 0.2 V.

## 4. CAN on Cat5e or Cat6

**Conditions:**
1. An isolated transceiver at every node (TI ISO1042 with a B0505S).
2. A daisy chain with terminators only at the two physical ends.
3. The 12 V supply on its own cable, not on pins 7 and 8.
4. A RAM bench check.

**Command path.** Under D-228, commands start on the CSB1 and reach the node as DCC accessory packets *or through a CSB1-side bridge*, and CAN is used for feedback. While throws and aspects come as DCC packets (D-320), a CAN fault can only remove a "lined" confirmation. If a CSB1-side bridge over CAN is chosen later, CAN becomes a command path, and that claim must be re-examined. D-207's wording ("reach the nodes over CAN") predates D-228.

**Hardware.**
- No pin conflict: SPI is on D10 to D13 and I2C on A4 and A5 (`pins_arduino.h`, unverified here).
- SPI cannot be stalled by the slave, because the Nano drives the clock (est.). An MCP2515 fault shows as bad register reads, so read back a configuration register each loop.
- The CAN ISR only sets a flag; all SPI traffic stays in `loop()` (est.).
- **ISO1042:** VCC1 1.71 V to 5.5 V; VCC2 4.5 V to 5.5 V; ±30 V common mode; ±70 V DC bus fault protection; ±16 kV HBM on the bus pins; VIOWM 1060 Vrms; TXD dominant time-out 1.2 ms to 3.8 ms (verified).
- **TJA1050 modules:** bench use only, since they are not isolated. Their fault tolerance was not read.
- **SN65HVD230:** 3.3 V supply, −2 V to 7 V common mode (verified). Not recommended on a 5 V node.
- **MCP2515:** SPI 10 MHz; 2.7 V to 5.5 V; 5 mA typical; 2 receive and 3 transmit buffers (verified). The library clock must match the module crystal (8 MHz common; unverified). The autowp library API for error flags and counters is unverified here.

**Cable and topology.**

| Item | Figure | Source |
|---|---|---|
| Cat5e | 100 ± 15 ohm, 24 AWG, 93.8 ohm/km | Belden (unverified here) |
| Cable on 120 ohm terminators | Reflection coefficient (120 − 100)/(120 + 100) = 0.09 (computed). S-9.7.1.1 section 3 accepts Cat-3 or better UTP, "specifically" Cat5e; section 5 sets 125 kbit/s | NMRA S-9.7.1.1 (verified) |
| Bit rate against length | 1 Mbit/s 40 m; 500 kbit/s 100 m; 250 kbit/s 200 m; 100 kbit/s 500 m; 50 kbit/s 1000 m | TI SLLA270 Table 1 (verified) |
| LCC segment | 300 m, less 6 m per node, less twice each stub; at least 30 cm between nodes; about 48 nodes | TN-9.7.1.1 (verified) |
| Stubs | 0.3 m at 1 Mbit/s (ISO 11898); 1.67 m worked example | SLLA270 4.1, 4.8 (verified) |
| Termination | 120 ohm at each end, never on a node; split form 2 x 60 ohm with 4.7 nF | SLLA270 4.1, 4.5 (verified) |
| RJ45 (T568B colours) | 1 CAN_H white/orange; 2 CAN_L orange (one pair); 3 CAN_GND white/green; 6 CAN_SHIELD green (one pair; the node joins 3 and 6); 4 ALT_L, 5 ALT_H; 7 PWR_NEG, 8 PWR_POS | S-9.7.1.1 section 4 (verified) |
| Pass-through | Conductors 1, 2, 3, 6 and 7 in parallel on all of a node's jacks; 4 and 5 each in parallel; 8 in parallel if the node does not supply power. Wiring rated at least 1 A | S-9.7.1.1 section 4 (verified) |
| ALT_L and ALT_H | Alternate uses; the approved use is a DCC signal (S-9.1.2) | S-9.7.1.1 section 6 |

- **Bit rate: 125 kbit/s.**
  - The hut-to-hut cable is estimated at 45 m to 80 m. At 80 m the LCC rule allows (300 − 80)/6 = 36 nodes (computed).
  - Bus load is about 1 ms to 1.2 ms per 8-byte frame. 36 nodes at 4 frames/s each load the bus to about 15 % (est.).
  - Track lengths of about 30 m and about 52 m (D-224) are unverified here.
- **Topology:** a linear chain, with two jacks per node wired in parallel. Plug-in terminators at the two ends. Remove the 120 ohm jumper on every MCP2515 module. No star wiring. Use straight-through leads only: a lead with T568A at one end and T568B at the other moves CAN_H and CAN_L to the wrong pins and the bus fails, which is safe.
- **KITT-specific:**
  - Do not join pin 7 to pins 3 and 6, which S-9.7.1.1 permits. Joining them would tie the CAN island to the 12 V return (D-327).
  - Leave pins 4 and 5 unconnected. A DCC signal on the cable would bring a rail-referenced signal into the isolated island (est.).
- **12 V on pins 7 and 8: no.**
  - S-9.7.1.1 section 7: a node that supplies cable power gives 9 V to 15 V at no more than 500 mA. Section 8: a node draws no more than 500 mA at 7.5 V to 15 V.
  - Node demand at 12 V (computed from the 5 V figures, 90 % regulator efficiency est., servo idle current taken as zero):

    | Node | Peak | Normal (one lamp per head) |
    |---|---|---|
    | Single, 1 IR pair | 0.61 A | 0.25 A |
    | Single, 3 IR pairs | 0.65 A | 0.29 A |
    | Pair, 3 IR pairs each | 1.19 A | 0.46 A |

  - One pair has a loop resistance of 0.188 ohm/m. A single 3-IR node at peak over 10 m drops 0.65 A x 1.88 ohm = 1.2 V, which is 10 % of 12 V (computed).
  - Run the 12 V on its own cable, fused per branch, with the wire sized from a voltage-drop calculation.
- **Isolation (D-327):**
  - CAN_GND joins only the isolated side 2 of each node and the gateway's isolated side, so the CAN pair forms an isolated island.
  - Without isolation, 12 V return current would share the 24 AWG CAN_GND conductors.
  - SLLA270 4.4: ground the network at a single point.
- **Labelling:** mark every jack and lead "CAN, NOT ETHERNET", and keep CAN off switches and PoE.
  - The ISO1042 bus pins tolerate ±70 V DC.
  - A standard PoE source supplies at least 44 V (TI SLVA225, unverified here).
  - A ringing telephone line can reach 100 V (TN-9.7.1.1, verified).
- **ISO1042 stock** (0 in stock, 1,000 due 2027-02-02, as recorded 2026-12-19): unverified; recheck before ordering.

**Fail-safe behaviour.**

| Fault | Bus effect | Node and command side |
|---|---|---|
| Node goes bus-off (TEC above 255) | The MCP2515 recovers on its own after 128 x 11 recessive bits = 1408 bit times = 11.3 ms at 125 kbit/s (DS20001801J 6.7; computed) | Read EFLG TXBO each loop and report a bus-off count. Repeated bus-off = lost link: UNKNOWN, UNLATCH, signals at stop |
| Transmitter stuck dominant | ISO1042 releases the bus after 1.2 ms to 3.8 ms if the fault is on TXD. A fault inside the transceiver's driver is not covered (est.) | As above for that node |
| Node floods the bus with high-priority frames | Lower priorities starve | Firmware rate limit; the gateway heartbeat gets the highest priority; the Pi alarms on frame rate. Worst case the whole layout stops |
| Cable cut | Two segments, each with one terminator | Cut-off nodes lose the gateway heartbeat: force signals to stop and refuse throws (owner decision). UNKNOWN, no latch |
| CAN_H or CAN_L open, or H shorted to L | Errors on the whole bus | Every node UNKNOWN; the layout stops |
| One terminator missing | 120 ohm instead of 60 ohm; may still run at 125 kbit/s on a short bus (est.) | Commissioning check: 60 ohm between pins 1 and 2 with the bus unpowered |

A lost link removes the latch (D-249), unknown counts as occupied or fouled (D-001), and the CSB1 sends no proceed aspect (D-320).

**Open points.**
1. Q-044 (CAN or RS-485) is deferred.
2. Node count and cable length on the full layout.
3. CAN island reference: floating or bled at the gateway.
4. Node behaviour on gateway heartbeat loss.
5. 12 V feeder wire size and fusing.
6. RAM bench check.
7. ISO1042 stock.
8. Owner decisions: more than one PCA9685 per controller (D-320), and the hardware frog path (D-328).

## Adversarial check

| # | Was | Now | Source |
|---|---|---|---|
| 1 | Rp(min) = (5 V − 0.4 V)/3 mA = 1.53 kohm; six 10 kohm boards acceptable | 1.7 kohm (VDD 5.5 V); six boards (1.67 kohm) too low, five maximum | UM10204 Rev. 7.0, 7.2.4 |
| 2 | GPA7 and GPB7 output-only: secondary source (budget draft) vs "read" (I2C draft) | Verified in DS20001952D (June 2022), Features and Table 2-1 | Microchip DS20001952D |
| 3 | 1500 µs default "set when the servo is attached"; "call `write()` before `attach()`" | Set in the constructor. `write(angle)` before `attach()` clamps against min and max that only `attach()` sets; use `writeMicroseconds()` | Servo `src/avr/Servo.cpp` |
| 4 | Wire timeout 10 ms (I2C draft) vs 25 ms (CAN draft) | One value: 10 ms; worst 32-byte write 2.97 ms at 100 kHz (computed). 25 ms is the `Wire.h` default argument | `Wire.h`, `Wire.cpp` |
| 5 | CAN draft: lamps go dark through OE on D7 | Dark only with source wiring, and OE must be gated by the keep-alive in hardware. Sink wiring lights all lamps on OE HIGH. This also qualifies D-329 layer 4 | PCA9685 Rev. 4 Table 11, 7.5 |
| 6 | Sink alternative: dark "until firmware writes OUTNE = 1X" | OUTNE = 01 also works; either is lost at every PCA9685 POR | Rev. 4 Table 11 |
| 7 | "CAN cannot move anything" (D-228) | True only while commands go as DCC packets; D-228 also allows a CSB1-side bridge | decisions.md D-228, D-207 |
| 8 | CAN draft: extra receivers on A1 and A3; budget draft: D8 and A1, with A3 as RESET | One allocation: D5, D8, A1, with A3 as MCP23017 RESET; 18 of 18, no pin used twice | Pin count, part A table |
| 9 | Pair node: MCP23017 RESET loss not stated | No RESET pin in the pair node; the A6 and A7 analog-read option added (est.) | Pin count |
| 10 | Residual risk: frog short for up to the hold time, accepted because the district trips | Not acceptable: D-328 says a mismatched pair "cannot short"; q033 layer 5 says the relay switches from its own points. Hardware frog path required, owner to confirm | decisions.md D-328; q033 layer 5 |
| 11 | Servo-after-reset row mapped to "D-204, 7" | Layer 3 (its text: after any reset nothing moves, D-204) | q033-failsafe layer 3 |
| 12 | Brown-out at 16 MHz "not verified" | 7810D (automotive) rates 16 MHz at 4.5 V to 5.5 V; BOD 4.3 V setting spans 4.0 V to 4.6 V; BOD 2.7 V setting spans 2.5 V to 2.9 V. 7810D is the automotive part, not the Nano's; the commercial datasheet was not read | 7810D features, BODLEVEL table |
| 13 | Pair node supply not checked against the regulator | 1.16 A on a 1.2 A derated limit (computed); no lamp headroom | Part A section 2 figures |
| 14 | 12 V drop example used 0.61 A | Owner's 3-IR case is 0.65 A: 1.2 V, 10 % over 10 m. Pair normal at 3 IR pairs added: 0.46 A | Computed |
| 15 | PCA9685 source current not checked against chip limits | Table 13 gives no IDD maximum; 130 mW against Ptot 400 mW (computed); VOH at least 4.0 V at 10 mA | Rev. 4 Tables 13, 14 |
| 16 | 10 mA per source-wired lamp assumed | The board's 220 ohm alone may allow about 11 mA on a red LED (est.); size an added resistor | Adafruit pinouts; est. |
| 17 | Modulated receiver: CAN INT moves to A3 | That conflicts with MCP23017 RESET on A3; alternatives listed (est.) | Pin count |
| 18 | PCA9685 power cycle as the stuck-bus fallback, no caveat | Back-feeding through SDA and SCL can keep VDD above 0.2 V (est.); bench test 11 added | Rev. 4, 7.5; est. |
| 19 | Clear WDRF and WDE "first in `setup()`" | Clear in `.init3`, before constructors; post-reset prescaler unverified | 7810D watchdog note; est. |
| 20 | LCC cable power "intended for a source less than 6 m away" | Not found in S-9.7.1.1 sections 7 and 8 or in TN-9.7.1.1; removed. Section 7: 9 V to 15 V, 500 mA maximum. Section 8: 7.5 V to 15 V, 500 mA maximum | S-9.7.1.1 |
| 21 | Pins 4 and 5 "reserved" | ALT_L and ALT_H, approved for a DCC signal (S-9.1.2); keep them unconnected in KITT | S-9.7.1.1 section 6 |
| 22 | Pin 7 not discussed | The standard requires 7 in parallel through the node and permits tying it to 3 and 6; KITT must not tie them (D-327) | S-9.7.1.1 section 4 |
| 23 | MCP2515 bus-off recovery | Confirmed: automatic after 128 x 11 bit times; 11.3 ms (computed) | DS20001801J 6.7 |
| 24 | Wire facts (timeout default 0, return codes 0 to 5, reset behaviour, no bus clear, `WIRE_HAS_TIMEOUT` absent, `BUFFER_LENGTH` 32) | Confirmed | `Wire.h`, `Wire.cpp`, `twi.c` (master) |
| 25 | PCA9685 figures (16 channels, 62 per bus, 25 mA, 10 mA source, 400 mA, 400 mW, 24 Hz to 1526 Hz, POR below 0.2 V, SWRST, OE and OUTNE) | Confirmed | PCA9685 Rev. 4 |
| 26 | ISO1042, SLLA270, TN-9.7.1.1 (300 m, 6 m per node, 30 cm, 48 nodes, 100 V telephone), ATmega328P 40 mA and 200 mA, PCINT and OC2B mapping, UM10204 bus clear wording, MCP23017 TRSTL, TIOZ, VPOR and 0.05 V/ms | Confirmed | Datasheets as listed |
| 27 | Sums: 0.61 A, 0.71 A, 1.19 A, 0.96 A, 12 V table, 0.188 ohm/m, reflection 0.09, 36 nodes | Recomputed; correct | Computed |
| 28 | Belden Cat5e figures, TI SSZT530 and SLVA225 PoE figures, autowp API, `pins_arduino.h`, the 1.8.3 release, Optiboot naming in `boards.txt`, ISO1042 stock, D-224 lengths, Adafruit OE pull-down value | Not rechecked; marked unverified | n/a |
