# Sources, page 406 Frog Relays and Points Proving

Fact sheet: rev100/facts/B-turnouts.md (row ids). TOS = review/drafts/test-oval-2026-12-24/test-oval-system.md section 6.4 (draft, marked do not build). FHC = review/hardware-check-2026-12-25/hut.md (lead; quoted as its finding).

| Fact on the page | Source |
|---|---|
| +5 V accessory, behind K-KA, 0.5 A contact-feed fuse, to SW-N common | TP-18; TOS:499 |
| SW-N pressed at the normal end, SW-R at the reverse end; change-over | TH-14 (TOS:495) |
| A = SW-N NO + SW-R NC; to D30; 10 kohm to 0 V | TL-14 (TOS:500) |
| B = SW-N NC + SW-R NO; to D31; K-RT gate; 10 kohm to 0 V | TL-15 (TOS:501) |
| X = SW-R common; D28; 100 ohm 1 W to 0 V; high side of K-FE and K-RT coils | TL-12; TH-16 (TOS:502) |
| K-FE coil: X to coil MOSFET, gate D8, to 0 V; K-RT coil: X to coil MOSFET, gate wire B; flyback diode per coil | TOS:503-504; TP-16, TP-17; TH-23 |
| Wire B drives K-RT in hardware, no program | TP-17; TP-33 (DEC D-397 L194) |
| Coil MOSFET part not selected | TH-22 (U-41); TC-11 |
| Frog: red (inner) rail to K-RT NC, black (outer) rail to K-RT NO, K-RT COM to K-FE NO, K-FE COM to frog; 15 V DCC | TOS:505; TP-15 |
| Truth table (normal, reverse, travel, both pressed, K-KA open) | TL-16 (TOS:507-513) |
| A and B shorted: X high both ways; K-RT could take the wrong polarity; only firmware protects (drop D8 on A and B both high); bench test | TF-07 (TOS:861, U-28) |
| K-RT does not pull in at reverse: frog fed main polarity, wheel shorts the track output, trip not derailment; no proof K-RT pulled in | TF-35 (FHC:690, finding) |
| K-FE stuck closed or D8 stuck high: both relays could change over together, breaking current on K-RT | TF-14 (TOS:877) |
| K-KA contact welds: hung node keeps frog-enable as it was; D29 readback shows it at start-up | TF-13 (TOS:876) |
| Order: K-FE opens before the move, closes after the far end is proven | TS-03, TS-08, TS-11 |
| Frog relay must take a 5 A short until the command station trips; rating acceptance waits for the report | TH-26 (DEC D-395 L192; D-541 L338 item 7); TN-10 |
| G2R-1-E 16 A at 30 VDC resistive, UL/CSA 16 A 30 VDC NO contact only, older catalogue copy; NC rating not verified | TH-20 (PS omron-g2r-1-e-dc5:136-148) |
| Coil 5 V, 106 mA; must-operate 70 % (3.5 V) | TH-21; TP-20 |
| 4.28 V at the coil worst case; step 12 requires 4.0 V or more | TP-20 (TOS:519-528) |
| K-RT, K-FE Omron G2R-1-E DC5 | TH-19 |
| Two end-of-travel contacts: decided | TH-18 (DEC D-395 L192; D-204 L74) |
| This contact circuit is the newer draft, not decided | TC-24 |
| Frog polarity metered on each turnout before connection | TN-09; TOS (frog polarity rule after 6.4 table) |
