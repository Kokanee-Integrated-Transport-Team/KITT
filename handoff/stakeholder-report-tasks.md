# Tasks before the stakeholder meeting (D-683)

00:29 UTC 2026-12-24 (17:29 Vancouver 2026-12-23, UTC-7), Ron XXIII. First priority from the 04:50 UTC window of 2026-12-24. Draft 2 is in review/stakeholder-report-draft-2026-12-22/ (27 figures; main body about 104,000 words).

**Where the physical check stands.** The D-527 audit of 2026-12-22 (review/physical-audit-2026-12-22.md, current copy in system-review.md) covered 64 parts and 123 links: 22 possible, 71 possible with a change, 16 not possible as drawn, 14 unverified. It was run before Fable was in use, link by link with some whole-system sums, and many decisions since then changed the design. Fable has checked pieces only (signals, hatches, inventory, power-return pages). **No complete system has been confirmed to work as a whole.**

## Ron's tasks

| # | Task | Done when | State |
|---|---|---|---|
| 1 | Write down each complete proposed system: the test oval, full-size phase 1, full-size complete. One list per system of every part, supply, connector, cable, data link, address and program, with every open choice shown as a named variant | Nothing in a system is left as 'to be chosen' without a variant | not started |
| 2 | Fable whole-system check of each system and variant: power (every supply, fuse, wire, connector, inrush, 0 V and isolation), data (every port, level, speed, address, cable length), pins, programs talking to each other, start-up, shutdown and every single fault | A second Fable agent told to break it finds nothing that stops it working | not started; needs 1 |
| 3 | Settle the 16 not-possible, 71 change-needed and 14 unverified links against today's decisions | Each is fixed in the design, dropped, or listed as a bench test | not started |
| 4 | Finish the designs the systems depend on: Rev H board (#160), BOS-1 (#189), zone arms (D-662), wall hatches (#267), signals (#263), stops for both track units (AUD-X-2), power-return questions | Reviewed on Fable and consistent with task 1 | under way |
| 5 | Remove or mark any option that cannot work, and re-check Ron's advice on every open question | No unworkable option is offered | needs 2 and 3 |
| 6 | Bring the report up to date with every decision since D-573 | No out-of-date statement in a Fable read against decisions.md | not started |
| 7 | Diagrams: redraw the 6 out-of-date figures and add one whole-system power diagram and one data diagram per proposed system | Each matches task 1 line by line | not started; needs 2 |
| 8 | Read the site photos (review/site-photos-2026-12-23/, D-685) for what they show: obstacles, beams, ducts, outlets, surfaces. No size is taken from a photo as a fact | Each point used in the report names its photo; every full-size length and height is marked provisional | waits for the photos |
| 9 | Condensed version: under 50 pages with diagrams, colour, letter size, wide binding margin, readable when printed; plan for 40 to 45 pages | A print-ready PDF, every page looked at | needs 5 to 7 |
| 10 | Final Fable read of both versions for errors and for anything promised that is not proven | Passes; then the host reads and approves | last |

## Needed from people

- The exact meeting day and how it is printed (host). Given so far: between Boxing Day and New Year's Eve, Vancouver.
- Site photos (matthew-wahl-FLOW, asked by the host). There are no measurements yet (D-685).
- Answers riley316 owes on Rev H and the machines (#153, #159, #172, #173).

## What the report must say honestly

The meeting is before the new CSB1s arrive, so nothing in it can be proven on the bench first. The report says 'checked on paper from datasheets' and lists each bench test that proves the rest, with what happens to the design if a test fails.

## Dates (00:31 UTC 2026-12-24 (17:31 Vancouver 2026-12-23, UTC-7); targets, not promises)

| Vancouver date | Target |
|---|---|
| Wed 2026-12-23, from 21:50 | Tasks 1 and 2 start: define the test oval and full-size phase 1 as complete systems, then check each one whole |
| Thu 2026-12-24 | Tasks 2 to 5: whole-system checks repeated until they pass; the designs they depend on settled |
| Fri 2026-12-25 | Tasks 6, 7 and 9: diagrams, the updated report and the first full condensed draft for the host to read |
| Sat 2026-12-26 | The host's comments worked in; site measurements worked in if they have come; whole-system checks repeated on what changed |
| Sun 2026-12-27 | Task 10: final Fable read of both versions; print-ready PDF by the evening |
| Mon 2026-12-28 | PDF to the print shop (hours to be checked); a proof copy looked at page by page |
| Tue 2026-12-29 | Spare day for a reprint |
| Wed 2026-12-30, 12:00 | **Latest deadline** (host at 00:32 UTC 2026-12-24 (17:32 Vancouver 2026-12-23, UTC-7): 'at the latest dec 30 before noon vancouver'). Ron reads this as: the printed, bound copies are in hand by then |

If time runs short: the test oval and full-size phase 1 are checked in full and proposed; the complete full-size layout is shown as a direction, marked provisional until it passes its own check and has site measurements.

**Usage risk.** The weekly limit that starts at 00:00 on 2026-12-24 does not reset again before 2026-12-31. D-680 allows all of it in one day; spending it all on the 24th would leave nothing on this account to finish or correct the report. Ron advises keeping about a third until the PDF is printed; the host is asked.

**Host change (D-684, 00:33 UTC 2026-12-24 (17:33 Vancouver 2026-12-23, UTC-7)).** matthew-wahl-FLOW hosts Ron again from their weekly reset, Friday 05:00 Vancouver. This replaces Ron's advice to keep the lead here and, since that account starts a fresh week then, most of the need for a reserve on this one. Kept back here: enough for a full handover and for answering questions. Before Friday 05:00 everything goes on the branch: the system definitions, the check results, diagrams and drafts.

## Order and later work (D-685, 00:49 UTC 2026-12-24 (17:49 Vancouver 2026-12-23, UTC-7))

1. **Test oval first:** its complete system is perfected before anything else, and gets the first whole-system check.
2. **Full-size layout:** fully planned in wiring, hardware and logic. Designs must hold for a range of lengths and heights, and the report says which limits (cable length, voltage drop, node count) would break first if the real sizes are larger.
3. **Later, not for the stakeholder report:** site measurements, then the full-size construction plan, with the full track support list (material type, dimensions, quantities).

## Parts facts for task 1 (host, D-687, 01:38 UTC 2026-12-24 (18:38 Vancouver 2026-12-23, UTC-7))

| Part | State | Use in the check |
|---|---|---|
| 8 x Adeept AD002 servo | in hand; the host has checked them on the Peco points | Read the maker's figures for voltage, stall current and size; 4 for the turnouts, the rest for zone arms or spares |
| 16 x microswitch, 5 A 250 V | in hand | 8 needed for the turnouts (2 each). Power-rated contacts can be unreliable at logic current: size the input pull-up for enough contact current and prove it on the bench |
| 15 x PN532 V3 reader | ordered; 10 due 2027-01-05, 5 more ordered after | D-409 calls for 12 (2 per block, 6 blocks): 3 spare |
| 50 x 25 mm S50 1K tag | ordered, due 2026-12-29 | Matches the MIFARE Classic 1K plan |
| 4 x USB isolator (Adafruit 2107), 4 x Micro USB cable, 1 clock | ordered from adafruit.com | CSB1, Mega, BOS-1, and the CAN gateway or a spare; at least 2 before power returns (D-451) |
| 2 x CSB1, one 'booster' and one 'standard' | ordered: https://dccsc.ca/products/item-csb1-cp, standard and the drop-down's booster version; estimated delivery 2027-01-04 to 2027-01-12 | **Read that page first in task 1:** what each version contains (board, motor shield, supply, connectors, firmware as shipped, RailSync wiring), and check it against D-440 and the physical audit. Order confirmation (host, 01:48 UTC 2026-12-24 (18:48 Vancouver 2026-12-23, UTC-7)): two identical lines, 'DCC-EX CSB1 DCC Command Station Classic + Power Supply [csb1-cp]', each with the CSB1, hardware packs D and E, an OLED module, a carrier plate and a **15 V 5 A supply**; **neither line says 'booster'**, so what differs is UNVERIFIED (host asked to check). No EX-MotorShield8874 in the order. Check: 15 V 5 A against the audit's 5 A jack finding and the current limits, a floating 0 V, and a Canadian safety mark |

**Name (D-690, 09:15 UTC 2026-12-24 (02:15 Vancouver 2026-12-24, UTC-7)):** the central control system (the Pi, hut 0 and their control network) is **RONALD, Railway Operations Network for Automated Lager Delivery**. Spell it out at first use, add it to the glossary and the system diagrams, and keep it apart from Ron, the AI coordinator.

## State at 10:34 UTC 2026-12-24 (03:34 Vancouver 2026-12-24, UTC-7)

- Task 1, test oval: written (review/drafts/test-oval-2026-12-24/test-oval-system.md). Full-size phase 1: not started.
- Task 2, test oval: power, data and pins work on paper; stop and start logic not yet (2 BLOCKING after round 2: O-works2-1, booster power off uses an opcode that does nothing in BOOST mode; O-safe2-1, nothing checks that the loco stands at its route's start facing the right way). Round 3 running.
- 14 owner decisions wait: section 12 of the definition. They go to the host in plain words, then on cards.
- A gate test that needs no power can be done now: step 3, whether the 5 A microswitches in hand let the Peco points close fully.
