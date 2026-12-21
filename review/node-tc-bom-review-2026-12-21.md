# Ron X review: BOM for 4 Nano turnout controllers

Reviewed 03:0x UTC 2026-12-21 (20:0x Vancouver 2026-12-20, UTC-7) against `review/node-tc-bom-4-turnouts-2026-12-21.md` (Bassam, 510b679), D-395, D-397, D-403, D-404. Research only; nothing bought (D-215). The owner places the orders (D-403).

## Prices

Every line total and every seller subtotal recomputed: all correct. Total $996.48 CAD before tax, duty and shipping; $527.34 CAD read on a seller page 2026-12-20, $469.14 CAD estimated or from repo figures.

## Findings

1. **Frog relays (line 8): settled 03:0x UTC, see 'Frog relay' below: Omron G2R-1-E DC5, one pole each, 10 at $101.21 CAD.** Was held: D-395 and D-403 require frog relays rated for a 5 A district short. The CSB1's software trip is about 5 A (4,998 mA in the old lap logs), but its DRV8874 hardware trip is 6 A minimum, 10 A typical (`hardware/parts/ex-csb1.toml`). The Omron G2R-2 has 5 A contacts, below the current a short can drive through it before the hardware trips. Use a relay with 10 A or more on its contacts. If one pole is enough for the frog, a single-pole relay such as the Omron G2R-1-E (16 A) fits; Bassam confirms the pole count D-397 needs and the stock. The G2R-2 is also short of stock (8 of 10).
2. **Lines 13 and 14: hold.** The IR receiver and the keep-alive part are not chosen (D-395 settles the keep-alive at the bench). Order them once chosen.
3. **Missing line: SMD adapters.** The ISO1042BDWR (SOIC-16 wide) and the R1SX-0505 (SMD) need adapter boards for perfboard; the BOM notes this but has no line. Add 5 SOIC-16W adapters and 5 for the R1SX (estimate about $15 CAD).
4. **Missing line: a fuse per node.** Each node takes 12 V from the shared supply. A blade fuse holder on each node's 12 V feed limits a fault to one node. Q-012's 'a fuse per low-voltage branch' is still open, so this is advice, about $3 CAD per node.
5. **Supply check.** The GST40A12-P1J gives 3.33 A at 12 V. Four regulators at their 1.5 A rating draw about 2.8 A from 12 V (at about 90 % efficiency), within the supply; normal load is far less. Confirm the cUL listing on the datasheet before ordering (D-327).
6. **Genuine or clone Nano (line 1).** Genuine Arduino A000005 is $193.40 CAD for 5; clones about $65.70 CAD (repo figure, unverified). This is the owner's spending choice; either works for the design.
7. **Pi-side USB isolator (line 25)** is a third isolator (gateway to Pi), not one of D-327's two (CSB1 to Pi, Pi to Mega). Not counted twice.
8. **Relay drivers (line 9).** A 2N7000 drives a 5 V Omron coil (about 106 mA) with about 0.5 V drop at 4.5 V gate drive; the coil still sees about 4.4 V against a 3.5 V pick-up. Adequate.

## Order list by seller (lines held under findings 1 and 2 left out)

- **DigiKey.ca:** lines 1, 2, 4, 5, 6, 9, 12, 17, 19 (read 2026-12-20, $418.34 CAD), the CAN controller line 26 (5 x MCP2515-I/P, 5 x ABL-8.000MHZ-B2 crystal, 10 x 22 pF C0G capacitor, read 2026-12-20, $28.20 CAD), the frog relays (10 x G2R-1-E DC5, $101.21 CAD, read 2026-12-20), plus lines 10, 11, 15, 16, 18, 21 and the adapters (estimates, about $167 CAD). About $715 CAD.
- **PiShop.ca:** line 3 (5 x PCA9685, Adafruit 815) and line 7 (5 servos): $133.00 CAD, unverified.
- **Amazon.ca:** lines 22 to 25 (Cat5e, SH-C30G gateway, RJ45 breakout, USB isolator board): $138.84 CAD, unverified.
- **Later, once chosen:** IR receivers (15), keep-alive parts (5), fuse holders if wanted.

About $986 CAD now before tax and shipping (updated with the relays and the CAN controller line, $28.20 CAD). Ron accepts one pole per relay; if BD-FLOW's #147 frog design needs both rails switched, the relay changes before ordering. Read each seller's ship date at checkout and record it: D-404 sets the build order from those dates.

## Frog relay (Bassam, 2026-12-21)

**Pole count: one pole each.** D-397 addition 1 says "the frog route relay follows the point contacts directly in hardware, not through the MCP23017". D-395 puts the frog "on a position relay plus a keep-alive frog-enable relay". A frog has one feed, and one pole switches one frog feed. The route relay needs one changeover pole (the frog feed to one rail or the other). The frog-enable relay needs one pole (the frog feed opened when the keep-alive drops). Neither needs a second pole, so the 2-pole G2R-2 is not required. If the BD-FLOW (PR #147) design switches both rails to the frog, or isolates the frog from both rails, a second pole is needed; that is not stated in D-395 or D-397.

**Chosen part: Omron G2R-1-E DC5**, DigiKey.ca 39-G2R-1-EDC5-ND, read 2026-12-20 (DigiKey.ca product page, the date is the day of the read per the BOM's other lines).

- Contacts: 16 A, SPDT (1 Form C). This is above the 10 A typical DRV8874 hardware trip, and above the 6 A minimum.
- Coil: 5 V, 47 ohm, 106 mA at 5 V (about 0.53 W).
- Price: $11.36 CAD at 1, $10.12 CAD each at 10 ($101.21 CAD for 10).
- Stock: 3,200 listed as factory stock, plus 100 expected 2026-12-24. This removes the 8 of 10 shortage on line 8.

**Cost change against line 8:** 10 x $10.90 CAD = $109.00 CAD becomes 10 x $10.12 CAD = $101.21 CAD, a saving of $7.79 CAD. The quantity stays at 10 (route relay and enable relay on each of 5 nodes), so finding 1 on line 8 is cleared if the owner accepts one pole per relay.

**Coil current and the driver.** 106 mA is far above the 20 mA a Nano pin gives, so a driver is required. The line 9 2N7000TA (200 mA continuous rating) can switch one coil, with a flyback diode across each coil (add a 1N4148 or similar to the BOM if not already there). Per node the two coils draw up to 212 mA at 5 V. Feed the coils from the 5 V supply rail, not the Nano's onboard regulator. Per D-397, the route relay driver gate is wired from the point contacts, not from the Nano or the MCP23017; the enable relay driver follows the keep-alive.

**Unverified:**
1. The 3,200 figure is labelled factory stock on the page; DigiKey's own on-hand count was not separated. Lead time is not read.
2. The 16 A rating is the page's; the datasheet's rating at 5 V DC, and its rating on a DC load, were not read. A DC short at the trip level is a harder duty than the resistive AC rating; check the datasheet DC rating against 10 A before ordering.
3. Whether one pole is enough depends on the BD-FLOW frog wiring (see pole count).
4. The 2N7000TA at 106 mA per coil was not checked against its datasheet (on-resistance at 5 V gate drive).
5. Currency is CAD per the page; the quantity price was read from one page fetch.
