# H2: The 120 V fault: cause, fix, and when power may return (human task)

- State: **cause reported (D-206); fix items 1 and 2 done (D-208); items 3 and 4 open.** The power ban stays until the owner records the whole fix.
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

## Fault facts (Q-041, owner, 2026-12-19)

1. Probably one rail.
2. The vacuum was running. Outlet GFCI: unknown. Nothing tripped, as far as known.
3. Nobody was touching the layout, the Pi or the vacuum's metal parts.
4. The wand and brush head were thrown away, so they cannot be examined.
5. Pi supply: a CanaKit unit (model not given).
6. The HDMI display (AVC VTF-6510) was connected to the Pi.

## Likely current path (Ron's reading, not verified)

With one rail at mains voltage and nobody touching, current needed a return path through the
connected equipment: rail, CSB1 track output, CSB1 circuitry, USB ground, Pi, then from the Pi to
earth or to the supply. A Pi supply is normally isolated from mains, so a low-resistance return more
likely came through something earthed and connected to the Pi, for example an HDMI display whose
cable shield is earthed through its 3-prong cord (Mom's records list an HDMI display on the Pi). If
so, the CSB1 failed where the current entered, the Pi was in the return path, and a GFCI on the
vacuum's outlet would probably have tripped, because the current returned through earth instead of
the neutral. The owner confirmed 2026-12-19 that the HDMI display (AVC VTF-6510) was connected to the
Pi at the time, which fits this reading. Still unverified: whether the display's power cord is earthed
(3-prong), and whether the display and its HDMI cable survived (H6).

## The fix (what "in place" has to cover; owner decides each)

1. **The source.** Done: the vacuum was thrown away (D-208).
2. **The procedure.** Decided: unplug everything when vacuuming (D-208). Not yet written into `docs/SAFETY.md` or the O&M section (PR #147).
3. **Protection** against a repeat or another stray voltage: GFCI and USB isolation (Q-011), certified supplies (Q-012), anything Phase 5 adds. Note for Q-011: a GFCI on the layout's own outlet would not have seen this source, because the vacuum was the source; a GFCI matters on the outlet the vacuum uses. USB isolators limit how far a fault on the CSB1 spreads to the Pi and the Mega.
4. **Checks** of everything that was connected before reuse: H6.

## Done means

The owner set the conditions on 2026-12-19 (D-215): power may return once the H6 checks pass and Q-011 is decided. H2 is done when Ron records both as met in `decisions.md`; until then the power ban stays.
