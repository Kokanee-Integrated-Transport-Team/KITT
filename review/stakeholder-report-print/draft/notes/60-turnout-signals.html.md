# Notes for 60-turnout-signals.html and its pictures (and the block lights page of chapter 50)

DEC = KITT-coordination/decisions.md; SIG = review/drafts/host-questions-2026-12-25/signals.md; CHK = check-signals-track-electrics.md (same folder); CON = review/full-size-connections-fable-2026-12-25.md; CROR = KITT-cror-263/docs/cror-signals.md; OV = review/drafts/test-oval-2026-12-24/test-oval-system.md

## Draft 3

Language revised throughout ("set" of lights is now "head"). Added or changed in substance:

| Statement | Source |
|---|---|
| Rule names 405, 409, 411, 431, 435, 438, 439 listed; version January 28, 2025 | CROR 1.3 and Sources; DEC D-614 |
| CROR is a project requirement | DEC D-725 |
| A plate: red is an absolute stop (439, not 437) | CROR 1.3; SIG question 1 |
| Soldering at the bench, to avoid soldering on a ladder | SIG 2.5; no connector at the mast: DEC D-725 |
| 470 ohm preliminary; 4 to 6 mA per light, calculated with typical LED data | SIG 2.3 (6.3, 5.5, 3.8 mA; green LED voltage unverified); DEC D-735 |
| A conductor shorted to 0 V energizes its light, not detected | SIG 2.2, weak point P5-122 |
| 0.5 A light supply fuse planned, 0.25 A recommended for the 30 AWG conductors, load approximately 0.1 A | CON row 10 and H11. The review calls its wire ratings handbook values and could not find the project's own rule |
| Each green between two +5 V conductors, to reduce the risk of a false green | CHK A2 |
| Holding trains is a function of the control system | SIG 2.2 (D-670); unchanged in meaning |
| Block lights, second block: one output from the street lamp driver, 20-pin connector then full | CON H13 and row 16; replaces "its driver chips have enough free outputs" |
| Block lights: relay release set to 0.1 s | OV part 33 and U-27 (100 ms, set on the bench) |

Removed: "A higher AWG number is a thinner wire" (everyday explanation). No statement on these pages said that a delivery is watched.

Open: signals at the two wall hatches (CHK A1 item 4) are not on these pages.

### Draft 3, checker, 2026-12-25
- Restored from draft 2: the signals display the decisions of the control system. "Head" and "Arduino Mega" explained.
