# Sources, page 408 One Controller for Two Turnouts

Fact sheet: rev100/facts/B-turnouts.md (row ids). TOS = test-oval system draft (marked do not build). OBN = oval-B-node.md backup draft. LHD = lift-and-hatch-design-2026-12-25.md. HUT = host-question sheets hut2_part.html. FSC = full-size-connections-fable-2026-12-25.md (lead). TIL = review/turnout-interlock-2026-12-21.md.

| Fact on the page | Source |
|---|---|
| Decided: one controller per turnout, close pairs included; each turnout keeps its own controller and two confirmations | TL-61 (DEC D-387 L184) |
| Study: one Mega for both turnouts of a siding, with design, failure analysis and price; D-387 in force until the owners decide | TL-63 (DEC D-802 L599) |
| Study: Mega or Nano, per turnout against per pair; D-408 the working assumption | TL-62 (DEC D-539 L336) |
| Mega per turnout working assumption until the Phase 5 evaluation | TH-35; TC-20 (DEC D-408 L205) |
| 54 of 68 pins (TOS); 53, 56 with street lamps (OBN); 58 (LHD, HUT hut2): not settled | TL-24; TC-18 |
| Over 80 pins and too few reader ports (HUT hut2); about 83 of 68 and 3 serial ports, NOT POSSIBLE (FSC H33) | TL-65; TL-66 (FSC:138) |
| 3 readers on Serial 1 to 3 | TL-21 |
| Shared pair: both turnouts lost together, both UNKNOWN, all signals at Stop | TIL:375 (section 2.1, "Per pair" bullet) |
| Shared pair loses layer 5 independence (two confirmations from two controllers) | TL-64 (TIL:370-376, 396); DEC D-387 |
| Earlier analysis: a Mega can run 4 turnouts with direct I/O, before readers; lamps on a PCA9685 | TL-64; TIL:370 ("one PCA9685 per 16 lamps is still simpler") |
| Price comparison: not in the sources read; study result not known (coordinator) | TN-27 |
| Pin budget by function: D3, A12; D2, D50 to D53; D6, D9; D7; D8; D10, D25 to D27, D34 to D36; D28, D30, D31, D29; D32, D33, D11, D12; D37 to D48; D49, A0 to A2; D14 to D19; D20, D21; A8 to A11; total 54 of 68 | TL-01 to TL-23; TL-24 (TOS:459-489, 6.3 table) |
