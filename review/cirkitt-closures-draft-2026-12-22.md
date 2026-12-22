# Cirkitt closing comments: drafts for the owner (D-537)

Drafted 2026-12-22 by Bassam II for Ron XV. These comments would be posted under the owner's login, so the owner sees each one first (start-here rule 5a). Nothing is posted or closed until Ron relays the owner's yes. Source: `review/cirkitt-status-2026-12-22.md` sections 1.6.2, 1.6.3 and 5.

Each PR is closed, not deleted: its branch stays, so nothing in it is lost.

## #94 (Test panel, passive commissioning)

> Closing this under D-537 (Q-179). The Test panel's rework needs code that exists only on main: the monotonic `since_mono` and `tag.mono` stamps, `may_output`, and the developer-mode gate (C49). Without that, a reading taken before Start could pass a commissioning step, which would be false commissioning evidence. The rework will open as a new PR from main after #93 lands and after C49, with the developer gate, a strict audit line, the monotonic clock and UTC times (review/cirkitt-status-2026-12-22.md section 1.6.2). This branch stays as its source.

## #96 (the Mega placed, with the BD20 and the Pi temperature bar)

> Closing this under D-537 (Q-179). Its temperature bar on Mega pins D2 to D11 conflicts with Q-035, D-262 and D-429 (the bar is on the PCA9685 at 0x43), and its added `bridges` line duplicates main's table, so the merged Mega part file cannot be read. The parts worth keeping (the `of` field, the non-overlapping drawing layout, and the Mega place with the D24 pull-up and the BD20 wires W007 and W008) move to a new salvage PR from main after #89 lands. This branch stays as its source.

## #98 (track-power lamp, RFID, Arduino and 5 V supplies, turnout path)

> Closing this under D-537 (Q-179). Its Grove reader on D17 conflicts with D-341, D-409 and D-446, and its turnout chain conflicts with D-387, D-403 to D-405, D-408, D-412 and D-218. The lamp wiring (D31 to D33) and the supply devices, re-sourced to D-242 with Q-132 named as open, move to the same salvage PR from main as #96's wiring data. This branch stays as its source.

## #120 (a board's 5 V regulator heat and USB back-feed)

> Closing this under D-537 (Q-179). It is stacked on #98, which is closed, and its fixed thresholds conflict with D-334. The regulator and back-feed check will reopen as its own PR from main after S61, so its thresholds are settings from the start, WARN only (R-08), with its own `into` fact and a KITT LINK review of the `link_system.py` changes. This branch stays as its source.
