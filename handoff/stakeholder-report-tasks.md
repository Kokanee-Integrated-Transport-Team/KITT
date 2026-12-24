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
| 8 | Work in joe-braun-FLOW's site measurements | Full-size lengths and heights use measured figures, or are marked provisional | waits for joe-braun-FLOW |
| 9 | Condensed version: under 50 pages with diagrams, colour, letter size, wide binding margin, readable when printed; plan for 40 to 45 pages | A print-ready PDF, every page looked at | needs 5 to 7 |
| 10 | Final Fable read of both versions for errors and for anything promised that is not proven | Passes; then the host reads and approves | last |

## Needed from people

- The meeting date and the print deadline (host).
- Site measurements (joe-braun-FLOW).
- Answers riley316 owes on Rev H and the machines (#153, #159, #172, #173).

## What the report must say honestly

The meeting is before the new CSB1s arrive, so nothing in it can be proven on the bench first. The report says 'checked on paper from datasheets' and lists each bench test that proves the rest, with what happens to the design if a test fails.
