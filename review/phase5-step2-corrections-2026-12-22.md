# Phase 5 step 2: correction log

Input: step2-draft.md (coordination ec12d55, main 3aeddf1). Output: step2-final.md. Two checker reports (C1, C2). Every problem was re-checked against the source before any change. Coordination was re-based to 4a08327 (D-504 is its newest row); main citations stay at 3aeddf1 as the brief sets, with a note in the header listing the merges after it (f6e0f61, d74a80a, a67f632) and the cited files they change.

Verdicts: A = accepted as reported; P = accepted in part or with a different fix (reason given); R = rejected (reason given).

## C1 problems

1. A. Re-base; D-495 to D-497 (decisions.md:292-294 at 4a08327). P5-112 rewritten against D-495 to D-497; PQ-107 narrowed to whether any screen-sharing server may be installed; option (b) dropped.
2. A. review/specs-s44-s45-s57-2026-12-22.md (eacef6b) replaces phase2-batch2-fix-prs.md:480-512 (specs:3-4) and rewrites S57 with a server scan (:205, :211). main permission-modes.md:355-361 confirms detection by known server names. P5-112 title changed to "a new or unlisted screen-sharing server is not detected"; action 4 restated as S57 per the spec and PR #236 (head 74b00b2, open, title "remote KITT LINK sessions are view only (D-495, D-496, D-497)"; diff not read). Header names the superseding files.
3. P. Summary rewritten: Pi links USB only (D-267); isolators required per D-327, D-400 (3), D-503 and D-333; none of the USB isolators fitted; BOS-1 departs from D-267 (step 1 P5-45). D-242 dropped from that sentence. Added D-503 (recorded after the report) for BOS-1.
4. A. D-344 (decisions.md:141) covers only riley316's purchases; D-267 (:122) "connects to other boards only through its USB ports". Summary, P5-111 and PQ-105 now start from D-267 (marked as Ron's reading of D-267); PQ-105 narrowed to board radios that are not a Pi link.
5. P. PR #189 681375a hardware/bos1/README.md:41-43 confirmed. Step 1 P5-45 (system-review.md:293) cites D-311, not D-242; D-311 (decisions.md:323) records the Pi-USB power as against D-242. Map row and P5-101 (c) cite both D-242 and D-311, and D-503.
6. A. D-440 says nothing about a booster USB link; turnout-interlock:116 does. Map row re-cited.
7. A. turnout-interlock:57, :58, :589 confirmed; no BOOSTER_INPUT or ONRAILSYNC on main 3aeddf1 (git grep). P5-110, Summary and PQ-104 reworded.
8. A. P5-110 action now follows PQ-104 and PQ-117. PQ-104 (a) lists B2, PROG and command-station reset effects; restoring on RailSync return is stated as excluded by D-441 and not offered. The e-stop-every-loco rule moved to new PQ-117.
9. A. D-425 (:222) and D-482 (:279) confirmed. P5-102 action 1 now sets a per-machine safe state; Rev H map row lists it. Q-153 (open) cross-referenced.
10. A. Step 1 P5-10 (system-review.md:193) confirmed. P5-121 raised to SAFETY, with the note that it returns to MAJOR once P5-10's part change is made.
11. A. P5-109 title and body mark decoder behaviour on DC and PWM with analog off as UNVERIFIED; action 1 records it per decoder next to CV11.
12. A (PLAUSIBLE as reported). can-pi-gateway:143 says only that a lone node retransmits without end. P5-105 item 1 gives both outcomes as UNVERIFIED; bench case reworded.
13. A. D-400 (:197) is the lined-latch expiry; D-441 (:238) is the Pi-alive expiry. P5-117 case 3, its action and the Summary corrected.
14. A. D-410 (:207) confirmed. P5-120 reworded; same fix applied to P5-130 and P5-148.
15. A. D-412 (:209) and dcc-feed rule 2 (:34) confirmed; turnout-interlock:494 handler confirmed. P5-108 action 1 and P5-109 action 2 labelled proposals; new PQ-116 (live = decoded packets) and PQ-117 (district-dead reaction).
16. A. system-review.md:466 confirmed open. P5-107 actions labelled proposals; new PQ-115 with the Pi-offline behaviour of each option.
17. A. PR #121 d41f9a7 :260-267 defines the lines for the hut link. P5-116 now says "if sent on the node CAN bus, against D-400 (2)". Street lamps restated as Ron's recommendation; new PQ-119. Found while checking: D-396 (decisions.md:193) left the lamp path open with Ron's advice then CAN; added.
18. A. D-249 (decisions.md:360 at 4a08327) confirmed. PQ-103 now states D-249 and D-400 stand and asks only about route c before unsupervised runs.
19. A. PQ-105 split: board radios (PQ-105), keyboard and Pi Bluetooth (new PQ-118), Pi Wi-Fi (PQ-113). P5-111 keyboard line now "per PQ-118".
20. P. The premise is incomplete: D-397 addition 2 (decisions.md:194) itself names "the lamp rail switched by the keep-alive" as an accepted wiring, beside the PCA9685 OE cut. The fix is still taken: P5-122 now puts it as Ron's reading for the owner after the datasheet check (new PQ-121).
21. A. P5-102 action 3 states that it amends step 1 P5-13's action (system-review.md:212). Header says step 1 findings stand except where a step 2 action states that it amends one.
22. A. CLAUDE.md:81 and prog_reader.py:11-12 confirmed. Summary reworded.

## C1 missing items

1. A. D-494 to D-498 read; D-498 noted in P5-102 (does not cover RESET). D-501 to D-504, recorded after the report, also read and applied (header, Summary, map, P5-102, P5-111, P5-134, PQ-114).
2. A. delivery-basis-of-design-2026-12-22.md:38, :40, :290-291, :305-306, :355-356 cited in P5-102.
3. A. Map row "Stop paths" added (D-441, D-287, PR #160 README:17, Q-152).
4. A. Rev H map row and P5-102 now list the S7 and D-481 data on J5 and each machine's safe state.
5. A. New P5-152 (MAJOR): shared hub and Pi USB tally. D-267's own Rev H wording puts J5 behind the on-board ISO7742DWR, not a USB isolator, so no owner question was added for the hub isolator.
6. A. Map rows added for the wellness room hatches (Q-155, D-502, delivery basis :275) and the camera stream (kitt-camera.service:2).
7. A. Map rows added for the keep-alive pulse (turnout-wiring.html:205-206, :241) and the D-378 loop-back.
8. A. BOS-1 map row and P5-101 (c) updated (see C1 item 5).
9. P. Added to the RailSync map row and P5-143: a loco or lit car bridging a command-station-to-booster gap out of phase is a short (dcc-feed rule 6, :38; turnout-interlock:62). Not added: a node's DCC tap bridging the gap; the tap is a 6N137 input kept apart from the node's ground (dcc-feed rule 4), and no source describes that case.
10. A. PQ-115, PQ-116, PQ-117 and PQ-121 added.

## C2 problems

1. A. PQ-107 reworded as an addition beyond D-496 (may any server be installed at all); option (b) removed; logind item in Unverified replaced by the Connect process names and always-running question (specs:241, :264); P5-112 actions 3 and 4 and P5-150's session-origin field restated against D-496 and D-497.
2. A. D-495 (:292) confirmed. P5-102 message classes: "stop (always allowed, from a local or a remote session; D-495 ...)", applied to machine and BOS-1 link specs.
3. P. Coordination citations re-located by id at 4a08327 (a later head than bb292d6). The report's D-249 figure (:356 at bb292d6) was one line off: it was :357 at bb292d6 and is :360 at 4a08327. Rejected: re-locating main citations to a67f632; the brief fixes main at 3aeddf1. Instead the header lists the merges after 3aeddf1 and the cited files they touch, and P5-132 notes that webapp/ was removed by d74a80a (D-493).
4. A. D-002 (decisions.md:24) confirmed. PQ-102 now starts from D-002 and asks only about the link spec; option (b) relabelled as D-002 alone.
5. A. Same as C1 item 18.
6. A. turnout-interlock:476 (RailSync has no return path) confirmed. Fact added to P5-110 and PQ-104; (a) conditioned on auto-retry disabled and the pair fixed; (b) described equally. Ron's advice changed from (a) to (b), conditional on a bench check, because (b) does not depend on RailSync behaviour; the booster's reset button is SW101 (hardware/parts/ex-csb1.toml:25).
7. A. permission-modes.md:310 (X14), :326 (N10) and throttle_modes.py:207, :228-229 confirmed. Facts added to PQ-109. The LATCH and UNLATCH block is unconditional in code today; its reason says "until the IR foul sensors are fitted". Action added to P5-104 (SAFETY): make the block permanent and pin it with a test.
8. A. XCK point recorded as Ron's reading, UNVERIFIED for the KS0002 (schematic not read). Options added to PQ-110: software SPI (c) and a reader controller per box (d), citing rfid-13mhz:10, :90. Ron's advice changed from (b) to (c), else (a).
9. P. All three facts added (ex-csb1.toml:24, turnout-interlock:80, :81; price shown as $57.70 CAD or $0.00 CAD if owned). Labels differ from the report: (a) adds a part to D-440's arrangement rather than amending it, since B2 and PROG stay as decided; (b) departs from D-412; (c) replaces D-440's arrangement.
10. A. P5-134 authority bullets corrected: PR #122's THROW named as the D-228 conflict (1c1482b :245-246); RS-485 receive-only variant added as Ron's engineering reading; CH340 claim replaced by PR #122's adapter rule (:249-251); the "keeps broadcasting" point qualified to matter only after route c. Same CH340 correction applied in P5-101 (d).
11. A. P5-134 now cites PQ-110 (a) for HSU.
12. A. P5-134 states the CAN-only node set holds under D-408 as the working assumption. Q-154 noted as a CSB1-side wire, not a hut link; the report put "cart at the bottom" under Q-155, but it is Q-154 (DR8). Q-155 and D-502 added for the hatches.
13. P. Circuit confirmed (turnout-wiring.html:60, :217, :218): the 1 kohm resistor does not isolate the gate. Raised to MAJOR, not SAFETY: the wrong frog polarity makes a short that trips the district, which ends in a stop. Fix and bench case adopted.
14. A. rfid-13mhz:54-57 gives dwell of about 6825/v ms; two attempts every 90 ms need 180 ms, about 38 mph scale. "would" changed to "can" (:59).
15. A. D-437 (:234) and D-267 (:122) cited as the existing requirement in P5-137.
16. A. Bench-lot wording corrected in P5-120, P5-130 and P5-148. New P5-153 (MINOR) and PQ-122 give Ron's D-410 advice.
17. A. ex-csb1.toml:21 confirmed. P5-135 adds the booster case; P5-101 action 6 stated as its precondition.
18. P. Block now adopted in P5-145, with the item added to Unverified. Severity kept MINOR: the Throttle already refuses raw writes to protected CVs, CV29 included (throttle_modes.py:218), and the change needs a confirmed command.
19. A. Same as C1 item 17.
20. A. Owner questions rewritten in step 1's layout: bold question with severity, finding ids in brackets, a short lead, lettered options, "Ron advises (x)." with a reason.
21. A. PQ-101 marks the CH340C serial number UNVERIFIED and notes Q-157 is answered for the isolator (D-503). PQ-105 split as in C1 item 19.

## C2 missing items

1. A. P5-151 lists PR #160 README:15-16 against D-333 and the README's own :36 (both read).
2. A. P5-143 adds the coin test case on A1 and A2 (commissioning.md:97-100 read).
3. A. New P5-152 (see C1 missing item 5).
4. A. PQ-120 (P5-126 node rule) and PQ-123 (P5-144 rename) added; P5-126 action labelled a proposal.
5. A. Cross-references added: Q-153 and Q-154 in P5-102 and PQ-102; Q-154 and Q-155 in P5-134; Q-157 in PQ-101 (answered since: D-501, D-503).
6. A. Unverified items added: KS0002 XCK pin; booster response to a PROG RailSync feed; 8874 ownership; plus decoder DC behaviour, ONRAILSYNCON presence, booster hold-off after a trip, J5 hub supply and names, command station reset with USB through the isolator, Pi 5 USB port count, PR #236 diff, Connect process names.
7. A. New P5-153 and PQ-122.

## Other changes made while re-checking

- D-501 (owner asks whether BOS-1 can link by CAN or a Cat cable; full layout must allow more stations) and D-503 (BOS station bus to be set out in this step) added to P5-134, PQ-114, the BOS-1 map row and the Summary.
- D-504 (a debug mode per station) added to P5-102's link spec.
- P5-116: docs/dispatch-design.md:29 dropped (a table separator line, not evidence); :36 kept.
- P5-127: now notes the interim Throttle block (P5-145).
- Every lowercase "unverified" changed to "UNVERIFIED".
- Severity order inside the Findings list is unchanged; P5-121 (now SAFETY) and P5-147 (now MAJOR) keep their ids so cross-references hold.

## Labels

"Verified (read 2026-12-22)" in full: P5-109, P5-110, P5-116, P5-121, P5-122, P5-127, P5-145, P5-147, P5-148, P5-152, P5-153. In part (the label names what was re-read): P5-101, P5-102, P5-104, P5-105, P5-107, P5-108, P5-111, P5-112, P5-132, P5-134, P5-137. All other findings keep "Read in the area pass, not re-read."

## Counts (step2-final.md)

Findings P5-101 to P5-153: 53 (SAFETY 14, MAJOR 22, MINOR 17). Owner questions PQ-101 to PQ-123: 23 (SAFETY 12, MAJOR 9, MINOR 2).
