# Barrier arms on the map page: do trains wait for them?

2026-12-25. Page: `index.html`, a copy of `map-95/index.html` with the arms (`arms.js`, `show.py`, `build.py`). Not published. Everything is **simulated**; nothing was tried on real track. A second checker repeated it with stops of 30 s and new starts (rows "second check", `../check/`).

**Answer: no, with the new timing.** 256 of 256 single beers arrive in the same second as without arms.

- **Paired:** every test starts with all trains in exactly the same place, once without arms, once with the first timing, once with the new one. New test cases (seeds 91001 and up).
- "Held" = a beer train that could have gone faster if the arms had been up.
- Arms: 6 to 7 s up, 10 to 11 s down, drawn at random for every stroke.

| Test | Beers | First timing, added per beer | **New timing, added per beer** | Same second as without arms | Beer trains held (new) |
|---|---|---|---|---|---|
| **One order, lift stop 45 s** | 256 | +4.2 s | **0.0 s** | **100 %** | 0 |
| One order, lift stop 20 s (A) and 26 s (B, D) | 128 | +3.2 s | **0.0 s** | 100 % | 0 |
| One order, BEER-01 held by hand for 2 min | 128 | not run | **0.0 s** | 100 % | 0 |
| Six orders, 2 to 10 min apart | 384 | not run | +1.7 s (± 1.8) | 95 % | 8, for 17 s each |
| Four orders at once | 256 | +18.5 s (± 7.9) | +0.7 s (± 2.1) | 84 % | 28, for 15 s each |
| **One order, lift stop 30 s, second check** | 128 | +4.2 s | **0.0 s** | 100 % | not counted |
| Four orders at once, lift stop 30 s, second check | 128 | not run | +0.7 s, one beer +90 s | 90 % | not counted |
| Phases 1 and 2, both ways round | 384 | -0.2 s (± 7.0), middle value +8 s | -0.4 s (± 1.4) | 92 % | 18, for 3 s each |
| One order, arms also during the hour before | 256 | +3.8 s (± 1.3) | -0.2 s (± 0.4) | nearly all | 0 |

- **Lift stop, from "car in place" to the first movement** (128 stops at A): 45.6 s without arms, 54.1 s with the first timing, **45.6 s with the new timing.** The same at B and D in the test with four orders.
- "First timing, +4.2 s" is an average: 8.5 s for each beer that is loaded after the order, 0 s for one that waits loaded at D. The 8.5 s at the unloader fall after the delivery and hold up the next trains instead.
- Laps of the long trains: 2.4 and 2.2 per hour, the same with and without arms.
- No red signal passed, no touch, no lock-up, no arm moved over live rails, in all runs of the table.

## Where time is still lost

1. **A second beer train close behind the first at A.** The arms have to go down once in between, because only that sets the timer back. About 17 s when the second train comes within 25 s. One beer in 9 with four orders at once, one in 48 with orders spread out, none with one order.
2. **Empty trains** that leave A, or follow another one into A, without a plan: 6 to 18 s, now and then. No beer waits for it directly.
3. **A new order for a train that is just rolling towards A** makes it faster than forecast: about 3 s, seen in Phases 1 and 2.

## What the simulation does not show

- **The slow, exact arrival** at the lifts, 12 to 15 s per stop. It is in no time on this page. The arms do not cause it.
- **Speeds that differ from the plan.** Tried with 5 and 15 %: the map page itself is then no longer safe (trains touch, with and without arms alike), because it has no automatic stop at the block ends. So the forecast error is only calculated (`../arms_timing.py`), not simulated.
- **Long trains in the siding at A.** The map sends them through it, in Phases 1 and 2 often, in Phase 3 now and then. Then the rails there are live for more than 44.5 s, and the real timer would stop the train. On the real layout they must take the bypass.
- **BEER-01 held by hand right after RELEASE** (32 of the 128 cases): no beer time lost against the run without arms, but the real timer would run out and call a person.
- The lift section is a little longer than the siding on this map (open question on the length at A).
- Creston, Nelson, C and the Windermere Turn were not measured.

## Run it again

`python -I build.py`, `python -I cases.py`, `bash loop.sh strict short held sfour srnd sph one`, `python -I result.py`. Earlier trials: `old/`.
