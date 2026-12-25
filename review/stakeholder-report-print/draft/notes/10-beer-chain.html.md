# Notes: 10-beer-chain.html
'Draft 3' = kitt-stakeholder-report-draft3.md, section A.2.2 (lines 261 to 277), used only where no newer row differs.

| Step | Source |
|---|---|
| 1 order by card or on the screen; red light if no answer | D-501, draft 3 step 1 |
| 2 checks, a person starts the run | draft 3 step 2, D-498 |
| 3 beer train waits at A; car tag, two light beams, standing still | D-724, D-739, fig/loading.png |
| 4 one can, switch on the cart, no automatic second try | D-517 (DR4, DR5), draft 3 step 5 |
| 5 can switch, lift switch, rails dead while the lift is in the way | D-506, D-294, draft 3 step 6 |
| 6 the command station drives, timeout stops the train | D-001, draft 3 step 3 |
| 7 wall lift at the top and empty, then unloader clear | D-744, fig/loading.png |
| 8 bottom switch; must not trap a hand | D-482, D-583 (PQ-304) |
| 9 train leaves when the unloader is proven clear and the rails are live | D-744 |
| 10 TAKEN closes the order and frees the wall lift | D-744, D-574 |
| D in Phase 3 | D-733, D-739 |
| Every delivery watched, stop button within reach | D-518, D-580 |
| Catch at both transfers, not designed | D-583 (PQ-303) |
| Cancelled order, can back to the fridge, not designed | D-740 |
| Heights 2.3 m and 1.05 m | D-523; phase 1 system draft line 706 (draft 3 says 1.06 m) |
| Messages by wire, no radio | D-344, D-553 |

Drawing: only the heights of rail and hand are to scale. The places of the boxes, the unloader over the car and the lift under the track are a sketch, not a design.

Open or unsure:
- 'Below the track' (gate c, step 5): today's rule is the cart at the BOTTOM (D-294, D-506). 'Below the train's path' is the faster proposal and needs the owners' yes. The words fit both.
- The power cut at the unloader is not decided (PQ-301). The page says 'We propose the same at B'.
- The exact messages of the order station (when it says done) are not settled.
- How the first cans come off the train before the unloader is tested is open: D-511 has a person take the can at the car, but the rail is at 2.3 m. Not on the page.
- The wire of the station link is Ron's reading of D-702, not confirmed. The page says only 'by wire'.
- The light beam at the stop place has no designed way into the command station (PQ-305). Not on the page.

## Checked by the checker, 2026-12-24
- Step 9 waits for neither step 8 nor step 10: the unloader proven clear releases the train (D-744).
- Barrier arms (D-639 to D-662) were ordered as a design task for the loading and unloading zones and are never withdrawn, but tonight's plan does not name them. Now an open point on the page.

## Draft 3
Language revised to STYLE.md. Changes in substance:
- "Every delivery is watched by a person" is now: an operator attends every run during testing and commissioning, within reach of an emergency stop; operation after acceptance is intended to be unattended. Source: host's markup of page 3, 2026-12-25. It supersedes D-518 and D-628 for normal operation. D-498, D-518 and D-580 still describe commissioning.
- Step 2 and interlock a: the operator starts the run and is present during commissioning only. No row gives a start method without an operator (D-498 has checklist, ON and GO by a person), so the page says TBC.
- Hand protection must be proven during commissioning, before unattended operation. Reason (removing power alone can leave a hand trapped): D-482; wall lift: D-583 (PQ-304).
- Reason for the dead track at A (a train cannot be driven into the lift): D-506. At B it is only recommended (PQ-301 open).
- "Small arms" is now "arms"; whether they stay is undecided (D-746, question for the owners).

Open:
- After acceptance the steps "operator inspects" and "operator decides" still need someone to come. Who is called, and how, is not designed.
- TAKEN is typed at the Pi keyboard (D-574, D-744). Its use by an ordinary recipient without an operator is not settled.

Picture page 'loading' (signal-parts/loading_part.html, build_loading.py), Draft 3:
- "guesses" is now "assumed, pending bench tests". The numbers are the same; the 2 s position check is now printed in its bar.
- "plan so far" is now "base case": change 3 is approved (D-744), so "current design" would be wrong.
- Changes 1 and 2 need owner approval, 1 to 3 a safety review (D-744). Minutes: median of 30 simulated orders per case, dwell2.sh.
- New: detection of a can fallen on the track must be proven during commissioning, before unattended operation. No sensor for it exists in the design. Source: host's markup on attendance.

## Draft 3, checker, 2026-12-25
- Lead: a step waits for the condition it depends on, because step 9 does not wait for step 8 (D-744).
- Added: detection of a can on the track is not designed (fig/loading.png foot, D-750). RFID explained as a contactless tag.
- Wide page set to 7.15 in high, so it reads 98 %.
