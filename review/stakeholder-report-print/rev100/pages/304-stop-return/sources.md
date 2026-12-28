# 304 Return After a Stop: sources

ESD = review/emergency-stop-design-2026-12-25.md (coordination branch), proposed.

| Fact on the page | Source |
|---|---|
| Seven steps of the return after a master stop, in this order, with the devices | ESD 3.6; fact sheet 5.5; task note (7 steps, corrections file) |
| Step 1 check: each pressed button needs its own release | ESD section 5 row "Two stops pressed: each needs its own release and RESET" |
| Step 2: all throttles to 0, also hand throttles; a throttle not at 0 ignored until seen at 0 | ESD 3.6 step 2; 3.7 table row 4 |
| Step 3: RESET M, machines powered, still; refused with a welded K-S (rest contact) or RESET held | ESD 3.6 step 3; 3.2 bullet K-S/K-T; section 5 rows "Welded contact" and "RESET held or taped" |
| Step 4: RESET 1 and 2 at the hatches; both proven open; track stays off | ESD 3.6 step 4 |
| Step 5: RESET T; command station starts STOPPED, outputs off; refused while a hatch is not open | ESD 3.6 step 5; fact sheet 4.3 S6 |
| Step 6: RESET A and B; RESET starts no machine | ESD 3.6 step 6; section 1 item 9 |
| Step 7: confirm trains and cans, "clear stop", R.O.N.A.L.D. sends speed 0 to every loco, "power on", start the run | ESD 3.6 step 7 |
| A person starts the run | fact sheet 5.5 last line (D-752) |
| Shorter returns: after a hatch stop or shut hatch 1, 2, 4 (that hatch), 5, 7; after EST 1, 2, 5, 7 | ESD 3.6 last line; fact sheet 5.5 |
| R.O.N.A.L.D. rule table (proposed): stop report, dead output, silent board, lost link: speeds 0 in memory, orders deleted, new refused; stays stopped until "clear stop"; speed 0 before "power on"; hatch shut on purpose shown as "hatch shut" | ESD 3.7 table; fact sheet 5.6 |
| Wires stop everything without R.O.N.A.L.D. | ESD 3.7 first line |
| Stored speeds lost only if: USB lead has no 5 V wire (W88); program starts STOPPED outputs off; decoder does not remember a speed; loco that still moves stays off the layout | ESD 3.1 (lines 56-60); corrections MISSING |
| Only the plus switched; supplies float; no fuse in 15 V lines unless the supply can hold more than 5 A in a short | ESD 3.2 bullets; corrections MISSING (ESD:95-96) |
| ST2, ST4, ST7 not verified, with their subjects | ESD section 7 UNVERIFIED table |
| Today, test track: after a hand power cut the CSB1 keeps the stored speed; restore power only after the stop sequence | fact sheet 6.1 (SD:241-249) |

## Revision of 27 December (host marks)

| Change | Source |
|---|---|
| "deletes every waiting train order" written "every waiting movement order" so it is not read as beer orders (a cancelled beer is still delivered, host 27 December) | review/emergency-stop-design-2026-12-25.md 3.7 |
