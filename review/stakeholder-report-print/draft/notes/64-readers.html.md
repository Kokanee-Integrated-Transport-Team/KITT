# Notes for 64-readers.html (pictures rfid.png and rfid2.png)

## Draft 3
Pages: signal-parts/rfid_part.html, rfid2_part.html, build_rfid.py. FACT = report/facts/RFID.md.
- 13.56 MHz, PN532, fixed serial number, CAN sent three times: D-409, D-446, FACT.
- 0.18 A per reader, calculated: FACT (0.181 A from chip figures). 0.75 A fuse: FACT.
- Published read range 50 to 70 mm, free air: FACT (guide of the Elechouse board; it is not known if the ordered boards are the same design).
- Tag to antenna distances: calculated from layer thicknesses, FACT, plus the cover.
- Reader at a lift: was "connects to the small controller planned at that lift", now "needs a controller, proposed but not yet designed" (D-746 and full-size-connections-fable row 1: no controller exists, the lift board cannot take the reader).
- 28 AWG fails because the 0.75 A fuse does not protect it; 26 AWG is the thinnest that passes: D-742.
- 33 mm: read from the drawing. 50 mm: no source found, so it is called preliminary. Reason (coupled noise) is engineering reasoning.
- No metal or carbon in the cover, "both weaken the antenna field": FACT (metal weakens the read); carbon is engineering reasoning.
- Cork reasons: same as draft 2, reworded; general knowledge, not tested here.
- Option B recommended because the cable can be serviced without disturbing the track: from the comparison table.

### Draft 3, checker, 2026-12-25
- 25 mm (1 in) is again called an estimate, as in draft 2 (it is the upper car distance including the cover). "Acceptance criterion ... a reliable read" removed: no source sets that criterion.
