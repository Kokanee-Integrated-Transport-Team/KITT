# R-wall-hatch: the wellness room wall hatches, research and a recommended design

| Field | Value |
|---|---|
| Task id | `R-wall-hatch` |
| Title | Wellness room wall hatches: how they are commanded, how they act on an obstruction and on power loss, and a test oval stand-in |
| State | up for grabs; set by the owner 2026-12-22 01:35 UTC ('the hatch should be a Claude task for research', D-502) |
| Kind | SAFETY research and design note; docs only; nothing built, bought, powered or cut |
| Model (D-359) | Opus, effort high |
| Estimate | about 100k tokens; split into a writer and a checker that tries to refute it, each under 70k |
| Output | one docs PR: `docs/wall-hatches.md`, or a section beside `docs/beer-delivery-runs.md` |
| Last checkpoint | 2026-12-22 01:35 UTC (Ron XIV) |

## What it is

Two motorised hatches close the wellness room wall openings where the track passes in and out (#190, riley316). A
train may not enter before OPEN is proven, and a hatch may not close on a train. The openings may be at a height a
person can reach. Nothing about them is designed yet (`review/delivery-basis-of-design-2026-12-22.md` section 6;
Ron's check `review/delivery-bod-check-2026-12-22.md`).

## Questions to answer, with sources (the owner's questions Q-155 and Q-156 come back after this task)

1. **Command and interlock path** (Q-155): through the Pi (as D-425), a CSB1 input checked in EX-RAIL, or both. Say
   what each covers, including a train driven from the CSB1 console, which bypasses the Pi.
2. **Obstruction while closing** (Q-156, question 13): stop where it is (as D-413 for turnouts) or stop and reopen.
   By D-482's reasoning a stop that holds a hand is not enough. How is an obstruction detected: motor current or stall,
   a force limit, a beam across the opening, an edge strip? Cite a standard for powered door or gate closing force and
   say how it applies to a small hobby mechanism.
3. **Power loss** (question 15): the hatch stays where it is (lead screw), springs open, or can be pushed open by hand.
   Which is safe for a hand and for a train?
4. **What gates CLOSE**: the path must be clear, fresh and proven (D-249, D-400 by analogy).
5. **Proof of OPEN and CLOSED**: limit contacts wired so a broken wire reads not proven (D-265, D-001); beams to D-416.
6. **Boards and power**: one board for both hatches or one each; Rev H (#160) or another board; its own supply; its
   link to the Pi under D-267 and the station bus question (D-501).
7. **E-stop**: the hatches on the e-stop loop (Ron's check, MAJOR finding).
8. **A stand-in on the test oval** to prove the interlock before any wall is cut.
9. **The wall**: its rating is known to the owner but not recorded (Q-117); any opening in a rated wall needs a
   listed firestop. Record what the owner gives; cut nothing.

Recommend one design with its tests and the owner questions that remain. Ron reviews; the owner decides.

## Rules

`FAMILY.md` worker prompt; the may and may not list on the board. Docs only. Each claim cites its source. Nothing is
built, bought, powered or cut under this task (D-215 as amended by D-451, D-481).
