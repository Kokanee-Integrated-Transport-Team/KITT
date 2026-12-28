# 305 Stop Chain: Failures, Conflicts, Not Known: sources

ESD = review/emergency-stop-design-2026-12-25.md (coordination branch), proposed. Fact sheet = rev100/facts/H-control-safety-software.md.

| Fact on the page | Source |
|---|---|
| Faults table rows (K4 welded, SR welded, K-S/K-T stuck open, loop supply lost, machine 24 V lost, status opto wrong, R.O.N.A.L.D. dead) with effects and "seen by" | ESD section 5 table |
| Weak: zone node program closes K-H after a station stop; RESET A or B feeds rails; stored speed starts the train; wired latch (two relays per spot) recommended, not drawn; ST10 | ESD 3.3 last paragraph; section 5; section 7 question 10; fact sheet 6.1, 6.2 |
| Weak: R.O.N.A.L.D. sends an old speed after a return; rule 3.7; ST4 | ESD section 5 |
| Weak: short 15 V dip with K-V welded; command station restarts STOPPED; program's work; ST4 | ESD section 5 |
| Weak: damping (100 uF) lost; clamp remains; yearly meter check (E) | ESD section 5 |
| Program hangs while stepping: button stops motor, RESET would start it again; no RESET unless screen says STOPPED | ESD 4.2 "Not covered yet" paragraph; fact sheet 6.2 |
| Conflict: where the track stop cuts (12 Dec concept CSB1 DC lead; 24 Dec test-oval mains side of both 15 V supplies; 24 Dec Phase 1 after master contactors K-M; 25 Dec stop design K-T at 15 V outputs; host D-441: latching, release cannot restore stored speeds) | fact sheet 7 C10 |
| Conflict: master stop hardware (Phase 1 draft: 24 V loop holding contactors K-M on the mains side, nine buttons; stop design: SR-M, SR-T and six G7SA at supply outputs, ten buttons) | fact sheet 7 C11 |
| Conflict: 15 V lead never cut (test-oval draft) vs K-T contacts in the plus line, 1.3 mm2 wire, terminal, 2.1 mm barrel | fact sheet 7 C23; ESD section 6 W82 |
| Conflict: `</ KILL ALL>` first in the built sequence vs removed in the test-oval draft because it deletes every EX-RAIL task including a guard loop | fact sheet 7 C13 |
| Conflict: live test track without a stop (dispatch design DD:10-12) vs host decision D-441; D-441 governs | fact sheet 7 C5; origin/main docs/dispatch-design.md:9-11 |
| Conflict: rails at A and B after RESET: stop design wired latch (b) vs lift and hatch design program (a) if its test passes | ESD section 7 question 10 |
| Not known: safety relay (first), buttons, loop supply, optos, K-V, damping, clamps, hut 0 stop input pins; coordinator, host decides | fact sheet 8 N10; ESD:347 |
| Not known: command station dead with 15 V cut and USB 5 V removed (ST7); bench test after delivery, host | fact sheet 8 N8 |
| Not known: kit supply in a short; maker, model, Canadian mark, earthing; host reads the label | fact sheet 8 N9 |
| Not known: TRACK POWER STOP part; whether the test-oval candidate stays off after a mains cut | fact sheet 8 N11 |
| Not known: who writes stop_status.json and estop_status.json | fact sheet 8 N19 |

## Revision of 27 December (host marks)

| Change | Source |
|---|---|
| Retitled "Stop Chain: Conflicts and Not Known" (order.py); 314-control-open folded in: its supervised-drive failure (weak places), conflicts (condensed; settled ones in one row) and not-known rows | fact sheet H 6.1 (CL:69-73, SD:221-239), 7 C1, C2, C7, C12, C15, C16, C18, C19, C20, C21; 8 N2 to N24 |
| "Faults the circuit handles" table removed: welded contacts, broken wire, RESET held and 15 V loss are on the Contacts page; R.O.N.A.L.D. dead, loop supply and machine 24 V on Failure Modes and Responses |  |
| Not Covered list moved to Failure Modes and Responses (residual weaknesses) | fact sheet H 6.2 |
| Enclosure place: proposed on top of the fridge | host mark sample page 120 |
| Not known no longer lists whether the replacement Pi is ordered (host: ordered) | host decision of 27 December |

## Fable check of 27 December

| Change | Source |
|---|---|
| Weak place row reworded to the source's two cases: "Very short 15 V dip, or K-V welded / K-V may not drop; only the command station program keeps the outputs off (restarts STOPPED) / its program; ST4" | review/emergency-stop-design-2026-12-25.md:285, 93 |
