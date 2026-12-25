# Notes: 50-turnout.html

Sources: TO = review/drafts/test-oval-2026-12-24/test-oval-system.md; FC = review/full-size-connections-fable-2026-12-25.md.

## Draft 3
Language revised on page 1 and on the pictures turnout-overview, turnout-moved, turnout-hut, turnout-hut-wires. Block lights belong to another job.

Added or changed in substance:
- Page 1: the command station issues the turnout command, the main computer selects the route (was: "the main computer sends the order"): D-228, and the sequence on the hut page.
- Page 1: a spring in the turnout holds the points: D-579, TO 7.5.
- Page 1: the detection gap must be measured and resolved during commissioning, before unattended operation: host's attendance rule of 2026-12-25; gap to be measured: TO 7.5 and U-45. No solution is designed.
- Move time approximately 1 s is an assumption: TO 7.5 and U-23.
- Keep-alive 0.1 s is a design value, part values not set: TO item 33, U-27.
- Undervoltage threshold 4.55 V typical, datasheet: TO item 33a.
- 5 V supply limits at 2.5 to 5.0 A, datasheet: TO 4.3.
- Servo supply: other loads 0.5 A = 0.24 + 0.212 + 0.05 A, calculated: TO 4.3. The street lamps and a second block are not in that sum (FC H30). The 0.9 A threshold stays as printed (FC); TO gives 1.00 A as the limit.
- 27 m of 16 AWG: 8 % voltage drop at 1.34 A, calculated: FC item 12.
- Hut footer: 16 plugs required, 15 drawn, 10 mm slot too narrow to grip: FC H27.
- 58 of 68 pins: pin count on paper, FC H23.

Open:
- The hut needs a fifth id strap for more than 15 nodes (FC H19) and light 5 feed: not shown on these pages.
- Depth of the controller stack, 40 of 44 mm: not verified (FC H24).

### Draft 3, checker, 2026-12-25
- Hut footer: "Not feasible as drawn" (plugs) is now "Revision required": FC H27 rates it "possible with change", so it is not one of the 9 not feasible.
- Servo supply: the 0.5 A of other loads is stated as calculated without street lamps (FC H30).
- "CAN bus" is "CAN network" as on the RFID page; DCC, CAN, relay, polarity and servo explained at first use (STYLE rule 10).
- Block lights: "prototype trackside equipment" is "full-size trackside equipment" (prototype misleads engineers).
