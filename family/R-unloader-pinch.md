# R-unloader-pinch: the train unloader's pinch hazard (D-482)

| Field | Value |
|---|---|
| Task id | `R-unloader-pinch` |
| Title | Unloader pinch hazard: recognise a trapped hand and release or stop the plates |
| State | up for grabs; to-do set by the owner, 2026-12-22 00:24 UTC (Ron XIII, D-482) |
| Kind | SAFETY research and design note; no build, no purchase, nothing powered |
| Model (D-359) | Opus, effort high |
| Estimate | about 80k tokens |
| Output | one docs PR: a design note beside riley316's unloader design, or a section in it |
| Last checkpoint | 2026-12-22 00:24 UTC (Ron XIII) |

## What it is

riley316's train unloader (#173, bill of materials 2026-12-21, issuecomment-7931187866): one NEMA 17 turns a pinion
between two racks, so two plates close on a can at up to 48 N, unguarded, above the track. A hand or finger between
the plates can be pinched. The owner (D-482): evaluate ways to recognise it and have the plates release or stop.
**A stop that only cuts power is not enough: with power cut a hand can stay trapped.** The design must release the
grip, or let it be released by hand, when something other than a can is between the plates or on any fault.

## Questions to answer, with sources

1. How to recognise a hand or object: motor current or stall detection (TMC2209 StallGuard), a force limit, a light
   curtain or break-beam across the gap, a compliant plate with a contact strip, travel against time.
2. How to release: reverse the plates on detection; a spring or gravity opening when the motor is unpowered; a
   back-drivable drive (lead, gear ratio) so a hand can push the plates open; a manual release lever.
3. Force and speed limits that keep a pinch harmless (cite a standard for finger pinch force, for example ISO 13857
   or ISO/TS 15066 body-region limits, and say how they apply to a hobby mechanism).
4. Guarding: a cover or gap that keeps fingers out while a can passes.
5. What the Rev H board and ESP32-S3 can do, and what goes through the Pi (D-425).

Recommend one design with its tests. Ron reviews; the owner decides. Nothing is built, bought or powered under this task
(D-215 as amended by D-451, D-481).
