# Products: test oval

Equipment on the 4' x 8' test oval, as of 2026-12-16, updated 2026-12-21 for the owner's decisions to
D-456. Part records with pin details are in [`hardware/parts/`](../../hardware/parts/). Nothing here is
powered before the power condition is met (D-215, as amended by D-451), and nothing is bought without the
owner's yes.

| Item | Role | Key ratings | Notes |
|---|---|---|---|
| Arduino Mega 2560 with sensor shield v1.3 (hut 0) | Reads the BD20 detectors; reports to the Pi over USB (its `/dev/serial/by-id/...` name, set in `KITT_MEGA_PORT`) | 5 V logic. Shield headers per pin: S (signal), V (5 V), G (ground) | Runs `firmware/arduino/kitt_mega`. Passed a full pin test on 2026-12-16 (see [incident record](incident-2026-12-15.md)). Stays on USB to the Pi, behind its isolator, and powers EPICAC (D-408) |
| NCE BD20 block detector | One per block: detects current in the block's red feeder | Current transformer. Trips at 8 mA with 1 turn through the hole, 4 mA with 2 turns. Terminals: 1 GND; 2 LOGIC (open collector, LOW = occupied); 3 output that switches to ground while detecting; 4 V+ (5 to 12 V) | Detects changing current only (the DCC square wave), not steady DC. The indicator LED is external: long leg to terminal 4, short leg through 330 Ω to 1 kΩ to terminal 3 |
| EX-CSB1 command stations, running DCC-EX (2) | Track power (DCC) and turnout commands: a command station and a booster, three power districts plus a programming track (D-440) | TO CONFIRM: output current rating of the replacement units | The only authority for track power and turnouts (D-228). Pi services authorize actions and never drive motors or servos directly. Two replacements approved (D-402), tag `CSB-01` kept (D-225). After a trip the district latches off and power returns only on a person's command (D-441) |
| Peco Electrofrog turnouts (4) | T1 to T4 | Live (power-routing) frog | **TO CONFIRM: SL-E88 or SL-E89** (the owner's list names SL-E88). Frog fed through the frog relays below; the factory link between the point blades and the frog is cut (check Peco's instructions for the model fitted first) |
| Turnout controller, Arduino Mega 2560 with sensor shield (4) | One per turnout, `MEGA-NODE-TC-01` to `-04` (D-408, D-444), in a box beside its turnout (D-456) | CAN: MCP2515 with an ISO1042-class isolated transceiver, Cat5e chain (D-397, D-408) | Moves the servo only after the IR foul check, proves the points by two end-of-travel contacts, switches the frog relays, drives the lamps through drivers (no PCA9685). Design D-395, D-397; a Mega version of the design comes first (D-447). Bought new, not yet ordered |
| IR foul sensors (one pair per turnout) | Foul check before any throw | Vishay TSSP4038 receiver, TSAL6200 emitter, 38 kHz modulated (D-416) | Unknown or broken reads FOULED (D-001, D-204) |
| Frog relays (two per turnout) | Route relay (SPDT): frog polarity from the sensed point position. Frog-enable relay (SPST, NO): frog live only while the controller's keep-alive runs | **TO CONFIRM:** contacts rated to take a 5 A district short until the command station trips (D-395), with the source of the rating | Route relay switched by the point contacts directly in hardware, not through an I2C expander (D-397). Replaces the timed relay of the first version of this page |
| 5 V, 5 A plug-in accessory supply | Servos, relay coils, turnout controller loads (TO CONFIRM per box) | 5 V DC, 5 A | Barrel-to-screw-terminal connector; no mains wiring. Certified plug-in products and one supply per job are still open (Q-012): TO CONFIRM |
| Raspberry Pi 5 | Runs the KITT services and KITT LINK; host for the command station and the hut 0 Mega over USB | TO CONFIRM: supply | Destroyed on 2026-12-15. Replacement approved (D-401), tag `PI-01` kept (D-225) |
| PN532 V3 RFID readers, 13.56 MHz (12) | Read loco tags, 2 per block, on the turnout controllers (D-409) | TO CONFIRM: interface and level shifting on a 5 V Mega | Replace the Grove 125 kHz reader, whose removal waits on the D-209 vote. Tentatively approved; evaluated in Phase 5 (D-410). Plain stickers on the locos, insulated by the owner's team (D-409) |
| USB isolators (required, D-327) | Between the command station and the Pi, and between the Pi and the hut 0 Mega | TO CONFIRM: model and USB speed | Power returns only when these are procured (D-451; Ron's reading, to confirm with the owner: fitted in line before power). Not fitted yet |
| GFCI (required for the full layout, D-331, D-451) | Mains feed for the layout supplies | TO CONFIRM: rating; a plug-in GFCI adapter or a receptacle (a receptacle is electrician work) | Not fitted or confirmed yet (D-436). Several switch-mode supplies on one GFCI may trip it without a fault, so the fitting is tested for that |

## Sources

- BD20 trip points and terminals: NCE BD20 manual, as recorded in
  [`hardware/parts/nce-bd20.toml`](../../hardware/parts/nce-bd20.toml).
- Turnout controller design: `review/turnout-interlock-2026-12-21.md` on the `coordination` branch
  (D-395, D-397).
