# H6: Check everything that was connected during the fault (human task)

- State: open, nobody assigned (Q-016). Created 2026-12-19 from the owner's account of the fault (D-206).
- Blocked by: nothing for visual checks; any powered test needs the owner's yes in the session doing it, and powering anything on the layout waits for H2.
- Last checkpoint: 2026-12-19 (Ron)

## Items

| Item | Known state | Check before reuse |
|---|---|---|
| EX-CSB1 | burnt, replace (H3) | none; keep it for the record until H2 is closed |
| Raspberry Pi 5 | red LED only (H3); NVMe to recover (H1) | none beyond H1 |
| Arduino Mega 2560 | pin test passed 2026-12-16 (67 of 68) | re-flash (H4) |
| NCE BD20 | bench test passed 2026-12-16 | DCC test after power returns |
| Locomotive 6313 | on the track during the fault; untested | inspect, then test the decoder (for example on a programming track) once a command station is available; it may need replacing |
| Track and feeders | spark at the feeder connection to the CSB1 | inspect rails, joiners, feeders and the CSB1 terminal for burn or melt damage; continuity and isolation between the rails with everything disconnected |
| USB cables (CSB1 to Pi, Pi to Mega) | carried the fault path | inspect; replace if in doubt |
| Pi power supply and power bar | on the Pi's side of the path | inspect; record the make and model (Q-041) |
| EX-CSB1's own power supply (`psu_csb1`) | its barrel jack was unplugged during the fault (D-206), so it was probably not in the current path; it sat with the equipment that was | inspect the supply and its plug for damage; confirm its rating matches the replacement command station (H3, Q-047) before reuse |
| Genesys USB hub (Pi survey, M-16) | on the Pi side of the fault path if it was plugged in at the time (to confirm) | confirm whether it was connected; inspect; test on another computer before reuse |
| Logitech Unifying receiver (Pi peripherals, PR #113 and #114) | on the Pi side of the fault path if it was plugged in at the time (to confirm) | confirm whether it was connected; test on another computer before reuse |
| HDMI display (AVC VTF-6510) and its HDMI cable | connected to the Pi during the fault; the likely return path to earth | check whether its power cord is 3-prong (earthed); inspect the HDMI cable and the Pi's HDMI port for damage; test the display on another computer before reuse |

Not verified by Ron: any of the above on real hardware.
