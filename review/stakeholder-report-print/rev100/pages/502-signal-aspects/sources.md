# 502-signal-aspects: sources

| Fact on the page | Source |
|---|---|
| Entry lamps: 439 R/R, 405 G/R, 411 Y/R, 409 Y/Y, 431 R/G, 435 R/flashing Y, 438 R/flashing R (beer siding) | F187-F193 |
| Main (A plate): 439 R, 405 G, 411 Y | F194-F196 |
| Siding (short mast): 439 R, 431 G, 435 flashing Y, 438 flashing R (beer siding) | F197-F200 |
| 409 not shown at the main signal (411 instead); a Slow route at the main signal always shows 439; 434 never shown (435 instead) | F202 (P263:212-226) |
| Siding route is always Slow (no normal-route aspects at the siding signal) | F180 (route Slow when any turnout diverging; the siding signal's route passes the diverging leg); F204 (siding signal never shows steady yellow) |
| DCC codes 0, 1, 6, 4, 23, 27, 29 | F133-F140; re-run here: `CODES` from `git show origin/main:services/pi_services/cror_aspects.py` printed 0 439, 1 405, 4 409, 6 411, 23 431, 26 434, 27 435, 29 438 |
| Choice table (next signal 405/409/411: 405 or 431; 431/434/435: 409 or 435; 439/438/436/dark/unknown/stale/none: 411 or 435) | F181-F183 |
| Normal route = every turnout straight; Slow route = any turnout diverging | F180 |
| Aspect chosen by EX-RAIL on the command station | F122 |
| 438 replaces 431 or 435 only, with special instruction | F184 (P263:319-321) |
| At a beer siding entrance, on the route into the siding: 439 or 438 only | D-649 and D-669 (decisions.md lines 446 and 466, opened) |
| Wholly dark signal = 439, CROR 27(a) | F201 |
| Some lamps out and a green or yellow still showing: CROR 27(b), when practicable, Slow through turnouts, prepared to stop at the next signal; a lone steady bottom yellow reads as Restricting | F232; PR 263 head c3d0692 docs/cror-signals.md lines 177-183 (opened 27 December: the condition and the exception added after the Fable check) |
| One lamp per set lit; two in one set never | F206 |
| Flashing 1 s on, 1 s off, all flashing lamps on one hut in step, PROPOSED; CROR states no rate | F205 |
| A plate: without it the single red reads 437 Stop and Proceed; 405 and 411 under a fixed A plate is KITT's reading, unverified as CROR intent | F203 |
| Power-up: every lamp dark, then 439 until a fresh aspect | F207 |
| Colour order green top, yellow middle, red bottom: PROPOSED | F032 |
| CROR version of January 28, 2025 | F002 |
| Reference program still assumes three sets (HEADS = 3), change needed | F250; cror_aspects.py line 47 on main |

Nothing left as not known on this page beyond what is marked (flash rate proposed; A plate reading unverified).

## Revision after the host marks of 27 December

| Change on the page | Source |
|---|---|
| Pointer to the junction page (sample p143 "SESIGN THEM") | host-marks-219.md; page 507 |
