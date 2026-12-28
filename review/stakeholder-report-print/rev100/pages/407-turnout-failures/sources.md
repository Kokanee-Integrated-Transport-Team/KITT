# Sources, page 407 Turnout: Failures, Conflicts, Not Known

Revised 27 December. Takes in page 409 (conflicts and not known), which is dropped. The three designed responses at the top answer the host's "DESIGN IT" marks on sample page 81 (turnout hut failure, network cable break; turnout motor jam on the same table). Each open item now says why it matters (host, sample page 50).

Fact sheet: rev100/facts/B-turnouts.md and B-turnouts.corrections.md (row ids). TOS = test-oval system draft (marked do not build). PR280 = turnout confirmation proposal. FHC = hardware check of 25 December.

## Designed responses (drawing)

| Fact on the page | Source |
|---|---|
| Hut fails: D7 pulses stop, K-KA opens in about 100 ms, servo, lamps, K-FE and K-RT lose power together; signals dark = Stop | TF-03 (TOS:856); TL-06; TP-32 |
| Logic 5 V under 4.46 V: TL7705A opens K-KA | TF-04; TH-40 |
| State frame every 100 ms; receiver timeout 250 ms | TL-34 (TOS:400, 769, 786) |
| Turnout not lined, block counts occupied while its node is silent | TF-22 (DEC D-567 JQ-5); TF-20 |
| Live route over it ends in a full stop within about 0.45 s; hut restarts with the throw hold on | TF-03 |
| Moves only on a fresh command | TF-01 (DEC D-413) |
| CAN cable break: each hut keeps its own checks; nodes do not depend on the gateway; CAN is for feedback, commands start only in EX-RAIL | TL-36 (DEC D-400); TL-31 (DEC D-228, D-207); TS-01 (hold in the hut) |
| Frames older than 250 ms count as occupied; controller dead or cable cut: turnout expires, whole block occupied | TL-37; TF-20 (PR280:462) |
| What stops when one turnout's proof is lost: that train only, or full stop, all off: owner question open | TC-04 |
| Lined set again only on a fresh record from the expected controller | TL-54 (PR280:124-132) |
| Points jam: D6 off within 2 s; position UNKNOWN; event 20 after 5 s; no re-send; a person commands again | TF-08 (TOS:862); TS-17 |
| Frog stays dead: D8 low from move step 3, high only after the far end is proven | TS-03, TS-08, TS-11 |
| Servo on its own 5 V supply (accessory rail apart from logic) | TP-07, TP-08; HUT build_hut.py row 5 ("A controller restart caused by a jammed servo") |
| Not built or tested | Fact sheet overall status |

## Other failure cases

| Row | Source |
|---|---|
| Logic rail low | TF-04 (TOS:857); TH-40 |
| K-KA contact welds | TF-13 (TOS:876) |
| Contact wire open | TF-06 (TOS:860) |
| Wires A and B shorted | TF-07 (TOS:861) |
| IR receiver wire cut: proposal reads FOULED, relying on a pull-up at the node input; the draft's pin row for D34 to D36 lists no pull-up and states no result; check: input may float low = clear | PR 193 docs/turnout-clearance-sensors.md:105-108 ("a broken OUT wire (the node input's pull-up holds it HIGH)"); TOS:478 (D34 to D36 row, note column empty); FHC:683 (finding 3); TF-23, TF-34. Fable check of 27 December: "draft: reads FOULED" was wrong, the draft does not say it |
| DCC tap A or B open | TF-11, TF-12 (TOS:865, 866) |
| Supply for two huts fails; one hut's fault can drop both | TF-10 (TOS:855); TP-36 |
| TRACK POWER STOP | TF-18 (TOS:833); TP-40 |
| R.O.N.A.L.D. lost (PR 280 design): e-stop in about 1.1 s, lined latches clear | TF-19 (PR280:459) |
| Mains outage and return | TF-17 (TOS:848) |
| Hut supply at full size: one 24 V main with buck converters, ratings not known | Host's marks of 27 December (sample pages 184, 187), host-marks-219.md "Cost" |

## Open items (from page 409, with why it matters)

| Row | Source |
|---|---|
| Lined latch expiry: per-turnout task 1.0 s, or one guard loop 500 ms; no automated run before it expires on its own | TC-03; TL-51 (DEC D-400; SAF:43) |
| What a lost proof stops | TC-04 |
| PASS state: host decided none; PR 280 still has it | TC-01 (DEC D-709); TN-20 |
| Copies per packet 3 or 4; direction bit read as thrown | Corrections ("Conflict on copies per accessory packet"); TN-17 |
| Frog relay rating: NO 16 A read; NC not verified; 5 A short until the trip | TH-20, TH-26; TN-10 |
| Relays fit no socket; one board does not fit the hut | TC-12 (DEC D-735); TC-13 |
| Servo data not found; stall above 1.00 A needs a 2 A regulator | TN-01; TP-11 |
| Spring and switch forces; blade held at both ends | TN-03, TN-04 |
| Hut supply: 24 V main with buck converters, ratings and models not known | Host's marks of 27 December; replaces TN-24 (12 V supplies) |
| Huts for roughed-in turnouts; 4 straps give 15 ids, about 20 needed | TN-22, TN-23 |
| Polarity: which stock rail is red at each turnout, not metered | TN-09; page 410. The siding frog rail joiner is not open: the draft and the oval README cut both rails of both legs (TOS:83; origin/main:kitt/layouts/oval-4x8/README.md:100-109); removed after the Fable check of 27 December |
| Triangle and wye polarity-swap section | TN-26; TH-68 |
| Node program not written | TN-31 |
| Settled by (roles) | Section 8 of the fact sheet, "Who finds out" column |
