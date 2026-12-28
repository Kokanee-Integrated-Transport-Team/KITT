# 990-terms: sources

Fact sheets: `rev100/facts/<X>.md`. STYLE = `draft/STYLE.md`.

| Term | Source of the meaning as used |
|---|---|
| A, B | E 1.1 (place A loading lift); F 1.1 (B unloader and wall lift); D-739 cited in E 4.6 |
| AWG | STYLE rule 10 (AWG explained); task text (mm2 first) |
| BD20 | D H01 (current transformer, feeder through the hole) |
| Block | D 1.1; D H99 (unknown counts as occupied) |
| Booster | A H-02 (same board, booster version a firmware setting); A P-06 |
| CAN | STYLE rule 10 ("CAN network (one shared data cable)"); H L3 |
| Class 2 supply | A H-35, H-69 (Class 2, floating) |
| Command station | A H-01, H-05 |
| CROR | C F001, F002 |
| DCC | STYLE rule 10 ("DCC (power and commands on the same two rails)") |
| DCC-EX, EX-CSB1 | A 1.1; H 9.4 (CommandStation-EX) |
| DCC tap | A P-09; B TH-42 (6N137, 2 x 510 ohm, fuse) |
| Dead rail section | D H80 (both rails cut, two relays in series) |
| Dispatcher | H 5.3, 5.4 (dry run gate) |
| Dry run | H 5.3 ("plans and prints, sends nothing", D-814) |
| EST | A H-32 (track power stop button, enclosure) |
| EX-RAIL | A 4.2 (latches and handlers); H 9.4 |
| Force-guided relay | H 2.6 row "Force-guided relays K-S, K-T"; study/mechanisms/01-emergency-stop/page.py (note on force-guided contacts) |
| Frog | B 1.1 item 3; B TP-15 (K-RT picks the rail) |
| GFCI | STYLE rule 10 ("GFCI protection, which trips on a small leakage current to ground") |
| Heartbeat | E 4.6 (D-545: heartbeat each way, safe state when the Pi falls silent) |
| Hut | STYLE rule 2 (hut = turnout controller enclosure); B TH-34 |
| Hut 0 | H 1.1 item 2, 2.2 |
| Isolator (USB) | H 2.4; STYLE rule 10 ("isolator") |
| J2 | E 3.3 items 1, 2 (P160 README:20) |
| Keep-alive (hut) | B TP-21, TP-32 (timer about 100 ms, cuts servo and lamps) |
| Keep-alive (loco) | D N21; A N-13 |
| KITT | H header (D-690) |
| KITT LINK | H 6.2 ("KITT LINK is not a safety device"); H 9.4 (view only) |
| Lined | B TH-18 (D-395) |
| MAIN_AUTO | A H-67, P-39 (TD) |
| Mega | B TH-35 |
| Node | G G-219; D H65; G G-044 |
| Opto | H 4.3 rule ("an opto passes light, not current") |
| Power ban | A header (D-215 as amended by D-451); H corrections (SAFETY.md:50-57) |
| Programming track | A P-05 |
| R.O.N.A.L.D. | STYLE rule 2 (expansion); H header (D-690, D-767) |
| RailSync | A H-08, P-08 |
| Rev H | E 2.3 |
| Reversing section | STYLE rule 17; A 1.1 item 4 |
| RFID tag, reader | D 1.1 item 2, H33, H36 |
| RS-485 | H L6 (proposed station bus) |
| Safety relay (SR) | H 2.6 row "Safety relay modules SR" (ESD:90) |
| Servo | B TH-05, TP-31 |
| Station | H 2.6 (D-509: stop at every station: elevator, unloader, lift, fridge, hatches, BOS) |
| Track output | A P-04 to P-07 |
| Traffic planner | H 5.3 |
| Turnout | B TH-01, TH-04 (Peco spring) |
| Watchdog | H 2.3 (AVR watchdog, PR 143) |
| Wye, triangle | A H-62, H-63; B TH-68 |
| Zone node | D H65; E 2.2 row "Zone node A" |

## Revision of 27 December after the host's marks

| Change | Source |
|---|---|
| Buck converter: 24 V main down to 12 V only (no source gives a 5 V buck from the main) | rev100/host-marks-219.md p184, p187; decisions.md D-825 (1); 011-system-diagram |
| Columbia Brewery: control enclosure, proposed on top of the fridge | draft/STYLE.md section titles (47-brewery); rev100/host-marks-219.md p120 |
| KITT: Kokanee Integrated Transport Team (as printed); Transport or Transportation NOT KNOWN, host to confirm | main README.md line 1 reads "Transportation"; organization slug reads "Transport" (see 000-cover/sources.md) |
| KITT LINK: train throttle panel designed, not on main; turnout control not designed | H P5 (throttle intents DESIGNED, PR 130 open, not on main); rev100/host-marks-219.md p162; 010-status |
| R.O.N.A.L.D.: the main computer software | task text; rev100/host-marks-219.md p12 |
| "change its direction of travel" | rev100/host-marks-219.md p43 |


## R.O.N.A.L.D. meaning (after the Fable check, 28 December)

"Main computer software" changed to the central control system: the main computer, hut 0 and the control network they run (decisions.md D-690, D-767).
