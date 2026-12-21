# Ron X review: BOM for 4 Nano turnout controllers

Reviewed 03:0x UTC 2026-12-21 (20:0x Vancouver 2026-12-20, UTC-7) against `review/node-tc-bom-4-turnouts-2026-12-21.md` (Bassam, 510b679), D-395, D-397, D-403, D-404. Research only; nothing bought (D-215). The owner places the orders (D-403).

## Prices

Every line total and every seller subtotal recomputed: all correct. Total $996.48 CAD before tax, duty and shipping; $527.34 CAD read on a seller page 2026-12-20, $469.14 CAD estimated or from repo figures.

## Findings

1. **Frog relays (line 8): hold.** D-395 and D-403 require frog relays rated for a 5 A district short. The CSB1's software trip is about 5 A (4,998 mA in the old lap logs), but its DRV8874 hardware trip is 6 A minimum, 10 A typical (`hardware/parts/ex-csb1.toml`). The Omron G2R-2 has 5 A contacts, below the current a short can drive through it before the hardware trips. Use a relay with 10 A or more on its contacts. If one pole is enough for the frog, a single-pole relay such as the Omron G2R-1-E (16 A) fits; Bassam confirms the pole count D-397 needs and the stock. The G2R-2 is also short of stock (8 of 10).
2. **Lines 13 and 14: hold.** The IR receiver and the keep-alive part are not chosen (D-395 settles the keep-alive at the bench). Order them once chosen.
3. **Missing line: SMD adapters.** The ISO1042BDWR (SOIC-16 wide) and the R1SX-0505 (SMD) need adapter boards for perfboard; the BOM notes this but has no line. Add 5 SOIC-16W adapters and 5 for the R1SX (estimate about $15 CAD).
4. **Missing line: a fuse per node.** Each node takes 12 V from the shared supply. A blade fuse holder on each node's 12 V feed limits a fault to one node. Q-012's 'a fuse per low-voltage branch' is still open, so this is advice, about $3 CAD per node.
5. **Supply check.** The GST40A12-P1J gives 3.33 A at 12 V. Four regulators at their 1.5 A rating draw about 2.8 A from 12 V (at about 90 % efficiency), within the supply; normal load is far less. Confirm the cUL listing on the datasheet before ordering (D-327).
6. **Genuine or clone Nano (line 1).** Genuine Arduino A000005 is $193.40 CAD for 5; clones about $65.70 CAD (repo figure, unverified). This is the owner's spending choice; either works for the design.
7. **Pi-side USB isolator (line 25)** is a third isolator (gateway to Pi), not one of D-327's two (CSB1 to Pi, Pi to Mega). Not counted twice.
8. **Relay drivers (line 9).** A 2N7000 drives a 5 V Omron coil (about 106 mA) with about 0.5 V drop at 4.5 V gate drive; the coil still sees about 4.4 V against a 3.5 V pick-up. Adequate.

## Order list by seller (lines held under findings 1 and 2 left out)

- **DigiKey.ca:** lines 1, 2, 4, 5, 6, 9, 12, 17, 19 (read 2026-12-20, $418.34 CAD without line 8), plus lines 10, 11, 15, 16, 18, 21 and the adapters (estimates, about $167 CAD). About $585 CAD.
- **PiShop.ca:** line 3 (5 x PCA9685, Adafruit 815) and line 7 (5 servos): $133.00 CAD, unverified.
- **Amazon.ca:** lines 22 to 25 (Cat5e, SH-C30G gateway, RJ45 breakout, USB isolator board): $138.84 CAD, unverified.
- **Later, once chosen:** frog relays (10), IR receivers (15), keep-alive parts (5), fuse holders if wanted.

About $857 CAD now before tax and shipping. Read each seller's ship date at checkout and record it: D-404 sets the build order from those dates.
