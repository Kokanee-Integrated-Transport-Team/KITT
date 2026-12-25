# Barrier arms at the two lifts, Phase 1 (proposed)

2026-12-25, second version. Paper only; nothing is powered, bought or built. (E) = estimate. UNVERIFIED = not proven; T-numbers are tests in section 9. A = fridge lift on the bypass. B = unloader on the single main track. "Lift design" = `lift-design/lift-and-hatch-design.md`; its question 6 advised no arms; the host now wants them. A checker found 11 faults in the first version; section 11 says what became of each.

## 1. The design in ten lines

1. Four arms: one at each end of the dead rails at A and at B.
2. They look and move like a Canadian crossing gate: striped, three red lamps, 6 s up, 10 s down.
3. They stop trains, not cars. So no crossbuck. Blue lamp: train held. Flashing amber lamp at the machine: hands out.
4. The dead rails remain the real barrier. The arm shows it.
5. The arms stand inside the lift design's dead rails. No extra rail cuts.
6. By wire: rails live only if both arms are up **and** the machine is clear.
7. By wire: an arm can move only while the rails are dead.
8. At A the arms rest down and rise for the beer train. At B they rest up and come down only for unloading (question 1).
9. Power cut, stop button or lost proof: the arm stays where it is, rails dead.
10. A visit takes about 8 s longer (E).

## 2. Full size against model

| Item | Full size, Canada | 1:87 | We build, and why |
|---|---|---|---|
| Stripes | 406 mm (16 in), red and white, vertical [1] | 4.7 mm | 4.7 mm (0.18 in) |
| Mast to tip | 11.6 m (38 ft) at most [1] | 133 mm | 113 mm (4.4 in); 9.8 m (32 ft) at full size |
| Height when down | 1.1 to 1.4 m (3.5 to 4.5 ft) [1] | 13 to 16 mm | 16 mm (0.63 in) above the rail |
| Arm lamps | three; first 355 to 915 mm from the tip, third at least 2.74 m further, equal spacing [1] | 4 to 10.5; 31.5 mm | 6, 22 and 38 mm from the tip; LEDs 1.6 x 0.8 mm |
| Lamp pattern | tip steady, others alternate [2] | same | same |
| Flash rate | 45 to 65 per minute [1] | same | 55 |
| Lamps before the arm moves | 3 s or more in the old rule [2]; now calculated per crossing [1] | real time | 3 s |
| Down; up | 10 to 15 s; 6 to 12 s [1] | real time | 10 s; 6 s |
| Warning before the train | 20 s or more [1] | | not copied; it warns road users |
| Raised angle | nearly upright [1]; one contact is closed from 83 to 90 degrees, for the flashing lamps [3] | same | 85 degrees |
| Bell | as long as the lamps [1] | | small sounder, off by default: people rest here |
| Mast | 127 mm (5 in) [3] | 1.5 mm | 3 mm plastic; 1.5 mm would break |
| Mechanism | within 650 mm (26 in) of the mast centre [1] | 7.5 mm | dummy box; the servo does not fit |
| Counterweight | steel plates, 380 x 760 mm (15 x 30 in) [3] | 4.4 x 8.8 mm | dummy, under 0.1 g, does no work |
| Bungalow (equipment hut) | no size found | | 34 x 30 x 36 mm, hides the servo |

**What railways put across a track:**

- **Derail:** a lockable device that throws a car off the rail. Trains must stop short of it; a special derail shows a red "D" on yellow [4]. Alberta wants a yellow "DERAIL" sign beside it [5].
- **Blue flag, with a blue light at night:** people are working at the equipment; it must not be moved or coupled to [4].
- **Gates at plant entrances:** a US rule says stop first, and see that the gate is "completely open and secure" [6]. No Canadian text found.

So a crossing arm across a **track** is real parts in an unusual place. The honest version is an industrial loading track: gate, blue lamp, and a sign at each rail cut.

- **Blue says "train held", never "machine running".** To a railway person blue means that people may be at the train. So blue is lit from HOLD until RELEASE while a train stands there and the rails are proven dead. It is an imitation; no worker hangs it.
- **Flashing amber at the machine says "hands out".** It starts with blue, before the machine has its permission, and ends when the permission is off and the machine is proven clear. It covers the machine at the track, not the wall lift below. A dark lamp proves nothing: it may be broken.
- **Label at A and B:** "Blue: train held. Amber flashing: machine moving, hands out. To reach in: press the stop first."
- **Sign at the rail cut:** yellow and upright like a derail sign, but worded "STOP. DEAD RAIL". A real derail stops a pushed or rolling car; dead rails do not (section 7).

## 3. How many arms, and where

| | A | B |
|---|---|---|
| Arms | A-1, A-2 | B-1, B-2 |
| Distance from the can's place | 0.45 m (18 in) | 0.48 m (19 in) |
| Dead rail in front of the arm | 0.375 m (15 in) | 0.62 m (24 in), **if** the section grows from 1.97 to 2.20 m (87 in) |
| Needed without keep-alive (E) | beer train 0.34 m | FREIGHT-01, pulled, 0.56 m |
| Margin (E), UNVERIFIED (T10) | 0.035 m (1.4 in) | 0.06 m (2.4 in) |
| At rest | down, rails dead | up, rails live |

A locomotive with a 3 s keep-alive (stored power) would touch the arm but stop before the machine (E). Such locomotives stay barred until measured.

**Why B rests up:**

- Every train passes B, about every 2 min (E). That uses up the 5,000 tested cycles in a week of running. Resting up: one cycle per can.
- Down by default does not fit the 60 s limit: FREIGHT-01 needs about 40 s at Slow (0.103 m/s), with lead time and lowering about 64 s (E).
- At B every train is a right train, except while the unloader works.

**Price at B:**

- Two rules change: "down by default" and "60 s".
- The arms are down across the only main track at every unloading. A power cut, a stop or a restart in that time leaves them down. **The loop then stands until a person looks and presses RESET B.** With the lift alone, a RELEASE was enough after a restart.

Until the owners agree, build A first.

**If an arm does not rise:** after 8 s RONALD orders one more try; after about 20 s FAULT, and the operator is called.

- **At A** the main track stays open; only loading waits.
- **At B** the loop stands. The screen says: "LOOP STOPPED. Arm B-1 is not up. Look for a hand, a can or a train. Lift the arm, push in the red pin, press RESET B, then release B on the screen." The pinned arm presses its own "up" switch, so trains run again. Unloading stays off until the repair.

## 4. Movement, step by step

Times are (E). Step = step in the lift design, 5.1 and 5.2.

| Loading at A | Arms and lamps | Step |
|---|---|---|
| Rest | down; only the tip lamp on | rails dead |
| 0 s, train 1 m before the signal | lamps flash, both arms rise | 3, 4 |
| 6 s | both proven up, arm lamps dark | |
| 8 s | RELEASE, rails live, signal red over yellow | 3 |
| 23 s | can car at its place, speed 0 | 5 |
| 24 s | HOLD, rails dead, signal red over red, arm lamps flash; blue on, amber flashes | 6 to 9 |
| 27 to 37 s | arms come down **while** the machine works | 10, 11 |
| Machine clear | amber off, arms rise, 6 s | 13, 14 |
| 2 s after both are up | RELEASE, blue off, train leaves | 15, 16 |
| Section empty for 3 s | HOLD, 3 s warning, down in 10 s | 17 |

The 60 s timer runs about 38 s on entry and 34 s on exit; it runs out between 52 and 58 s.

**Limit on entry:** after HOLD the arms still need 13 s (3 s warning, 10 s down). So HOLD must come within 39 s of the start of the raise, and the can car must be at its place within **38 s**. Planned: 23 s. Later is a run-out with nothing broken, and a person must reset.

**A beer train driven by hand** first stops at the signal, and only then do the arms rise. It then needs about 29 s, with 8 s for the driver to react (E): 9 s to spare. UNVERIFIED (T5). Starting the raise later for an automatic train gains under 2 s, because the rails must be live before the train reaches the cut.

| Unloading at B | Arms and lamps | Step |
|---|---|---|
| Rest | up, dark | 1, 2 |
| HOLD | blue on, amber flashes; 3 s warning, 10 s down | 3, 4 |
| Plates open, permission off | amber off, arms rise, 6 s | 8, 9 |
| 2 s after both are up | RELEASE, blue off, train leaves, arms stay up | 9, 10 |

**Added (E):** on arrival 0 s, or up to 8 s if the raise starts late. On leaving 8 s at each place (6 s up, 2 s wait). The can comes 8 s later, on an order of 2.4 to 2.8 min; the train is away 16 s later. FREIGHT-01 waits 8 s longer per can.

**The machine does not wait for the arms to come down:** its lock is the dead rails. If it is clear before the arms are down, the arms first finish their way down and then rise; at A the timer needs that.

An arm comes down only while its own light beam is clear; otherwise it stops, and goes on 2 s after the beam clears. Three stops: FAULT.

## 5. Electronics

Added to the lift design's two clear lines (K-R1, K-R2 = rail relays; K-H = hold relay; [ ] = A only):

```
line 1: 12 V - T1 - SR-3 -+- S-CLR1 -(S1)- UP arm 1 -(U1)- [K-TMR] ---------- K-H - K-R1
                          +- K-ARM coil - 0 V
line 2: 12 V - T2 - SR-4 --- S-CLR2 -(S2)- UP arm 2 -(U2)- [K-TMR] - [HUT] -- K-H - K-R2
servos: 12 V - K-ARM - K-R1 rest - K-R2 rest - two 5 V converters - gates - servos
yellow: 5 V - K-R1 work - K-R2 work - resistors - yellow lamps
```

- **K-TMR**, 60 s timer relay: starts when either arm leaves "down", opens both lines at 55 s, latches until RESET A with both arms down. After a run-out: a person looks and presses RESET A, the arms come down on an order, and a second press clears the timer. Circuit: `zone-arms-servo-design-2026-12-24.md` 5.3, with finding R1 corrected.
- **K-ARM**: stop button or frozen program takes the servo power away. A welded K-ARM is found only by test (T4).
- **K-R1, K-R2** become six-pole relays: three working contacts (two rails, yellow lamps), three rest contacts ("rails dead" lock, report to the node, servo power).
- **HUT**: section 8.

| Relay, 12 V coil | Where | Type | Coil [7] | Socket [7] |
|---|---|---|---|---|
| K-R1, K-R2 | A and B, 4 in all | G7SA-3A3B | 41.7 mA | **P7SA-14**, was P7SA-10 |
| K-TMR | A, 1 | G7SA-2A2B | 30 mA | P7SA-10 |
| K-ARM | A and B, 2 in all | G7SA-2A2B | 30 mA | P7SA-10 |

At A the four coils draw 144 mA through the 0.25 A fuse of the clear lines. Terminal numbers and coil plus: read the sheet's drawing before wiring (T4). The lift design's parts list and contact lists change with this.

| Per arm | Choice |
|---|---|
| Servo | turnout model (AD002), powered only during a move, own 5 V converter |
| Switches | UP closed from 75 degrees (12 V, 42 mA); DOWN closed below 3 degrees |
| Lamps | 3 red and 1 blue LED, 1 kilohm each, about 3 mA. One amber LED at each machine, about 10 mA, 60 flashes per minute |
| Beam | across the track under the blade; the lowered blade covers it (blade present) |
| Signal | standard two-head mast: red over red = stop, red over steady yellow = restricting; upper red always lit |

| Pins (65 usable) | | Count |
|---|---|---|
| Servo signal; gate | D5, D8; D9, D12 | 4 |
| DOWN; U1, U2 | D39, D40; D41, D42 | 4 |
| Arm lamps, both arms together | D43 to D45 | 3 |
| Beams: sender, two receivers | D46; D47, D48 | 3 |
| Signals | A2, A3, A7, A14 | 4 |
| Blue; sounder; amber | A15; D14; D15 | 3 |
| A only: entry reader; timer; HUT | D16, D17; D24, D27, D33; D36 | 6 |

**A: 37 + 27 = 64, 1 spare (A6). B: 42 + 21 = 63, 2 spare (D16, D17).** It fits, but is full. Two more lamp chips (TBD62083APG, 8 channels each), 11 channels used.

**Power:** node 0.75 A at 12 V, 1.7 A with both servos stalled (E; stall current unknown). Fuse 2 A.

| Wire, up to 1 m (3 ft) | Size | Connector |
|---|---|---|
| Servo | 0.33 mm² (22 AWG) | 3-pin servo plug |
| UP; HUT | 0.20 mm² (24 AWG), own cables | KK, 2 and 3 poles |
| DOWN; beam | 0.20 mm² (24 AWG) | XH, 2 and 6 poles |
| Lamps | 0.13 mm² (26 AWG); along the blade 0.1 mm enamelled (38 AWG) | XH, 5 poles |
| Amber lamp, up to 3 m (10 ft) | 0.20 mm² (24 AWG) | XH, 3 poles, one empty |
| K-ARM coil, from contact SR-3 on the machine card, up to 3 m (10 ft) | 0.20 mm² (24 AWG), own cable | KK, 5 poles, three empty |
| Signal | 0.08 mm² (28 AWG) ribbon | 10-pin, as turnout masts |

## 6. Mechanics

Pivot 88 mm (3.5 in) from the track centre, on the wall side, 16 mm above the rail. The tip reaches 25 mm past the centre.

**Shield:** two fixed quarter discs of clear plastic, radius 45 mm (1.8 in), one on each side of the plane in which the blade swings, 4 mm apart. They cover the blade root at every angle from 5 degrees below "down" to 95 degrees. Mast, dummy box and bungalow stand outside the gap. So nothing can be squeezed nearer than 45 mm to the pivot, and the clear plastic keeps the look.

**Bending neck:** 46 to 61 mm from the pivot, just outside the shield. Inside it, the blade could not bend when a train runs into it. This is why the pivot moved out by 18 mm (0.7 in) and the blade grew by the same. A bent blade then lies 32 mm (1.3 in) from the track centre, clear of the outline.

| Printed part, per arm | mm (in) |
|---|---|
| Blade, two colours | 113 x 3 x 1.2 (4.4 x 0.12 x 0.05) |
| Bending neck in the blade | 15 x 6 x 0.5 (0.6 x 0.24 x 0.02) |
| Hub with switch cams, stops, pin hole | 20 diameter x 12 (0.8 x 0.5) |
| Bungalow over servo and hub | 34 x 30 x 36 (1.3 x 1.2 x 1.4) |
| Two shield discs, clear, quarter circle | radius 45, 1 thick (1.8; 0.04) |
| Mast; dummy mechanism | 3 diameter x 60; 8 x 8 x 12 (0.12 x 2.4; 0.3 x 0.3 x 0.5) |
| Two tray edges, one each side of the track | 150 x 2 x 12 high (5.9 x 0.08 x 0.5) |
| Red pin | 3 diameter x 25 (0.12 x 1.0) |

| Force | Tip, 113 mm | Edge of the shield, 45 mm | Limit |
|---|---|---|---|
| Down, through a soft spring of 6 to 17 mN·m | 0.16 N (0.03 lbf) | 0.39 N (0.09 lbf) | 0.5 N |
| Up, servo direct, 204 mN·m at 5 V (E) | 1.8 N (0.41 lbf) | 4.5 N (1.0 lbf) | 5 N |
| Train bending the blade aside | 0.3 to 0.4 N (E) | | 0.5 N wanted |

The 204 mN·m come from a seller's 196 mN·m at 4.8 V, raised in step with the voltage. Upward margin at the shield is about 9 % (T2). If the servo turns out stronger, the shield grows. At 20 mm from the pivot it would be 10 N: hence the shield. A person can always lift the blade.

**Clearance**, outline 45 x 80 mm (1.8 x 3.1 in): raised tip 56 mm (2.2 in) away and 129 mm (5.1 in) above the rail; at 75 degrees, where "up" is lost, 36 mm (1.4 in); shield 20 mm (0.8 in). Lowered tip 13.5 mm (0.5 in) from the outline on the next track, at 61 mm centres. A usual 66 mm can, standing, is wider than this outline: then 26 mm remain at 75 degrees, 10 mm at the shield, and 3 mm to the next track. Measure first.

**Tray:** edges 30 mm (1.2 in) from the track centre, just below the blade. Holds a full can: UNVERIFIED (T7).

## 7. Single faults

| Fault | What happens | Dead section |
|---|---|---|
| Stuck up | "down" missing: FAULT, no more beer there | dead for the visit, by relay and machine switches |
| Stuck down | second try, message, pin | dead by wire |
| Half way | FAULT after 8 s (up) or 14 s (down) | dead by wire |
| Blade missing | "down" but beam clear: FAULT | works normally |
| UP switch stuck closed | found by the program whenever that arm is down: U1 or U2 lit with DOWN closed: FAULT, K-H stays open | **not covered by wire:** if only the other arm rises, both lines are closed. A train would push the lowered blade aside |
| DOWN switch stuck closed | FAULT; the other arm's switch keeps the timer running | goes dead |
| Lamp dead | not sensed; monthly look | no effect |
| Servo jitter at power-up | gate off; no servo power while rails are live | dead whenever the arm can move |
| Train under a falling arm | beam stops it; if not, 0.16 N on the roof | already dead |
| Hand under the arm, coming down | at most 0.39 N, the weight of 40 g | dead |
| Hand over the arm, going up | at most 4.5 N at the shield, 1.8 N at the tip; FAULT after 8 s | dead |
| Arm knocked off "up" | train stops; new RELEASE needed | dead at once, by wire |
| Power cut in mid-stroke | arm stays; nothing moves until RESET and a new order | dead |
| **Power cut, stop or restart while the arms at B are down** | arms stay down across the main track; the loop stands. A person looks and presses RESET B; the arms rise on a new order | dead |
| Timer runs out (A), also from a train slower than 38 s | a person looks, moves the train by hand if it stands under an arm, then RESET A (section 5) | dead until RESET |
| Blue or amber lamp dark | not sensed; the label says "press the stop first" | no effect |
| Unpowered servo does not hold | arm sinks, "up" opens; servo rejected (T1) | dead |

Dead rails cannot stop cars pushed ahead of a locomotive, so nothing is pushed through B.

## 8. Is it the right train?

| Proof | At A | At B |
|---|---|---|
| Arms up, machine clear, no stop, program alive | wired | wired |
| Not longer than 60 s | wired | none (question 1) |
| Points set and locked | bypass hut closes HUT | no points |
| It is the beer train | the node's entry reader **and** the hut's reader, each compared with RONALD's order | tag under the can car, before the unloader may move |

A hand-driven beer train needs the same proofs; how its driver asks for the route, and how the node knows that the train stands at the signal, is not designed.

**Honestly:** identity rests on software; "proven in hardware" is met only for arm, machine and time. At A two controllers must agree before the rails go live; on the way out the hut proves only the points, and the node remembers who came in. A reader in reach of the entry hut: UNVERIFIED.

## 9. Bench tests

Only after the emergency stop is finished and the power ban lifted.

| No. | Test | Pass |
|---|---|---|
| T1 | Unpowered servo, three angles, 10 mN·m, taps | moves under 1 degree |
| T2 | Force down and up, at the tip **and at the shield edge (45 mm)**, five angles, servo at 5 V; along the track. A 12 mm test finger from all sides | 0.5 N; 5 N; 0.5 N along the track; the finger does not reach the blade nearer than 45 mm |
| T3 | 50 strokes, timed | 6 to 7 s up, 10 to 11 s down |
| T4 | Each contact opened or bridged, K-ARM too; relay sheet and coil checked. **By name: UP 1 bridged, arm 1 down, arm 2 up; then the same with UP 2** | rails dead each time, by wire or, for a bridged UP, by FAULT before RELEASE; no servo power while live |
| T5 | Timer, 20 runs; false "down" of 50, 200, 1000 ms. Then 20 arrivals, automatic and by hand | 52 to 58 s; every false pulse latches; can car at its place within 38 s of the raise |
| T6 | Power on and off, 20 times, three angles | moves under 2 degrees |
| T7 | Full can rolled off a car, 10 times each side | caught |
| T8 | Beam: blade down, up, removed; every car | right 100 times |
| T9 | 5,000 cycles, then T1, T2; UP switch at 42 mA | all pass; under 0.5 ohm |
| T10 | Run-on of each locomotive and of FREIGHT-01, 20 times | stops before the arm, 0.03 m (1.2 in) or more left |
| T11 | Arm blocked: message, pin, RESET | loop free in 3 min |

## 10. Open questions

| # | Question | Recommendation |
|---|---|---|
| 1 | May B's arms rest up, without the 60 s limit? | **Yes.** The wired "arms up and machine clear" stays. The price of arms at B: after a power cut, stop or restart during an unloading, the loop stands until a person presses RESET B |
| 2 | Lengthen B's dead rails to 2.20 m (87 in)? | **Yes**, before track is laid |
| 3 | Signal beside the arm (as decided) or at the rail cut? | **At the cut**; a train must see it before dead rail |
| 4 | Crossbuck? | **No.** Blue "train held", amber "hands out", and a yellow sign "STOP. DEAD RAIL" |
| 5 | Bell? | **Fit it, switched off** |
| 6 | Raise while the machine still clears? | **Later**; saves 3 to 6 s |
| 7 | Real can and car size; room on the wall side, 88 mm (3.5 in) to the pivot plus the hut? | **Measure before drawing** |

## Sources

1. Transport Canada, Grade Crossings Standards, July 2014, articles 12 to 16, figures 12-1 and 12-2, municipal copy: https://www.strathcona.ca/files/files/at-tas-grade-crossing-standards.pdf. The current edition could not be opened: https://tc.canada.ca/en/rail-transportation/standards/grade-crossings-standards
2. C.R.C. c. 1183, **repealed 2014**, seen only as a search extract: https://laws-lois.justice.gc.ca/eng/regulations/C.R.C.,_c._1183/. Steady tip lamp in current rules: UNVERIFIED.
3. Siemens S-20 gate manual: https://assets.new.siemens.com/siemens/assets/api/uuid:aab0efbb-4744-4ca2-9558-5e6ad8905f75/crossing-gate-model-s-20.pdf
4. CROR rules 26 and 104.5, June 2020 copy; newer editions exist: https://www.railcan.ca/wp-content/uploads/2020/06/CROR-English-June-24-2020.pdf
5. Alberta, derail device: https://www.alberta.ca/derail-device
6. NTSB RIR-22/02, quoting GCOR 7.10: https://www.ntsb.gov/investigations/AccidentReports/Reports/RIR2202.pdf
7. Omron G7SA sheet J120: https://assets.omron.eu/downloads/latest/datasheet/en/j120_g7sa_relays_with_forcibly_guided_contacts_datasheet_en.pdf

AREMA, CSA: not opened.

## 11. Faults found and fixed

A checker read the first version: 2 major and 9 minor faults. I checked each against the sums, the lift design, the stop design and the sources. Nine are accepted, two in part (6 and 10). "Fixed" means on paper.

| # | Fault | Result |
|---|---|---|
| 1 | Major. The small shield left the rising blade root open: 10 N at 20 mm, 13 N at 15 mm | **Accepted.** Two clear quarter discs, radius 45 mm. The proposed 40 mm would not do as it stood: at the old pivot it would touch a standing 66 mm can, and the bending neck would sit inside the shield and could not bend. So the pivot is now at 88 mm, the blade is 113 mm long, and the neck lies outside. A force-limiting spring for the way up was not chosen: it stores energy, and the blade could jump when a hand lets go |
| 2 | Major. Blue was lit while the machine moved, and to a railway person blue means people may be there | **Accepted.** Blue is "train held" from HOLD to RELEASE; amber at the machine is "hands out". One pin each (D15). Added: a dark lamp proves nothing, so the label says "press the stop first" |
| 3 | A "DERAIL" sign claims a protection that dead rails do not give | Accepted. "STOP. DEAD RAIL" |
| 4 | 196 mN·m is the figure at 4.8 V, not at 5 V | Accepted. 204 mN·m (E). It gave 5.1 N at 40 mm; now 4.5 N at 45 mm |
| 5 | Times did not add up; not said if the unloader waits for the arms | Accepted. 2 s after both arms are up, at A and B: 8 s at each place, so 16 s, not 13 s. The can itself comes only 8 s later. The machine does not wait |
| 6 | The timer limits a slow train; not said | **Accepted, one part rejected.** The limit is stated: 38 s for the car, 39 s for HOLD. Rejected: "raise later widens the margin". It gains under 2 s, else the train meets dead rails at the cut. Instead a hand-driven train stops at the signal first |
| 7 | UP switch stuck closed is not covered by the other line | Accepted. Reworded; named in T4. Two-pole switches in both lines would cover it by wire. Not taken: the program sees the fault each time the arm is down, and the harm is a bent-aside blade |
| 8 | A power cut or stop with the arms at B down stops the loop until a person comes | Accepted. Row in section 7, price in section 3, question 1 |
| 9 | Margins of 10 and 35 mm rest on estimates | Accepted. Section at B 2.20 m: 60 mm. Both marked (E) and UNVERIFIED (T10) |
| 10 | "Up" contact is not the name in the Siemens manual | **Accepted, one part rejected.** The name is gone. But both tables of the manual give this contact to the flashing lamps (one as "spare, suggested for them"); the bell has the next one, 5 to 90 degrees. The checker read that table one line off |
| 11 | Six-pole relays need another socket; the timer relay and the servo power relay were missing from the parts | Accepted. The Omron sheet confirms P7SA-14 and 41.7 mA, so this is no longer an estimate |

**Found while correcting:** the names K-T and K-V of the first version are now taken by the stop circuit; here they are K-TMR (60 s timer) and K-ARM (servo power). The K-ARM coil needs its own cable from the machine card, because W10a has no free core. The old shield also stood where the tray edge is. After a timer run-out, the way back to "arms down" was not described; it is now in section 5.

**Not checked:** the aspect pictures for the signal, source 2, and every figure of the servo (no maker's sheet found). No scale drawing exists yet.
