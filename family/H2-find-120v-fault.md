# H2: The 120 V fault: cause, fix, and when power may return (human task)

- State: **cause reported by the owner (D-206, 2026-12-19); fix not in place.** The power ban stays.
- Decides: `matthew-wahl-FLOW` (records the fix and its checks in `decisions.md`)
- Last checkpoint: 2026-12-19 (Ron)

## Rule

No power returns to the layout, the test oval or any replacement command station until the owner
records in `decisions.md` that the 120 V cause is found **and the fix is in place** (`questions.md`
Q-010). A yes from the person at the hardware does not cover this.

## What happened (owner's account, D-206)

- The track was being vacuumed with the handheld part of a vacuum cleaner: a removable wand with a powered brush head.
- A metal piece that brings power to the wand or brush head touched the rail.
- A spark at the feeder wire connection to the CSB1; visible burn damage on the CSB1 board.
- The CSB1's own supply was not connected (barrel jack unplugged).
- Connections at the time: rails to CSB1; CSB1 to Pi by USB; Pi to a power bar to the wall outlet; Pi to Mega by USB.
- Locomotive 6313 was on the track. It has not been tested since (no CSB1).

## What is not known yet (Q-041)

Ron has not inferred the current path; these facts decide it:
1. Did the metal piece touch one rail or both rails?
2. Was the vacuum plugged in and running? Was its outlet GFCI-protected? Did any breaker or GFCI trip?
3. Was anyone touching the layout, the Pi or the vacuum's metal parts? Did anyone feel a shock?
4. The wand and brush head now: exposed contacts, damage?
5. The Pi's power supply: make and model.

## The fix (what "in place" has to cover; owner decides each)

1. **The source.** The vacuum part with exposed powered contacts is out of service until checked or repaired (Q-040).
2. **The procedure.** A cleaning rule: how the track is cleaned, and that the layout is disconnected first (Q-040).
3. **Protection** against a repeat or another stray voltage: GFCI and USB isolation (Q-011), certified supplies (Q-012), anything Phase 5 adds. Note for Q-011: a GFCI on the layout's own outlet would not have seen this source, because the vacuum was the source; a GFCI matters on the outlet the vacuum uses. USB isolators limit how far a fault on the CSB1 spreads to the Pi and the Mega.
4. **Checks** of everything that was connected before reuse: H6.

## Done means

An owner entry in `decisions.md`: the fix for items 1 to 3, the H6 checks passed, and from when power may return.
