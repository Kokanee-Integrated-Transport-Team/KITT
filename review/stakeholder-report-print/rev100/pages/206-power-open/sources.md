# Sources: 206-power-open (Track Power: Failures, Conflicts, Not Known)

Fact sheet = rev100/facts/A-track-power.md; corrections = A-track-power.corrections.md. OV = coordination:review/drafts/test-oval-2026-12-24/test-oval-system.md.

## Failure cases

| Fact on the page | Source |
|---|---|
| Ordinary USB lead (5 V connected) on isolator 1 keeps command station logic alive through a stop; check display dark with stop pressed | F-11; OV:874 |
| Stop contact welds: no effect; fall-back stop wall plug and the five plugs | F-12; OV:878 |
| Train across a cut when CS-MAIN goes off: booster output reaches CS-MAIN bus and its RailSync input, steady DC, ended by the 100 ms rule | F-13; OV:879 |
| Booster CPU hangs: hardware copies RailSync; DC latch through a train across a gap; screen can read "track off reported" with DC on; only the stop and a watchdog cover it | F-09; OV:869 |
| Kit supply folds back on a dead short: brown-out, restart STOPPED; booster stays off; broker alarms "restart under load" | F-14; OV:880 |
| Booster out of phase: short at first wheel across a gap; phase test: join black rails across one gap through 1 kohm, AC between reds near 0 V in phase, about 30 V out | F-10, S-42; OV:870, 954 |
| Mains on one rail: nothing flows, whole track at 120 V to earth; floating protects equipment only | F-15, F-30; OV:898, 54, 894 |
| Mains across both rails: both drivers, probably both supplies, every decoder lost; each tap 94 to 118 mA until its fuse opens | F-16; OV:899-900 |
| K-T closes live 15 V onto about 330 uF with nothing to limit the surge; relay switches 6 A at most (full size, proposed) | F-25; ES:351 (ST1); HC finding 2 (lead) |
| Not covered: steady DC of one polarity not seen; no screen text means safe to touch; a stop does not free a trapped hand | F-31, F-33; OV:60; ES:16 |
| Five board plugs: two green on each board and the booster black RailSync plug | S-24; OV:453 |

## Conflicts

| Row | Source |
|---|---|
| Where the stop cuts: oval 120 V side vs stop design 15 V and 24 V outputs; none adopted | C-01; OV:283-294; ES:42-50; D-761 |
| Trip current: main 5000 mA default vs oval 3000/2000 mA, lift design 2.0 A; host decision outstanding | C-03; SYS:472; CFG:27-28; OV:307; LH:710; D-822 |
| Supply voltage: main files 12 V vs 15 V 5 A kits bought; main not updated | C-04; SYS:60-61; BOM:2; D-687 |
| RailSync source: host decision (dedicated command-station output) vs oval (CS-MAIN bus through 1.8 kohm); later host decision waits for this report | C-05; D-412; OV:397, 437; D-589 PQ-111 |
| RailSync loss handler: host decision requires ONRAILSYNCOFF before any live run vs oval none on purpose (a handler removes the firmware's own switch-off) | corrections (D-440 vs OV:689, 695); decisions.md D-440 (line 237) |
| Wellness route: one owner, reversing section with auto-reverser vs host (newer), no reversing section; not final until both agree | C-08; D-554; D-699; D-663 |
| Cleaning rule: safety rules four outputs' feeders vs oval five plugs and node track-side plugs; safety rules in force | C-13; SAF:91-94; MNT:25-28; OV:453 |
| Firmware retry: lap-test notes every 10 s vs oval 40 ms from source | C-14; LAP:473-474; OV:842 |

## Not known

| Item | Source of the gap |
|---|---|
| 15 V supplies maker, earthing, short-circuit behaviour: host at arrival | N-01 |
| Which board is the booster, firmware version: host at arrival | N-02 |
| Track voltage against supply voltage: coordinator, bench | N-04 |
| Trip current 3.0 or 2.0 A: host | N-05; D-822 |
| Stop: where it cuts and which part: host decision; coordinator (author of the stop design) | N-06, N-07 |
| RailSync source; booster use in Phase 1: host | N-08, N-10 |
| Polarity swap device, flip time: coordinator, bench | N-11 |
| Loco currents, keep-alive run-on: host, bench | N-13 |
| Rail resistance (coin test): coordinator | N-14 |
| Tap fuse part: coordinator | N-16 |
| Circuit N17 breaker and what shares it: host | N-17 |
| 24 V supply models, leakage: lift designer, hatch designer | N-18 |
| Control enclosure location: host | N-21 |
| Start-up order between 12, 15 and 24 V supplies: coordinator | N-22; F-35 |
| Isolators arrived: host | N-25 |
| New triangle option named by the host on 27 December: host | N-12 |

## Host answers of 28 December (D-826)

Source for every row: decisions.md D-826 item (3), 01:20 UTC 29 December (18:20 Vancouver, 28 December), host's words: 'that would be the intent. nned to explore this.' Read as: the 24 V main is intended to replace each machine's own 24 V supply; not designed; the stop, fusing and 0 V separation for one supply are being explored (coordinator). No new stop arrangement, fuse value, wire or rating was added. Applied from a Fable check of job p24 (stop section read as current where the power section says to be revised; 202, 204, 301, 701, 710, 901 already marked).

| Change | Source |
|---|---|
| Conflicts table, 'Where the stop cuts', newer source: 'stop design: 15 V and 24 V supply outputs' became 'stop design: 15 V and 24 V supply outputs, drawn for one supply per machine' | D-826 (3); stop design ES:84-85 |
