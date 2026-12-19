# R-protection-study: GFCI and USB isolation for KITT (Ron)

- Worker: Ron. Requested by the owner 2026-12-19 ("explore further" on Q-011).
- State: comparison written 2026-12-19 in `system-review.md`, "Protection study for Q-011"; sent to the owner for the Q-011 decision. Open facts listed there (Q-046 among them).
- Depends on: Q-041 (the fault facts decide the current path), D-206 (cause).
- Last checkpoint: 2026-12-19 (Ron, second lead session; owner's go given in Ron's session)

## Goal

Give the owner what is needed to decide Q-011: for each protection option, what it would have done
in the D-206 fault, what it protects against in normal operation, parts and cost in $CAD, where it
goes, its limits, and what it changes in the wiring and inventory. No recommendation on a code or
standard without the edition that applies.

## Options to cover

1. GFCI on the outlet the vacuum and other cleaning tools use (the D-206 source).
2. GFCI on the layout's own supplies (power bar, CSB1 supply, Pi supply, Arduino supplies).
3. USB isolation CSB1 to Pi and Pi to Mega: isolator type, speed (both links are USB serial), isolation rating, how each side is powered.
4. Protection on the track side: a fuse or protective device on the feeders, transient suppression at the CSB1 track output, a track power disconnect used before cleaning.
5. Procedure alone (Q-040) versus procedure plus hardware.

## Done means

A short comparison on this branch and as a dashboard card, with the open facts marked, sent to the
owner for the Q-011 decision. Not verified on real hardware.
