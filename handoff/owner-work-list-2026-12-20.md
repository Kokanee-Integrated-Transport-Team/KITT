# Owner work list, 2026-12-20 (D-341)

Typed by the owner into Bassam's session before 22:32 UTC (Bassam's estimate 22:16), relayed verbatim to Ron VIII. Recorded by Ron VIII at 22:32 UTC. The owner's text is kept below unchanged; Ron's plan and notes follow it.

## The owner's text

> ALOT OF INFORMATION TO FOLLOW: BE EFFICENT WITH YOUR and RON'S TOKENS.
>
> TO BE DEVELOPED NOW:
>
> 1. eradicate the Grove reader and its tags.
> 2. REVIEW THE RFID READER AND BLUE CHIP TAGS BOS USES. should be in the readme.
> 3. Blue TAGS TO BE DECONSTRUCTED FOR RFID CHIP INSIDE and added to the bottom of every locomotive and rolling stock.
> 4. ALTERNATIVLY SOURCE THE EXACT SAME KIND of tag. must be low profile (card style) to fit under loco. If sourcing an alternate review reader and ENUSRE PROTOCOL MATCHES READER. this is important.
> 5. REVIEW READER. TWO READERS IN EVERY BLOCK. purpose of two in every block is to use logic to determine which direction the train is moving.
> 6. WILL THESE readers BE ABLE TO BE TIED INTO THE BD-FLOW Arduino nanos? consider it is also controlling all the signal and block lights and the turnouts and all these are required scope.
>
> someone to explore:
>
> 1. NCE BD20 and if this can be made ourselves. we currently have 3. Consider financials of building 18 vs purchasing.
>
> TO BE DEVELOPED FOR IMMEDIATLY AFTER PHASE 5.
>
> Ron's Phase 3 and 4 should consider that these are to be planned:
>
> Cirkitt designer to include the following (evaluate if any of this is already in development and tailor requirements accordingly):
>
> 1. HO scale flex track with atlas code 100 flex track and Peco SL-E88 HO/OO Large #5.5 RH and LH Nickel Silver Code 100 ElectroFrog Switch/Turnout, with no modification to frog or modified frog. no insulfrog.
> 2. refer to BD-FLOW strategy for modified frog.
> 3. needs to be able to have isolated sections of rail. need to be able to route feeder wirings to the track. need to be able to integrate BD20 into this in cirkitt designer. the wiring of this is important.
> 4. also to add to cirkitt, a physical representation of the test table layout (8x4 plywood) with ability to add multiple additional piece of plywood in other orientations. this is for visual aid only. this should be initiated to Lindsay once we merge the cirkitt PRs.
> 5. track should be able to be easily laid out via GUI (auto straight line, easy snap to place, warn if curves are tighter than 22"Ø with option to manually enter flex track curve radius. track in lengths of 3 ft. allow for cutting track.
> 6. track is all joined by both metal rail joiners and solder.
>
> someone needs to:
>
> 1. create test layout routes and automation for field testing of the system.
> 2. will need to do this for both the test layout and the full size layout.
> 3. write in a way that allows for the test layout being expanded.
> 4. needs to test all safety features and interlocks.
> 5. testing sequence must build progressively from one loco no turnouts no block detection and feedback all the way to full automation multiple trains on schedules, with people taking them over (including beers train) with beer loading from fridge. currently no lift system in development so will need an operator to manually confirm beer is unloaded. need the precise parking of the train for loading and unloading.
>
> once floor plan of full layout is provided someone's claude needs to:
>
> 1. study the space and propose mounting strategies (will provide photos of new office)
> 2. generate proposed layout configurations with emphasis on satisfying project goals and demonstration of incorporated technology and safety features, mimicking real-life operation of a railroad network rules. will need to work with the turnout lights scope, train routes (bells and lights and horns shall be per actual railroad operating standards (Canada). speed limits, proceed with caution etc, and throttle control to be coordinated. this should not begin writing code until Ron has reviewed the plan and evaluated for cross scope coordination requirements and evaluated for other things currently in development.
> 3. create a train operation simulator that emulates the entire system as built. sits on top of cirkitt designer and the layout and runs trains/schedules trying to find conflict.
>
> Turnout interlock:
>
> 1. some one needs to explore this an other https://www.ovrtrains.com/N-Scale/Accessories-c-41/Atlas-70000047-Interlock-Control-Module.html interlock control strategies based on BD-Flow's nano controlling each node.
> 2. allow for one nano at short length sidings controlling both turnouts). Interlock control and feedback is paramount.
> 3. Allow for the in development signal lights.
> 4. Question: can this interlock control module be made ourselves (allow for future expansion 6 pairs of turnouts).
> 5. Consider financials.
> 6. allow for 11 total turnouts. 4 pairs interlocks. allow for a wye turnout.
> 7. wye should be coordained with BDFLOW frogs.
>
> order of priority: RFID (now) BD20 research (now), turnout interlock, cirkitt designer, testing routes, full layout design and simulation

## Ron's plan (tokens kept low, as asked)

| # | Item | Who | When | Notes |
|---|---|---|---|---|
| A | RFID: review the BOS PN532 and its blue tags (#189 README), tag teardown vs sourcing the same type (card style, low profile), reader and protocol match, two readers per block for direction, tie-in to BD-FLOW's Nanos with their lamp, signal and turnout load | Bassam, one research worker | now | Research only. Output `review/rfid-13mhz-2026-12-20.md`. Overlaps: #189 (BOS-1), D-305/D-320 (Nano lamp scope), D-330 (turnout controllers), Q-033. |
| B | Remove the Grove 125 kHz reader and its tags from the repo | Ron raises the vote | after A | A removal needs 3 of 4 core users (D-209); the owner's order is one vote (as D-313). The replacement plan from A comes first so nothing is left without a reader design. |
| C | NCE BD20: build our own vs buy, 18 more (3 owned) | Bassam, one research worker | now | Research only. Output `review/bd20-build-vs-buy-2026-12-20.md`. Money as $NN.NN CAD (D-247). |
| D | Turnout interlock: the Atlas 70000047 module and other strategies on BD-FLOW's Nano per node; one Nano for a short siding's pair; feedback; signal lights; build vs buy; 11 turnouts, 4 interlocked pairs, a wye with BD-FLOW frogs | done 2026-12-21 | Bassam | `review/turnout-interlock-2026-12-21.md` (parts A and B, checked); owner decisions D-387, D-395, D-396, D-397. Atlas 70000047 not to be bought. Board task R-turnout-interlock closed 02:23 UTC 2026-12-21. |
| E | Cirkitt designer requirements (Atlas code 100 flex, Peco SL-E88 #5.5 ElectroFrog, isolated sections, feeders, BD20 wiring, 8x4 table and extra boards for Lindsay, GUI track laying with 22 in diameter warning, 3 ft lengths, cutting, joiners and solder) | planned in Phase 3 and 4, built after Phase 5 | after Phase 5 | Ron checks what the open Cirkitt PRs (#89 to #98, #120) already cover first. The table view goes to flowylinds (Lindsay) once the Cirkitt PRs merge. |
| F | Field-test routes and automation, progressive from one loco to full automation with the beer train, both layouts, expandable, every safety feature and interlock tested; operator confirms unloading; precise parking | planned | after Phase 5 | Overlaps the lap and drive work, D-249, D-302, D-315 to D-326, the beer chain. |
| G | Full layout: mounting, configurations to Canadian operating practice, simulator on Cirkitt | planned | after the floor plan and photos | No code before Ron's cross-scope review (owner's rule). |
| H | **To be developed once appropriate** (owner, typed into Bassam's session about 23:11, verbatim: "hold on to this for now but add it as a "to be developed once appropraite""): a `hardware/wiring/kitt-system.svg` style power and wiring view on the dashboard, marking items pending confirmation through PRs and items in open PRs, kept current | Bassam builds, Ron publishes | once the Cirkitt stack (#89 onward) has settled; 11 open PRs touch `hardware/wiring/` (#89, #96, #98, #108, #114, #120, #127, #133, #167, #168, #169) | Bassam's estimate: check-in script regenerating the three drawings (`link_system.py --write`, render_svg) from `kitt-system.toml` and mapping each open PR's diff of `kitt-system.toml` and `inventory.toml` to node and wire ids, flagging 'Planned, not decided' items with their Q-id, about 150k to 200k tokens (Opus); possibly a small render_svg change so nodes and wires carry ids (code PR, owner approval), about 50k to 100k; page round with power, logic and system tabs and overlays (in an open PR, approved and waiting, pending confirmation; D-342 links), about 100k to 150k. Upkeep a few thousand tokens per change if the script runs at check-in; by hand it drifts. |
| I | Basis of design for the whole delivery system, order to pickup (#190, riley316): delivery path, route through the building, each station, interlocks between stations and the train, power, decided and open items, test order; includes two motorised wall hatches at the wellness room (proof of OPEN and CLOSED, interlocked like a turnout) | Bassam writes, Ron reviews | Phase 5 (system-level evaluation), after the current rounds (D-399) | Wall rating known (owner, 2026-12-21). About 150k to 250k (est.). Input: PR #196 (joe-braun-FLOW, `docs/beer-delivery-runs.md`) with owner questions DR1 to DR9, to be put to the owner with this basis of design (Ron X, 04:31 UTC 2026-12-21). |
| J | Thorough evaluation of the turnout node power and wiring diagram (https://claude.ai/artifact/3ke3TT5beJuTdkyveW1WYS, version 5, four Megas T1 to T4) and of the RFID approach (D-410): frog feed downstream of the BD20, point contact circuit, LCC pinout, 12 V supply size (about 48 W worst case for 4 nodes, over the 40 W GST40A12), regulators, SPI reach and sharing | Ron, with Bassam | Phase 5 (D-417, D-410) | Ron X reviewed version 1 (five points, all addressed in version 5); not yet a build drawing. Copy on the coordination branch: `review/turnout-wiring-preliminary-2026-12-21/` (README banner: reference only, not for building or purchasing, owner before 04:26 UTC 2026-12-21); page at version 8. |
| K | Evaluate the Analog Devices MAX7219 LED display driver (https://www.analog.com/en/products/max7219.html) for the turnout node lights, whichever controller board the Phase 5 evaluation settles (D-408's Megas are not final, owner 00:26 UTC 2026-12-22; the Nano node design is D-395), against the TBD62083-class drivers D-408 assumes; compare lamp count, current per lamp, multiplexing and flicker, SPI pins shared with the CAN controller and readers, and fail-dark behaviour on a reset (D-397) | Ron | Phase 5 (owner, 00:25 UTC 2026-12-22, in Ron XIII's session) | Not yet a decision; an option to evaluate. |

Usage: the 5-hour window is near its 70 % limit until 00:50 UTC, so A and C start small and pause at the limit.
