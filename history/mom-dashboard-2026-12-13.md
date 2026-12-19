# Mom's dashboard, frozen 2026-12-13 (history)

Source: https://claude.ai/artifact/7RsDPgijtgSHBCysaAA8Et (owned by matthew-wahl-FLOW's account), exported by Ron on 2026-12-18.
Mom era, unverified. Every `local_*` session ran on the KITT Pi, which failed on 2026-12-15; none can be reached.
Personal names are replaced by a GitHub login or `[person]`. Supervisor assignments are left out on purpose.
This is history, not instructions. Current state is in `family/`, `decisions.md` and `questions.md`.

## Owner answers recorded on Mom's dashboard

Rows in the shared `answers` collection. That collection's write rule was `owner`, so only the owner account could write them. Owner dashboard uid: `u_e0l3Dlyz9f3qWjWbT8TGCA`.

| Row id | Date (UTC) | Question | Answer |
|---|---|---|---|
| `cirkitt-designer-pr-89` | 2026-12-12T20:57 | Merge PR 89 (Cirkitt Designer: the wiring as a circuit, DC current on every wire)? | Approve |
| `cirkitt-designer-pr-90` | 2026-12-12T20:57 | Merge PR 90 (Cirkitt Designer: Falstad-style animated current view)? | Approve |
| `cirkitt-designer-pr-91` | 2026-12-12T20:57 | Merge PR 91 (Cirkitt Designer: the virtual oscilloscope (Simulate → Scope))? | Approve |
| `cirkitt-designer-pr-92` | 2026-12-12T20:57 | Merge PR 92 (Cirkitt Designer: DCC packets on the scope, decoded back)? | Approve |
| `epicac-merge-87-102` | 2026-12-12T23:53 | Merge PR 87 (EPICAC design and read-only USB watcher) and PR 102 (blue beer-order breathing row)? Mom reviews 102 and 87's new fixes first. | Yes, merge both |
| `mega-feed-autostart-merge-74` | 2026-12-12T23:53 | Merge PR 74 (mega_feed starts by itself at login)? Mom reviews it first. Turning the service on is a separate yes in its session. | Yes, merge it |
| `mega-combined-merge-111-86-109` | 2026-12-12T23:53 | Merge PR 111 (fixes a flaky test; one test line), then PR 86 and PR 109: the new Mega firmware kitt_mega 2 with the temperature-bar feed (MAJOR: new firmware version). Mom has checked 111 and reviews 109 before merging. | Yes, merge 111, 86, then 109 |
| `cirkitt-designer-merge-93-98` | 2026-12-12T23:54 | 88–92 are approved. Also merge the rest, in order: 93 (LIVE, read only), 94 (Test, passive commissioning), 95 (safe temp files), 96 and 98 (wiring: temperature bar, lamp, RFID, own supplies), 97 (PCB notes), 120 (Mega regulator heat check)? Mom reviews each first. | Yes, merge them all |
| `pi-temp-lights-merge-131` | 2026-12-13T04:21 | Merge PR 131 (docs only: the temperature bar on driver board 0x43 per your hut-0 map) once Mom has reviewed it? | Yes, merge it after review |
| `device-inventory-merge-inventory-chain` | 2026-12-13T04:22 | Merge the inventory chain once Mom has reviewed it, in order 104 → 110, 119, 128, 85 → 132 (procurement list, driver-board channels, hut bench parts, six-hut plan, temperature bar, then the hut-0 map)? | Yes, merge after review |
| `track-laps-throttle-lap-staged` | 2026-12-13T04:39 | PR 134 throttle lap, any roster loco up to step 60 (your answer). No loco has run above step 24 yet, and the real speed at 60 is unknown. Do the first runs in stages, timing a lap at each step (24, 36, 48, then 60)? | Yes, staged: 24, 36, 48, then 60 |
| `block-controller-hut-lamps-ends` | 2026-12-13T04:41 | Street lamps: huts at the beer-loading end use Creston's sunset, the unloading end Vancouver's. Which huts count as which end, and what do huts in between use? (Until set, their lamps stay off.) | I'll say once the spots are set |
| `block-occupancy-lights-merge-block-lights` | 2026-12-13T04:42 | MAJOR: merge the block status lights once Mom has reviewed them: PR 117 (logic), 118 (fixture), 133 (inventory) and 139 (Mega firmware output on board 0x46; flashing stays a separate yes)? | Yes, merge after review |
| `device-inventory-hut0-link` | 2026-12-13T04:42 | Should hut 0 (the test table's Mega) keep talking to the Pi over USB, or move to RS-485 like the planned huts? (You said keep the one-Mega setup working; USB is today's path.) | Stay on USB for now |
| `kitt-link-app-night-mode` | 2026-12-13T04:42 | Night mode for KITT LINK: A) dark window with the track drawings kept light, exactly as now (recommended), or B) dark drawings too, with night versions of the track colours (occupied becomes light blue)? | B: dark drawings too |
| `people-supervisors-stats-correction` | 2026-12-13T04:43 | Statistics peaks: there's a +23-beer correction, bigger than all timed orders together. Keep corrections out of the busiest-hour/day/month peaks (as built), or count each one at the time it was recorded? | Keep corrections out of peaks |

## Family records (37)

### fridge: Fridge (COLD-01)

- status `waiting`; group Beer Delivery; PRs #99; session `local_f9d3f41c-7256-448d-9da6-5dd6ca04db2f` (dead Pi)
- Overlaps: track-lift, epicac, device-inventory
- Doing: PR 99: research notes on temperature, humidity and can-inventory sensors (docs only), marked pending the elevator handover. Paused until that handover comes.

### plan-bos: Beer Ordering Station (BOS-01)

- status `planned`; group Beer Delivery
- Overlaps: people-supervisors, equipment-tags
- Doing: The manual RFID scanner people use to order a beer (separate from the loco-ID RFID). Some work is done elsewhere. Waiting for your handover file before a session starts here.

### plan-delivery-runs: Beer Delivery Runs

- status `planned`; group Beer Delivery
- Overlaps: plan-fridge, plan-elevator, track-laps, kitt-link-app
- Doing: Turn a beer order into a supervised delivery run: dispatcher, beer-train assignment, the precise stop at the delivery spot, and the order queue in KITT LINK.

### plan-elevator: Beer Elevator

- status `planned`; group Beer Delivery
- Overlaps: plan-fridge, plan-delivery-runs, device-inventory
- Doing: In progress elsewhere. Waiting for your handover file (STLs, logic, components) before a session starts here. It carries the can between the fridge and the train.

### track-lift: Track Lift

- status `waiting`; group Beer Delivery; PRs #105; session `local_22b6ce9c-782a-4e79-bee7-c1aa3d18faa7` (dead Pi)
- Overlaps: fridge, track-laps, device-inventory, control-enclosure
- Doing: PR 105 updated for your answer: the lift gets its own Mega board, wired like the huts (RS-485 on Serial1, its own 9 V supply, polled by the Pi). If it loses the Pi, the lift and every signal into it show Stop; mid-move it stops and latches a fault. Nothing bought or flashed.
- Waiting on: Heights; the lift's spot on the test table; photos; the beer train's length and weight; the can size; questions Q2–Q9 in the doc; is 9 V into the lift board's VIN right, and which supply?

### block-occupancy-lights: Block Occupancy Lights

- status `waiting`; group Control & Lights; PRs #117, #118, #133, #139; session `local_9eaf646a-b164-49e7-8c6d-8c98248daeb5` (dead Pi)
- Overlaps: detectors-rfid, mega-combined, turnout-stop-lights, track-laps
- Doing: Block status lights ready: PR 117 (Pi logic + design), PR 118 (5-LED trackside fixture), PR 133 (inventory, after Pin Map's 132), and Mega Firmware's PR 139 (the Mega side on board 0x46; MAJOR: a new Mega output). Nothing wired, bought, printed or flashed.
- Waiting on: Which PCA9685 breakout; resistor values; the red self-flashing LED model (6 to buy); the Mega supply voltage; the LED kit's specs/diameter; the AVR watchdog bench test.
- Open question `merge-block-lights`: MAJOR: merge the block status lights once Mom has reviewed them: PR 117 (logic), 118 (fixture), 133 (inventory) and 139 (Mega firmware output on board 0x46; flashing stays a separate yes)? Options: Yes, merge after review / Not yet

### epicac: EPICAC Activity Lights

- status `waiting`; group Control & Lights; PRs #87, #102, #108; session `local_bcb24751-80d7-4230-8876-c42b81a1190a` (dead Pi)
- Overlaps: device-inventory, cirkitt-designer, mega-combined, pi-temp-lights
- Doing: PR 87 (design + read-only USB activity source) has Mom's fixes in. PR 102: the blue beer-order row. New: EPICAC's own 94 × 114 mm panel on the enclosure's front wall, apart from the temperature and power lights, lights clamped by a screwed retainer plate. It asked the enclosure for 70 × 55 × 35 mm behind it, enough for any driver choice.
- Waiting on: PRs 87 and 102 are approved; Mom's review is running. The enclosure keeps a small USB Mega for EPICAC (your answer). Still open: what the third row shows, whether spare rows stay dark, the LED kit, the driver board.

### mega-combined: Mega Firmware & Power Lamp

- status `waiting`; group Control & Lights; PRs #109, #111, #139, #143; session `local_580bea9c-4a3e-4ab9-88f9-c77a77547507` (dead Pi)
- Overlaps: device-inventory, detectors-rfid, cirkitt-designer
- Doing: PR 109 (kitt_mega 2, bar on board 0x43) is getting small fixes after Mom's review. PR 139 (MAJOR): block lights on board 0x46. New PR 143: the Mega's hardware watchdog, so a stalled Mega resets within 2 s and the lights go dark with “Mega lost” flashing, instead of freezing. Includes a bench sketch that checks this board's bootloader survives a watchdog reset. Nothing flashed; the boards aren't wired.
- Waiting on: Merge order 111 → 109 → 117 → 139 → 143, each after Mom's review. Flashing kitt_mega 2 (and the watchdog bench sketch) needs your yes here, with a backup first.
- Open question `mega-watchdog`: Turn on the Mega's watchdog? A stall of more than 2 s resets the Mega, so the lights go dark and “Mega lost” flashes instead of freezing. First a bench test that this board's bootloader survives a watchdog reset. Flashing still needs your yes in this session. Options: Yes, after the bench test passes / Not yet

### mega-feed-autostart: Mega Feed Autostart

- status `waiting`; group Control & Lights; PRs #74
- Overlaps: mega-combined, kitt-link-app
- Doing: PR 74 is up to date with main and 1285 tests pass. It starts mega_feed at your desktop login (a systemd user service) and restarts it only if it crashes. Once on, the Mega reset recovery runs unattended too. Stop it before any Mega upload. Installing and enabling it is a separate hardware yes, typed in this session.
- Waiting on: PR 74 is approved; Mom's review is running. Turning the service on stays a separate yes in this session.

### pi-temp-lights: Pi Temperature Lights

- status `waiting`; group Control & Lights; PRs #86, #131; session `local_4b107451-4c50-43f4-bb31-4fe7c226c842` (dead Pi)
- Overlaps: mega-combined, device-inventory, cirkitt-designer
- Doing: PR 131 (docs only) moves the temperature bar to your approved hut-0 map: driver board 0x43, channels 0–9, its own enable line on D5, thermometer placement and ribbon pinout.
- Waiting on: LED size: 3 mm or 5 mm? The Adafruit board's enable pull-down is being checked by Datasheets.
- Open question `merge-131`: Merge PR 131 (docs only: the temperature bar on driver board 0x43 per your hut-0 map) once Mom has reviewed it? Options: Yes, merge it after review / Not yet

### servos-turnouts: Turnout Servos

- status `done`; group Control & Lights; session `local_4dfef8ba-34f0-435f-acfe-7d4c84b5ac79` (dead Pi)
- Overlaps: device-inventory, cirkitt-designer, admin-dev-modes, plan-ir-sensors
- Doing: Finished: your no-Maestro decision moved the servo work into Block Controller Hut's turnout design. It handed over the servo side: end points kept in config, nothing moves at power-up, and the PCA9685 only sends pulses, so each turnout needs a point-position sensor to know where it really is. No PR, no port opened, no servo moved. Ready to archive.

### turnout-stop-lights: Turnout Stop Lights

- status `working`; group Control & Lights; PRs #129; session `local_88498a9a-86d2-4c7b-9714-635409f87c35` (dead Pi)
- Overlaps: block-occupancy-lights, servos-turnouts, device-inventory, cirkitt-designer
- Doing: Draft PR 129 (CROR signals) is being revised after Mom's review. Each signal must pick its aspect from what the next signal shows (Clear only when the next is Clear), and points must be locked while a signal is cleared (with Block Controller Hut). Also: the lift has to be ready for any train entering it, and stale or failed inputs show Stop. Your questions come once it's fixed.
- Waiting on: After Mom's check: approve the aspects and the three signals per turnout; approve the beer special instructions and say where the load and delivery spots are; flash rate about once a second?; a photo of the LED box (needs 16 red, 16 yellow, 16 green); is 436 Restricting wanted at all?

### block-controller-hut: Block Controller Hut

- status `working`; group Full-Size Layout; PRs #121, #122; session `local_86d00adf-612b-496a-82a8-87c1a9dd3ffc` (dead Pi)
- Overlaps: full-size-layout, control-enclosure, turnout-stop-lights, block-occupancy-lights
- Doing: PR 122 (hut CAD, nothing printed): wires now enter each hut through realistic removable covers on a concrete pad. A pad-mounted transformer cabinet with conduit to a meter base, a comms box and a ground rod hides the 12 V + Cat5e. A pull box covers the track feed and a junction box the local leads; each cover is also the strain relief. Street lamps: 3 warm-white per hut, on a spare driver-board channel, off unless it's known to be night. Also PR 121 §6 locking.
- Waiting on: Street lamps: Creston sun times for the beer-loading end, Vancouver for the unloading end (your answer). Which huts count as which end? How many lamps, pole style, LEDs, print method, the Pi-offline 24 h rule, and the hut-0 mega_feed write path (your yes). Locking: Q10 (manual release with the Pi offline), Q11 (approach time). When does hut 0 move from USB to RS-485?
- Open question `lamps-ends`: Street lamps: huts at the beer-loading end use Creston's sunset, the unloading end Vancouver's. Which huts count as which end, and what do huts in between use? (Until set, their lamps stay off.) Options: I'll say once the spots are set / Split at the middle of the table

### full-size-layout: Full-Size Layout Design

- status `waiting`; group Full-Size Layout; PRs #101; session `local_1b82b651-3c12-4368-ae3b-794351ae622a` (dead Pi)
- Overlaps: block-controller-hut, device-inventory, cirkitt-designer, track-laps
- Doing: Planning everything we do on the test table for the 170 ft layout: power districts, detection, RFID, turnouts, lights, many Arduinos, the beer chain. Waiting for your floor plan and wall outlet locations with power specs.
- Waiting on: The floor plan, and wall outlet locations with power specs.

### people-supervisors: People & Supervisors

- status `waiting`; group People & Tasks; PRs #140; session `local_ce7f8761-3fdf-4144-8dfa-5b8b891e909e` (dead Pi)
- Overlaps: kitt-link-app, admin-dev-modes
- Doing: PR 140: the Statistics tab shows totals and peaks (busiest hour, day, month, year) per person and for the whole office, with the category filter. Only KITT LINK orders have real times; untimed beers are counted but left out of peaks, with a note saying how many. Mom's review is running.
- Waiting on: Also: does “entire office” mean everyone (as built) or members only? Tables (as built) or charts? Busiest hour as a calendar hour (as built) or hour-of-day across all days (same for weekday)? A weekly peak, with the week starting Monday? When someone changes category, do past beers move with them (as built)?
- Open question `stats-correction`: Statistics peaks: there's a +23-beer correction, bigger than all timed orders together. Keep corrections out of the busiest-hour/day/month peaks (as built), or count each one at the time it was recorded? Options: Keep corrections out of peaks / Count each correction when it was recorded

### task-3d-printing: 3D print and assemble structures

- status `idle`; group People & Tasks; kind task
- Overlaps: control-enclosure, block-controller-hut, turnout-stop-lights, block-occupancy-lights
- Doing: Printing and assembling the central enclosure, block huts, turnout stop lights and light fixtures once their designs are approved.

### task-arduino-power: Arduino own power supplies

- status `waiting`; group People & Tasks; kind task
- Overlaps: device-inventory, control-enclosure, test-table-wiring, cirkitt-designer
- Doing: Decided: every Arduino gets its own supply (test-table Mega now, every full-size block Arduino). USB is for data only. Arduino supplies go on the CSB1's power bar; LED driver boards and servos get their own 5 V supply. Waiting on the confirm-first questions (Mega input type, ratings, models) before buying, then the physical swap with your yes.

### task-b5b6-shorts: Fix the B5/B6 shorts

- status `waiting`; group People & Tasks; kind task
- Overlaps: detectors-rfid, track-laps, test-table-wiring
- Doing: Hands-on: fix the shorts at B5/B6 that depend on how T3/T4 are set, and record which way T3 and T4 sit now.
- Open question: who supervises this task (options were names; left out).

### task-bd20-b1: Rewire B1's BD20 and retest

- status `waiting`; group People & Tasks; kind task
- Overlaps: detectors-rfid, test-table-wiring
- Doing: Hands-on: rewire the BD20 for B1 (black outside rail through it), then retest so B1 can be commissioned again.
- Open question: who supervises this task (options were names; left out).

### task-bench-tests: Bench and track tests

- status `waiting`; group People & Tasks; kind task
- Overlaps: track-laps, mega-combined
- Doing: Being at the table for hardware checks: the 645 bench test at step 8 or below (hand on track power), the Mega RESET presses, firmware flashes and the lap checks.
- Open question: who supervises this task (options were names; left out).

### task-purchasing: Buy confirmed parts

- status `idle`; group People & Tasks; kind task
- Overlaps: device-inventory
- Doing: Ordering parts on the confirmed shopping list (Hardware Architecture & Pin Map keeps it; nothing is bought before the part choice is confirmed).

### task-wiring: Wire the test table

- status `idle`; group People & Tasks; kind task
- Overlaps: test-table-wiring, cirkitt-designer
- Doing: Running and labelling the test-table wiring to the approved routing plan, and wiring the lights and sensors as each design is approved.
- Open question: who supervises this task (options were names; left out).

### datasheets-pinouts: Component Datasheets & Pinouts

- status `waiting`; group Sensors; PRs #113, #114, #123; session `local_a85ee22a-c0f6-4303-a144-599492af52fd` (dead Pi)
- Overlaps: cirkitt-designer, device-inventory, detectors-rfid, control-enclosure
- Doing: PR 123 (after 113), all sourced: the Mega's barrel jack (7–12 V, centre pin +) and regulator limits; the PCA9685 chip, with the Adafruit 815 board as a candidate; and candidate optocouplers and an RS-485 chip. Finding: 12 V in with about 200 mA of load overheats the Mega's regulator, and 9 V suits it. Candidate Mean Well supplies are listed in the doc.
- Waiting on: Photos of labels, front and back: (1) both USB hubs, and is the second one plugged into the Pi? The Pi sees only one; their power. (2) the mouse underside. (3) the keyboard underside (K540 or K545). (4) the HDMI display label. (5) the Pi case, fan and NVMe adapter. (6) both sides of the Mega Sensor Shield v1.3. (7) every power supply and the power bar. (8) is the Mini Maestro 12 on hand? It isn't plugged in. (9) the Grove RFID board front. (10) the LED box and the lamp resistors' colour bands. A list of the USB cables (type, length) if easy.

### detectors-rfid: Train Detection (BD20 & RFID)

- status `waiting`; group Sensors; PRs #75; session `local_48659500-b702-4431-a30e-48469a88831f` (dead Pi)
- Overlaps: mega-combined, device-inventory
- Doing: PR 75 merged: B1's detector is uncommissioned until the BD20 is rewired and retested. Every block reads UNKNOWN, so automatic runs are refused; driving by hand still works, with a warning.
- Waiting on: Its status questions in its own session: are the B5/B6 shorts fixed? RFID reader pin 17 or 19? Which reader and tags? How to reach 6–8 readers?

### plan-ir-sensors: Turnout Clearance Sensors

- status `planned`; group Sensors
- Overlaps: servos-turnouts, device-inventory, mega-combined
- Doing: An infrared sensor at every turnout that must report “clear” before any throw (unknown counts as blocked). Pick the sensors, wire them to the Mega, and commission each one.

### control-enclosure: Central Control Enclosure

- status `waiting`; group Structures & Wiring; session `local_9e1e817b-7350-451e-96cf-d8bd2880dbb8` (dead Pi)
- Overlaps: test-table-wiring, epicac, pi-temp-lights, mega-combined, datasheets-pinouts
- Doing: Brewery-style enclosure on the west curve. The status panel is approved: one 114 mm square, all lights the same size, dividers, track power in the top-right corner. Power (MAJOR, see POWER.md and the renders page): keep every mains connection inside certified cord-and-plug products. That means a grounded power bar with its own switch and breaker, on a GFCI outlet, feeding certified supplies (CSA/cUL/cETL), one per job, with fuses on every low-voltage branch. Also: a closed mains bay in flame-rated material (no PLA), cord strain relief, a TRACK POWER STOP in the CSB1's DC lead, a shutdown order, and labels. A fused IEC inlet with DIN-rail supplies is not recommended unless an electrician builds it.
- Waiting on: Also: your province; GFCI outlet available?; Arduino supplies (one adaptor each, or a fused branch from a shared supply); add the TRACK POWER STOP button?; mains-bay material (PETG-V0, PC-FR or metal box); which supplies you already have.
- Open question `power-option-4`: MAJOR: power the enclosure only through certified plug-in products: a switched, breaker-protected power bar on a GFCI outlet, certified supplies, and a fuse on every low-voltage branch. No home-built mains wiring. Approve? Options: Yes, certified plug-in products (option 4) / Not yet, I have questions

### test-table-wiring: Test Table Wiring

- status `waiting`; group Structures & Wiring; PRs #106; session `local_81f0d79b-3c70-44b2-8be5-257151ad9fa8` (dead Pi)
- Overlaps: cirkitt-designer, device-inventory, control-enclosure
- Doing: Draft PR 106 (d1cee7b) now holds two stages, each checked and drawn on its own. NOW: one Mega (hut 0) in the enclosure, with its PCA9685 and B1's BD20, a red/black track bus, and logic and servo spines. PLANNED: huts H1–H6 on the RS-485 Cat5e chain, with 12 V pairs. Moving between them only adds wiring, and happens only when you say so. Both pass every check; 1297 tests.
- Waiting on: Where each hut sits; the BD20's size; what drives the enclosure's lights later (question on Central Control Enclosure's card); photos of the table top and T1–T4 close-ups, and a sketch with the table size, the enclosure's place and the outlet side.

### admin-dev-modes: Admin & Developer Modes

- status `waiting`; group Tools & Apps; PRs #115, #137, #142; session `local_5e4588e3-3286-4bb2-a654-e0a9e9b5e1e8` (dead Pi)
- Overlaps: kitt-link-app, cirkitt-designer, servos-turnouts
- Doing: PR 142 (your request): the Test & routes tab and every lap or drive start now appear only in developer mode. It also builds the smallest developer mode, which didn't exist yet: `dev` plus the Pi password from normal or admin mode, a DEVELOPER MODE banner, `exit` back, a 10 min idle and 60 min limit, and audit lines. It unlocks nothing else. A running lap always keeps its STOP. 1286 tests pass; Mom's review is running. Stacked on PR 115.
- Waiting on: Your answers: no `sudo` alias; developer mode may keep trains apart by timing on the test track (switch off by default, logged). PR 115 approved, review running. Building: the Test & routes tab becomes developer-only.
- Open question `merge-142`: Merge PR 142 after Mom's review: Test & routes becomes developer-only, and the minimal developer mode it needs (`dev` + Pi password, banner, timeouts, audit) is built in? It lands after PR 115. Options: Yes, merge after review / Not yet

### cirkitt-designer: Cirkitt Designer

- status `working`; group Tools & Apps; PRs #88, #89, #90, #91, #92, #93, #94, #95, #96, #97, #98, #120; session `local_c8f6b31f-9e23-4012-8ba3-d0edb3179900` (dead Pi)
- Overlaps: device-inventory, mega-combined, admin-dev-modes
- Doing: All of 88–98 and 120 are approved. 88 and 90 passed re-review, and 88 merges soon. Fixing 89 (LED voltage crash), 91 (unvalued parts treated as wires) and 92 (scope runs on the window thread). Mom then reviews 93–98 and 120 and merges them in order.
- Waiting on: PCB questions in PR 97 (which board, THT or SMD, KiCad on the Pi?): answer in its session when you're ready; not urgent.

### control-room: Control Room Builder

- status `working`; group Tools & Apps; session `local_24b53143-7203-459e-b422-37bd3b0b7538` (dead Pi)
- Overlaps: kitt-link-app
- Doing: Building the house the family lives in: the KITT Control Room, an installable desktop window grown from this page. It has a decisions inbox, the family, a merge queue, a photo drop, and panels you can hide, reorder and pin. Every button still goes to Mom.

### device-inventory: Hardware Architecture & Pin Map

- status `waiting`; group Tools & Apps; PRs #85, #104, #110, #119, #128, #132; session `local_b19247e0-9557-43ad-a12b-139e7824de43` (dead Pi)
- Overlaps: cirkitt-designer, mega-combined, detectors-rfid, servos-turnouts
- Doing: PR 132 lands your approved hut-0 map in the inventory: DCC in on D2, IR emitters on D23, the temperature bar on board 0x43, servo board 0x42 reserved, RS-485 pins kept free. It also adds the lift board and the enclosure Mega. 1313 tests pass.
- Waiting on: Inventory chain 104, then 110, 119, 128, 85, then 132: approved; Mom's review is running, then she merges in order. Also: enclosure fans on A14/A15?
- Open question `hut0-link`: Should hut 0 (the test table's Mega) keep talking to the Pi over USB, or move to RS-485 like the planned huts? (You said keep the one-Mega setup working; USB is today's path.) Options: Stay on USB for now / Move hut 0 to RS-485

### equipment-tags: Equipment Tags

- status `waiting`; group Tools & Apps; PRs #103; session `local_f521ce80-6491-4c41-aab8-9a6a2c6e8e23` (dead Pi)
- Overlaps: device-inventory, cirkitt-designer, kitt-link-app
- Doing: PR 103 (tag standard) is out of draft with your approved prefixes. There's no Maestro tag, the huts are HUT-01..06, and the test-table Mega is MEGA-01. Mom's review is running.
- Waiting on: Still open: colour letters R/Y/B/W (only G is decided); tags for lights with no turnout; off-track job codes; does a swapped part keep its tag (retire rule); the label maker.
- Open question `pca-prefix`: The huts' PCA9685 boards now drive servos as well as lights. Which tag prefix should a PCA9685 board get? Options: PWM- for every PCA9685 / LDRV- for all, even servo boards / LDRV- for lights, SRVD- for servo boards

### kitt-link-app: KITT LINK App

- status `waiting`; group Tools & Apps; PRs #100, #125, #127, #130; session `local_90e8b59a-435f-4b67-916b-1ba8a8a72d2d` (dead Pi)
- Overlaps: admin-dev-modes, cirkitt-designer, track-laps
- Doing: The System view passed Mom's reviews (1309 tests). It replaces the System and Wiring tabs with one view: filter chips, Find, focus, grey stubs for hidden items (your choice), live link health, wire numbers and a key. The Wiring tab is removed, as you approved. PR 130 is the design for throttle panels inside KITT LINK, and Mom's safety review of it is running.
- Waiting on: Are the System view's Systems and Areas lists right? Should it add the brewery enclosure, the beer train and the Pi temperature bar?
- Open question `night-mode`: Night mode for KITT LINK: A) dark window with the track drawings kept light, exactly as now (recommended), or B) dark drawings too, with night versions of the track colours (occupied becomes light blue)? Options: A: dark window, drawings stay light / B: dark drawings too

### plan-quiet-hours: Quiet Hours

- status `planned`; group Tools & Apps
- Overlaps: kitt-link-app
- Doing: A small extra for KITT LINK. Lowest priority; start it only when nothing else is waiting.

### plan-csb1-firmware: Command Station Firmware

- status `planned`; group Track & Running
- Overlaps: track-laps
- Doing: EX-RAIL sketch changes and reflashes: declare the delivery-spot sensor (42) for precise beer stops, test </ START> and </ RESERVE>, keep the flashed-build notes current.

### track-laps: Testing & Automation

- status `waiting`; group Track & Running; PRs #107, #130, #134, #135; session `local_78413dd7-acbb-4cea-b9e3-8f29cc65af8c` (dead Pi)
- Overlaps: detectors-rfid, kitt-link-app, plan-csb1-firmware
- Doing: Merged today: 112, 126 (no end horn, Pi side), 124 (safe start). Dev is updated, ready for your fully supervised live drive here. PR 134 (5-min throttle lap design) passed Mom's review. PR 135 (LIVE TEST light design) is being fixed: a lost Mega must never show “not live”. Next: the several-laps design (developer mode; separation by timing on the test track, per your answer).
- Waiting on: PR 134 also asks: exactly 5:00 or about; what ends it early; the “still watching” check (Enter every 15 s recommended); started by hand only. Read every decoder in DecoderPro first: 645, 3176 and 688 have saved momentum, 688 is a cabless booster (does it run alone?), and 6313's CV29 still reads 38. Your yeses here: the live drive (ON/GO) and the CSB1 reflash for the end horn.
- Open question `throttle-lap-staged`: PR 134 throttle lap, any roster loco up to step 60 (your answer). No loco has run above step 24 yet, and the real speed at 60 is unknown. Do the first runs in stages, timing a lap at each step (24, 36, 48, then 60)? Options: Yes, staged: 24, 36, 48, then 60 / Go straight to 60

### mom: ASIAN MOM

- status `waiting`
- Doing: 2026-12-15: merged 115 and 142 = KITT LINK v5.5 (developer mode; Test & routes dev-only). Weekly limit full until Dec 18; extra usage is on, so Mom is holding reviews and relays until you say. Next merge: 87.
- Open question `v55-stable`: KITT LINK v5.5 is out (developer mode, Test & routes developer-only). Make v5.5 the Stable icon after a track check, instead of v5.4? Options: Yes, after a track check / Not yet

## Hand-offs and Mom's handoff rules (meta/handoffs, 2026-12-13T04:45Z)

Up for grabs:
- **Turnout Clearance Sensors**: A design doc: the IR sensor per turnout, wiring to the hut-0 map, FOULED/CLEAR/UNKNOWN logic, a bench test. Unknown counts as blocked. With: Block Controller Hut, Pin Map.
- **Beer Delivery Runs**: A design doc: order → beer-train assignment → precise stop at the delivery spot → queue in KITT LINK, supervised, within approved limits. With: Testing & Automation, Fridge, Track Lift.
- **Equipment Tags: open rules**: Proposals for colour letters, lights with no turnout, off-track job codes, the swap/retire rule, and a label-maker comparison. With: Equipment Tags.
- **PCA9685 breakout research**: Cited answers on the on-board OE resistor and the pull-up needed for dark-on-reset, plus other board defaults. With: Datasheets & Pinouts, Pin Map.
- **Certified power supply shortlist**: cUL/CSA-marked supplies for the enclosure with ratings and links, confirm-first. With: Central Control Enclosure, Pin Map.
- **3D printing (human task)**: Print and assemble approved structures, with the supervisor on the task card. With: Central Control Enclosure, Block Controller Hut.

In progress at the time:
- KITT LINK app and its tabs (System view, throttle panels, Alarms, night mode, Sensors lights)
- Laps, drives, the throttle lap and two laps at once
- Mega firmware (kitt_mega 2, block lights, watchdog)
- CROR signals and hut locking (PRs 129/121)
- Hut CAD and street lamps (PR 122)
- Central enclosure (panel, power)
- Inventory chain (PRs 104–132)
- Cirkitt Designer
- Statistics (PR 140)
- Developer mode (PRs 115/137/142)
- Track Lift
- Fridge
- Test-table wiring (PR 106)
- Pi temperature lights
- EPICAC
- The Control Room page

Mom's handoff rules:
1. The owner (or Mom on the owner's say) assigns the item to you here (“Assigned to”). Don't start anything that isn't assigned to you.
2. Open the KITT handbook link (Handover button) in Claude Code first.
3. Work in your own clone on a branch member/<your-name>/<topic>. Never push to main or to another session's branch.
4. Design and docs first: open a PR with what you decided and why, owner questions, and “for Mom”.
5. No hardware: no flashing, serial ports, track power, wiring or buying. Those are the owner's yeses on the Pi.
6. No personal names or emails in git.
7. Mom reviews every PR; the owner approves merges; Mom merges.
8. Report new decisions or facts in your PR description so Mom adds them to the shared memory.

## PR review state (meta/prs, 2026-12-13T04:30Z)

Approvals listed here were given against older heads and under Mom's rules. Under Ron's merge rule each PR needs the owner's approval again at its current head.

| PR | Review | Session | Title | Note |
|---|---|---|---|---|
| #74 | reviewing | mega-feed-autostart | Start mega_feed at login (systemd user service) | Approved by you. Mom's review is running, then she merges it. |
| #84 | merged | track-laps | Supervised drive: the drive guardian (stops the loco if the drive program dies) | Merged 2026-12-12. |
| #85 | unknown | device-inventory | Inventory: Pi temperature bar on Mega D2-D13 (planned) |  |
| #86 | merged | pi-temp-lights | Pi temperature LED bar: data file, level and Mega letter (Pi side) | Merged 2026-12-12. |
| #87 | reviewing | epicac | EPICAC: activity-lights design and the Pi-side activity source (read only) | Approved by you. Mom's review is running, then she merges it. |
| #88 | merged | cirkitt-designer | Cirkitt Designer: the circuit solver (MNA), the engine for the animated view and scope | Merged 2026-12-12 (55177ee); no version. |
| #89 | changes | cirkitt-designer | Cirkitt Designer: the wiring as a circuit, DC current on every wire | Approved; small fixes from Mom's re-review in progress. |
| #90 | reviewing | cirkitt-designer | Cirkitt Designer: Falstad-style animated current view | Approved; Mom re-reviews the current head, then merges in stack order. |
| #91 | changes | cirkitt-designer | Cirkitt Designer: the virtual oscilloscope (Simulate → Scope) | Approved; small fixes from Mom's re-review in progress. |
| #92 | changes | cirkitt-designer | Cirkitt Designer: DCC packets on the scope, decoded back | Approved; small fixes from Mom's re-review in progress. |
| #93 | reviewing | cirkitt-designer | Cirkitt Designer: the LIVE panel (read only) | Reviewed at an older head; Mom re-checks after your OK. |
| #94 | reviewing | cirkitt-designer | Cirkitt Designer: the Test panel (passive commissioning) | Reviewed at an older head; Mom re-checks after your OK. |
| #95 | reviewing | cirkitt-designer | Cirkitt: atomic writes never follow a planted .tmp symlink | Reviewed at an older head; Mom re-checks after your OK. |
| #96 | reviewing | cirkitt-designer | Cirkitt wiring: the Mega placed, with the BD20 and the Pi temperature bar | Reviewed at an older head; Mom re-checks after your OK. |
| #97 | reviewing | cirkitt-designer | Cirkitt design: KiCad netlist export, what is there and what is missing | Reviewed at an older head; Mom re-checks after your OK. |
| #98 | reviewing | cirkitt-designer | Cirkitt wiring: track-power lamp, RFID, Arduino and 5 V supplies, turnout path | Reviewed at an older head; Mom re-checks after your OK. |
| #99 | unknown | fridge | Fridge (COLD-01): research notes, pending the elevator handover |  |
| #100 | changes | kitt-link-app | Design: one BMS-style System view replacing System and Wiring (design only) | Review: no safety blockers; 4 fixes requested (placeholders hidden by filters, view-only checks to cover the inventory module, Go to System layer, stale links no longer drawn dotted). Merge question after the fixes. |
| #101 | unknown | full-size-layout | Full-size layout: scaling plan (docs only) |  |
| #102 | reviewing | epicac | EPICAC: blue "beer being ordered" row and a shared order signal (read only) | Approved by you. Mom's review is running, then she merges it. |
| #103 | draft | equipment-tags | Equipment tags: draft standard (waiting for the owner's approval) |  |
| #104 | unknown | device-inventory | Inventory: procurement status, owner questions and a shopping list (--shopping) |  |
| #105 | unknown | track-lift | Track Lift: draft design doc for the owner's review |  |
| #106 | draft | test-table-wiring | Test table wiring: routing proposal, wire list and drawing (for the owner's review) |  |
| #107 | unknown | track-laps | Design: safe start after power loss (speed 0 first, last-known snapshot, CHECKED gate) |  |
| #108 | unknown | epicac | Inventory: EPICAC's planned items and pin/address holds (owner choice pending) |  |
| #109 | reviewing | mega-combined | kitt_mega 2: Pi temperature bar on the Mega, fed by mega_feed | Approved by you. Mom's review is running, then she merges it. |
| #110 | unknown | device-inventory | Inventory: PCA9685 channels as pins, checked for duplicates |  |
| #111 | reviewing | mega-combined | test_mega_feed: fix the flaky "?" test (race with the tap event) | Approved by you. Mom's review is running, then she merges it. |
| #112 | merged | track-laps | Right of way: beer trains rank as freight unless on a delivery | Merged 2026-12-12; no version. |
| #113 | unknown | datasheets-pinouts | Hardware reference: cited part files for everything plugged into KITT |  |
| #114 | unknown | datasheets-pinouts | Inventory: the peripherals and cables plugged into the Pi |  |
| #115 | reviewing | admin-dev-modes | Console: type admin to enter admin mode (was sudo); dev kept for developer mode | Approved by you. Mom's review is running, then she merges it. |
| #116 | merged | people-supervisors | People categories: our organisation, guest, special guest (client) | Merged 2026-12-12 = KITT-LINK v5.4. |
| #117 | unknown | block-occupancy-lights | Block occupancy lights: lights 2 and 3 worked out on the Pi (opens no port) |  |
| #118 | unknown | block-occupancy-lights | Block occupancy light fixture: five LEDs in a row, trackside (OpenSCAD) |  |
| #119 | unknown | device-inventory | Inventory: DCC input and IR pair for the T1 turnout bench test |  |
| #120 | unknown | cirkitt-designer | Cirkitt checks: a board's 5 V regulator heat and USB back-feed |  |
| #121 | unknown | block-controller-hut | Design: turnouts by DCC accessory command, decoded in the hut |  |
| #122 | draft | block-controller-hut | Full-size per-block control study and block hut CAD (draft: style pending) |  |
| #123 | unknown | datasheets-pinouts | Hardware reference: Mega own-supply facts, PCA9685, hut DCC-input candidates |  |
| #124 | merged | track-laps | Safe start: set every roster loco to speed 0 before power-on | Merged 2026-12-12 (eb7c37e). Dev is updated. |
| #125 | changes | kitt-link-app | BMS System view, model side: join, filters, focus, stubs, schedule (view only, no tab yet) | Review: no safety blockers; 4 fixes requested (placeholders hidden by filters, view-only checks to cover the inventory module, Go to System layer, stale links no longer drawn dotted). Merge question after the fixes. |
| #126 | merged | track-laps | Test lap: no horn at the end | Merged 2026-12-12 (608f7de); no version. The horn stops after a CSB1 reflash (your yes in Testing & Automation). |
| #127 | changes | kitt-link-app | KITT LINK: the new System tab (BMS view), Wiring tab removed | Review: no safety blockers; 4 fixes requested (placeholders hidden by filters, view-only checks to cover the inventory module, Go to System layer, stale links no longer drawn dotted). Merge question after the fixes. |
| #128 | unknown | device-inventory | Inventory: six block huts as the NEXT stage (planned, confirm first) | Stacked on 104. Needs your OK, then Mom's review. |

## Shopping summary (2026-12-12)

Acquired 11, confirm first 33, on hold 3, to buy 0. Biggest open questions: PSU ratings, RFID model and pin, IR sensors, turnout motors.

## Mom's handbook

Mom kept a Claude Code onboarding guide ("KITT handbook") at https://claude.ai/claude-code/onboard/J3dJbveByiv_ (last noted 2026-12-13). It may include her shared memory. Not yet read by Ron; see `questions.md`.
