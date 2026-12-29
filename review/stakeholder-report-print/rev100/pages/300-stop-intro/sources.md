# 300 Stop Chain: sources

Fact sheet = rev100/facts/H-control-safety-software.md. ESD = review/emergency-stop-design-2026-12-25.md (proposed). decisions.md on the coordination branch.

| Fact on the page | Source |
|---|---|
| Nothing in the stop chain is built | fact sheet 2.6 last sentence (SAF:83-86; CL:58-60); origin/main docs/SAFETY.md:80-86 ("They are not built", "It is not fitted") |
| Stop design is a coordinator proposal, second version of 25 December, paper only | ESD:3; fact sheet 1.2 row ESD (D-761: design stays a proposal) |
| No part chosen; no safety rating claimed | ESD:347 ("Not chosen ... No safety rating is claimed") |
| Requirement 1, 2, 3: stop at every station (elevator, unloader, lift, fridge, hatches, BOS), master for layout power dropping track and station power, none through the Pi, station stop removes its motor power directly | fact sheet 2.6 (D-509); SAFETY.md:82-84 |
| Requirement 4: stop inside the wellness room | fact sheet 2.6 (D-518) |
| Requirement 5: latching TRACK POWER STOP fitted and proven on the bench before the first live run; release cannot restore stored speeds; not fitted | fact sheet 2.6 (D-441), 7 C10 ("D-441 sets only latching, wired so release cannot restore stored speeds"); SAFETY.md:85-86 |
| Requirement 6: KITT LINK shows stop states as indication only; nothing writes the state file | fact sheet 4.3 rule (D-574 PQ-501 (a)); 4.3 S12, 4.4 P9 ("Nothing writes it today") |
| Requirement 7: run always started by a person; no automatic start after power cut, restart or stop | fact sheet 5.5 last line (D-752) |
| Chain: button 2 NC forced open, safety relay compares two channels, two force-guided relays in series, plus line at supply output, load | ESD section 1 lines 6-8, section 2 header, 3.2 |
| Closed to run; broken wire or lost supply stops | ESD section 1 item 6 |
| Two channels: one welded contact defeats no stop; next RESET refused | ESD section 1 item 7 |
| Safety relay definition | ESD 3.2 bullet SR |
| Force-guided relay: welded working contact keeps rest contact open; rest contact in RESET path | ESD 3.2 bullet K-S, K-T; 3.2 block (RESET through rest contacts) |
| Master cuts at supply outputs; 120 V side 0.1 to 2 s, too slow (estimate) | ESD 3.1 table |
| Release starts nothing; RESET starts no machine | ESD section 1 item 9 |
| R.O.N.A.L.D. only told; opto passes light, not current | ESD section 1 item 5; 3.5 |
| Not covered: trapped hand; fridge 120 V stays on; huts and zone nodes stay energized | ESD section 1 item 10; section 2 table MS1 row |
| Button list, places, NC blocks, what each removes | ESD section 2 table and bullet "Button count" |
| Red latching mushroom; buttons not chosen | ESD section 2 header; ESD:347 |
| More master buttons within 6 m (20 ft) of each work place, estimate | ESD section 2 bullet ("6 m (20 ft, E)") |
| Supervised drive stop sequence ends with track power off, confirmed only by `<p0` | fact sheet 3.2 note and 5.1 (SD:161-163) |
| Supervised drive: live runs refused today | fact sheet 9.4 ("refused live today (D-323)") |
| Throttle window: STOP and EMERGENCY STOP always work; dry run sends nothing | fact sheet 3.2 note (TD:3-4, 20-22); origin/main docs/throttle-design.md:3-4, 20-22 |
| On-screen stop not an emergency stop; needs a working computer, stops no machine | ESD section 2 bullet |

## Revision of 27 December (host marks)

| Change | Source |
|---|---|
| Host mark sample page 79 "TOO VAGUE" on "wire 1 / wire 2": generic chain replaced by the named circuit of stop ES1 at A | host-marks-219.md |
| ES1 four NC blocks; ES1.1 and ES1.2 to SR track lift, ES1.3 and ES1.4 to SR fridge | review/emergency-stop-design-2026-12-25.md 3.3 station loops; fact sheet H 4.3 S7 |
| Channels on S11-S12 and S21-S22 of the safety relay | review/emergency-stop-design-2026-12-25.md 3.2 (terminal names of the SR inputs, used the same way in every SR) |
| SR contact 1 Rev H J2 motor feed; contact 2 brake feed; contacts 3 and 4 "clear" lines to K-R1, K-R2 (track lift and unloader only); RESET through K-RUN rest contact | review/emergency-stop-design-2026-12-25.md 3.3 |
| Opto on SR contact 2 to Rev H J6; J6 does not stop the motor, J2 does; no message clears a STOP | review/emergency-stop-design-2026-12-25.md 3.5; fact sheet H 4.3 S10 |
| Station motor off in under 0.1 s | review/emergency-stop-design-2026-12-25.md 3.4 |
| Removed: separate status bullets (folded into one), the generic five-box chain, the force-guided bullet (shown on the Contacts page) |  |
| Requirements table reworded, same host decisions (D-509, D-518, D-441, D-574, D-752) | fact sheet H 2.6, 4.3, 5.5 |

## Fable check of 27 December

| Change | Source |
|---|---|
| Throttle window: STOP and EMERGENCY STOP built, dry run, sends nothing; KITT LINK view only; on-screen stop proposed only, needs a working computer, stops no machine | origin/main docs/throttle-design.md:3-4, 20-22; ESD:32-34; fact sheet H 3.2 note |
| Master cuts 15 V and 24 V at the supply outputs; EST cuts the 15 V only | ESD:52-54 |
| Relay type proposed (Omron G7SA); safety relay, buttons, loop supply, optos, K-V, damping parts, clamps not chosen (replaces "no part is chosen") | ESD:91-92, 347 |
| EST, MS1: "control enclosure" replaced by "at the stop relays and supplies; place not known, host decides; earlier proposal in or at the wellness room" (the stop design says "cupboard"; the host's fridge-top mark is for the Columbia Brewery enclosure, which no source says holds the stop relays) | ESD:27-28; decisions.md D-746, D-825 (9); fact sheet H 2.5, 7 C20 |
| ES3, ES4: "spring not decided": the motorized hatch's drive (spring or belt with no spring) is open; owners decide | decisions.md D-795 ("Still open: opening without power"); PR 290 head b3e1cd3 docs/wall-hatches.md:38, 42, 118-123 |
| "track lift" renamed "loading lift" (same machine) | draft/STYLE.md rule 17 |

## Host answers of 28 December (D-826)

Source for every row: decisions.md D-826 item (3), 01:20 UTC 29 December (18:20 Vancouver, 28 December), host's words: 'that would be the intent. nned to explore this.' Read as: the 24 V main is intended to replace each machine's own 24 V supply; not designed; the stop, fusing and 0 V separation for one supply are being explored (coordinator). No new stop arrangement, fuse value, wire or rating was added. Applied from a Fable check of job p24 (stop section read as current where the power section says to be revised; 202, 204, 301, 701, 710, 901 already marked).

| Change | Source |
|---|---|
| Foot: 'K-S contacts and 4 A fuse: drawn for one 24 V supply per machine; to be revised for the 24 V main (host intent, not designed; coordinator).' added after the stop relay place sentence; the page says the master stop cuts at the 15 V and 24 V supply outputs | D-826 (3); stop design ES:84-85 (one supply per machine cut by K-S1, K-S2) |
