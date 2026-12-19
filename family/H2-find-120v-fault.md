# H2: Find the cause of the 120 V fault before any power returns (human task)

- State: open; cause unknown as of 2026-12-18
- Decides: `matthew-wahl-FLOW` (records the finding and the fix in `decisions.md`)
- Last checkpoint: 2026-12-18 (Ron, task created)

## Rule

No power returns to the layout, the test oval or any replacement command station until the owner
records in `decisions.md` that the 120 V cause is found and the fix is in place (`questions.md`
Q-010). A yes from the person at the hardware does not cover this.

## Inputs

- `BD-FLOW`'s post-incident sessions and PR #147 (`docs/om/`: O&M manual, incident record, wiring SVGs). Ron reviews #147 in Phase 1.
- Recommended additions from those sessions, still owner questions: GFCI on all supplies, USB isolators CSB1-to-Pi and Pi-to-Mega (Q-011); certified plug-in power only (Q-012).
- What was plugged in at the time: `hardware/wiring/inventory.toml` on `main`, and Mom's `meta/shopping` summary in `history/`.

Ron does not guess the cause. Ron's Phase 5 power review starts here.

## Done means

An entry in `decisions.md` from the owner: the cause, the fix, how it was checked, and from when power may return.
