# 804 Unloader and Wall Lift: Sequence: sources

Keys: `S:` = PR 282 head 16cd15d hardware/bdt1/SEQUENCE.md (opened with git show; file line numbers); `F x.y` fact sheet; `p3:` = hardware/bdt1/pusher_test_p3/README.md; `wl:` = hardware/bdt1/wall_lift_v2/README.md.

## Status
| Fact | Source |
|---|---|
| Sequence PROPOSED; station firmware not written; parts taken from an earlier pusher design, not all reviewed | S:3, S:7, S:16 |

## Step boxes (what moves, proof, limit, failure, device)
| Step | Source |
|---|---|
| 0 Ready: both HOME made, cart at top switch, TOP beam clear 1 s; checked all the time; not ready to the Pi, alarm after 90 s; boards A, B | S:48; F 5.1 |
| 1 Train stopped: Pi stops the train; block detection and car-in-position sensor (not designed), both; 5 s; NOT IN POSITION, one move, then alarm | S:49, S:25 |
| 2 Can on car: beam 1 sees a can steady 0.5 s; 1 s; NO CAN, train released, not a fault | S:50 |
| 3 Interlocks: both HOME, cart at top, TOP beam clear, car in position; waits 90 s; train held, alarm | S:51 |
| 4 Close and lift: to 8.5 low current, to 29.5 lift current; HOME open by 4.5, within 1.0 of each other; 600 + 1300 ms; reopen at 10 mm/s, driver off, train held | S:52 |
| 5 Can left car: held closed; beam 1 clears, read at HOME or closed only; hold 1000 to 1500 ms; plates HOME, CAN STUCK, train held | S:53 |
| 6 Can in cart: rolls down the wall plate; TOP beam blocked 400 ms; 3 s; CAN LOST, no retry, train held; board B input | S:54; F 5.1 device column |
| 7 Plates open: back 3.0 at 10 mm/s, HOME at 40 mm/s, driver off; both HOME; 800 + 2500 ms; PLATES NOT HOME, train held | S:55 |
| 8 Train released: board tells the Pi, message not defined; both HOME, beam 1 clear, then car leaves; 20 s; reported only | S:56 |
| 9 Cart lowers: 1350 at 30 mm/s; pegs roll the can out; top switch open by 15 mm; CART-EMPTY clear, TRAY blocked at bottom; 62 s; motor stops, LIFT alarm, no retry | S:57 |
| 10 Can taken: can in tray, light bar green; TRAY beam clear (script 400 ms, then 5 s); none, 120 s reported; lift held at the top until the tray is empty | S:58; D-756 item 4 (decisions.md line 553) |
| 11 Cart returns: up at 30, last 20 mm at 8 mm/s, back 3; top switch within 2 mm, TOP beam clear 1 s; 64 s; LIFT alarm, 2 mm note, 40 mm fault | S:59, S:71 |
| Device letters (A unloader board, B wall lift board, Pi) | F 5.1 "Device" column |

## State table (inferred cells marked)
| Cell | Source |
|---|---|
| HOME switches by step | S:48-59 (made at 0 to 3; open by 4.5 in step 4; made after step 7) |
| Beam 1: "can, 0.5 s" step 2, "can" step 3, "clears" step 5, "clear" step 8 | S:50, S:51 (car still in position, can on it), S:53, S:56 |
| Beam 1 "not read" in steps 4 and 7 (plates moving) | p3:237 (read only at HOME, in CHECK/VERIFY, and held closed); p3:107 (pins cross it between 13 and 24) |
| Top limit switch: made 0 and 3; open by 15 in step 9; within 2 mm in step 11 | S:48, S:51, S:57, S:59 |
| TOP beam: clear 1 s step 0; clear step 3; blocked step 6; clear 1 s step 11 | S:48, S:51, S:54, S:59 |
| TRAY beam: not defined at step 0; blocked step 9; clears step 10 | S:48, S:57, S:58 |
| Lifter motor: off at HOME; runs step 4; holds steps 5 and 6 (plates held closed until the release move of step 7); runs then off step 7 | p3 FMEA row 23 ("Motor off at HOME"); S:52-55 |
| Wall lift motor: off at the top with the gondola empty (steps 0 to 5); hold with a can aboard (6 to 8); runs (9, 11); step 10 not stated | wl:77 (driver on whenever a can is aboard; off only at the top, empty); S:57, S:59 |
| "-" means not used in that step | page convention |

## Bullets and foot
| Fact | Source |
|---|---|
| Rules in every step (time limit, stop first, release only with plates HOME, one retry, alarms hold until reset) | S:38-42 |
| Power-up: plates never close, open slowly to HOME (6000 ms); lift homes up at 10 mm/s; can aboard not defined | S:69 |
| Not defined: messages and link, missed heartbeat, STOP with a can aboard, input split | S:76-79 |
| Host rules: train leaves when the unloader is proven clear and rails live; lift held at the top while the tray is full | D-744 (decisions.md line 541); D-756 (line 553) |

## Revision of 27 December (host mark on sample page 158, "EXPLORE ADDING THE DELIVERY SIDING")
| Fact | Source |
|---|---|
| Option shown as PROPOSED, not designed or priced | host mark p158 (host-marks-219.md, Software) |
| As drawn, the beer train stands on the line at B during steps 1 to 8 | this page, steps 1 to 8; sample p158 ("the track belongs to one train at a time") |
| Effect on beer delivery times not simulated | no simulation of a siding at B found in the fact sheets |
| A turnout and turnout hut at each end; one controller per turnout | B-turnouts fact sheet TC-22 (D-387 in force) |
| Stub siding: beer train changes its direction of travel to leave | track logic of a stub siding; wording per host mark p43 |
| Unloader, dead rail section, guard beams, detector and tag reader at B | D-detection fact sheet H21, H47, H72, H80 |
| Unloader 285 mm deep from wall to room side; room tower on the room side of the track | F 2.1 mechanism (p3/README.md:141) |
| Spacing at B, siding length, signals not set | not in any fact sheet |
| Legend moved to the title row; bullets "power-up after a loss" (in 805 failure table) and "not defined" (in 805 Not Known) removed; "rules in every step" moved to the foot | F 5.1 rules line |

## Revision after the Fable check (27 December)
| Fact | Source |
|---|---|
| Inferred cells now set in italics on the page, with the note in the foot: Beam 1 step 3 "can" (S:51 checks HOME, cart at top, TOP beam and car position, not beam 1), steps 4 and 7 "not read" (p3:237, not the sequence); lifter motor step 6 "holds" (plates assumed closed until the release of step 7); wall lift motor steps 0 to 8 and the "off" of step 11 (wl:77 hold rule, not the sequence) | S:48-59; p3:237; wl:77; gondola_lift_test_kit/README.md:132-140 (lift kit script: STOP turns the driver off; DRIVER_ON_AT_REST keeps it on between moves); conflict listed on page 805 ("Lift STOP, can aboard") |
