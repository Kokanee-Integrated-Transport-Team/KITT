# Sources, page 405 Turnout Move: Steps and Checks

Fact sheet: rev100/facts/B-turnouts.md (row ids). TOS = review/drafts/test-oval-2026-12-24/test-oval-system.md (draft, marked do not build).

| Fact on the page | Source |
|---|---|
| Throw request: IFRESERVE(7) move lock, refuse event 25 if taken | TS-13 (TOS:667 (1)) |
| Refuse if STOPPED (202), power not proven (201 clear) or throw-allowed latch clear | TS-14 (TOS:667 (2)) |
| Wanted lined latch already set: free lock, done | TS-15 (TOS:667 (3)) |
| Send THROW or CLOSE once | TS-16; TL-30 ("once per command, never re-sent") |
| Throw on the rails within 29.5 ms | TL-60 (TOS:807) |
| ATTIMEOUT 5000: wait up to 5 s for lined, timeout gives event 20, no re-send; free lock | TS-17, TS-18 (TOS:667 (5), (6)) |
| Step 1 hold: no head above Stop, not within 30 s (proposed), no move under way (also beams, foul memory, restart, accessory rail low) | TS-01 (TOS:710) |
| Step 2 all three beams clear, unknown = fouled | TS-02 (TOS:711) |
| Step 3 D8 low, frog de-energized (K-FE opens) | TS-03; TL-07 |
| Step 4 and 10 waits, duration not recorded | TS-04, TS-10; TN-02 |
| Step 5 D9 pulse at the present end before power | TS-05 |
| Step 6 D6 on, K-SV | TS-06; TL-05 |
| Step 7 slow ramp; every beam read at least once every 50 ms; servo travel about 1 s (assumed, U-23) | TS-07; TL-60 |
| Step 8 contacts prove the far end, X high, A or B match | TS-08; TL-12, TL-16 |
| Step 9 D6 off within 2 s whatever happens; spring holds | TS-09; TP-31 (DEC D-579 L376) |
| Step 11 D8 high, K-RT already follows contacts (wire B) | TS-11; TL-15 |
| Step 12 state frame on CAN; Pi sets lined latch; only then a train may move | TS-12 (TOS:802; DEC D-249 L680; D-587 L384) |
| Command to lined latch about 1.16 s; EX-RAIL waits 5 s | TL-60 (TOS:807) |
| State table: D8/K-FE/frog and D6/K-SV/servo states by step | TS-03, TS-06, TS-09, TS-11; TL-05, TL-07 |
| Contact wires A, B, X: normal 1,0,1; travel 0,1,0; reverse 0,1,1 | TL-16 (TOS:507-513) |
| K-RT off at normal (frog red), off in travel (X is 0), on at reverse (frog black) | TL-16; TP-17 (coil from X) |
| Heads at Stop during a move (hold refuses while any head above Stop) | TS-01 |
| Beam breaks during the move: D6 off at once, D8 stays low, UNKNOWN, "move aborted" on CAN | TOS:711 (servo move paragraph); TF-01 (DEC D-413 L210: no automatic resume; moves again only on a fresh command after beams read CLEAR) |
| Where the blades come to rest after an abort: not known | TF-27; TN-05 (U-45) |
| Servo stalls or move times out: D6 off within 2 s; UNKNOWN; event 20 after 5 s; no re-send; a person commands again | TF-08 (TOS:862) |
| Refused command discarded, reported once on CAN, never stored, never re-sent | TF-09 (TOS:713, 863) |
| Open contact wire, stuck switch, link unhooked: X low, frog dead in hardware, route refused | TF-06 (TOS:860); TL-12 |
| 30 s hold is proposed | TS-01; TL-59 |
| Node program not written | TN-31 |

## Revision of 27 December (host marks)

HM = rev100/host-marks-219.md (host marks of 27 December on the 219-page sample).

| Change | Source |
|---|---|
| Step 12: "R.O.N.A.L.D. sets the lined latch" in place of the Pi | HM p12; TS-12 |
| Box "Already lined?" renamed "Lined already" (no questions) | HM "Rules for the whole report" (p3, p13 "NO QUESTIONS") |
