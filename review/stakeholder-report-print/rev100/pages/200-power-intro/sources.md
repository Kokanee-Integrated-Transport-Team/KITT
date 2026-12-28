# Sources: 200-power-intro (Track Power and DCC)

Fact sheet = rev100/facts/A-track-power.md; corrections = A-track-power.corrections.md. OV = coordination:review/drafts/test-oval-2026-12-24/test-oval-system.md.

| Fact on the page | Source |
|---|---|
| Chain: wall outlet 120 V 15 A; latching TRACK POWER STOP (proposed); two 15 V 5 A supplies (bought); command station and booster (bought); 4 outputs with firmware trip (designed); rails B1 to B6 laid, not tested (bought colour; no source records a test, fact sheet status words) | P-01, H-18, H-27, H-15, H-16, H-01, H-02, P-04 to P-07; D-206, D-323 (track laid, shorts found) |
| DCC: bipolar waveform on the rails from the 15 V supply; track voltage equal to supply voltage unverified | L-03; OV:396; CSB:20; N-04 |
| Command station EX-CSB1; ESP32-WROOM-32E; two TI DRV8874, track A and track B; 5 A per output | H-04, H-05, H-06; CSB:19-21 |
| Booster: second EX-CSB1, booster version is a firmware setting; RailSync input J110 into a TLP2361 optocoupler; own 15 V supply | H-02, H-08; CSB:61-64, 131-144; P-03 |
| Outputs separated by cuts in both rails | OV:83; INS:52-54 |
| After a trip the output latches off; power returns only on a person's command (owner decision: matthew-wahl-FLOW, 21 December, before the host role of D-663) | corrections (D-441); decisions.md D-441 (line 238) |
| Stop removes both 15 V supplies; Pi, nodes, hut 0 stay powered to report dead outputs | P-20; OV:294 |
| Nodes read DCC through fused taps and 6N137 optocouplers; a dead output gives no turnout command and no proceed signal | L-04, P-09; decisions.md D-412 (line 209: "A dead district therefore delivers no throw and no proceed aspect") |
| Test oval: system definition draft revision 4, designed | OV:1; fact sheet 1.2 (OV) |
| Full size: stop design, lift and hatch design, turning design, proposed | fact sheet 1.2 (ES, LH, TD) |
| Same two boards move to Phase 1 after the oval tests pass | corrections (D-582 PQ-407 (b)); decisions.md D-582 (line 379) |
| Oval outputs CS-MAIN (B1, B2), A1 (B3, B4), A2 (B5, B6), CS-PROG | P-04 to P-07; OV 2.2 |
| Full-size outputs not settled: three outputs on two boards (older draft) or one output for the Windermere loop | C-07; FS:432-448; D-733; LH:334 |
| Trip 3000 mA command station, 2000 mA booster (draft builds); full size 3.0 or 2.0 A host decision outstanding | C-03; OV:307; D-822 |
| Stop cuts: oval 120 V side; full size 15 V supply outputs through K-T1, K-T2 | C-01; OV:283-294; ES:79-82 |
| Reversing: oval none; full size Windermere and Port reversing sections proposed | OV:83 ("The oval has no reversing section"); H-65; TD:25-26 |
| Command station and booster kits with 15 V 5 A supply, bought, due 2027-01-04 to 2027-01-12 | H-01, H-02; D-687; OV:139 |
| Motor shield bought; BOM names EX-MotorShield8874; whether fitted at the fault and whether it survives not known | corrections (finances.md:56-60, "Motor shield, $56.54 CAD"); BOM:3; CFG:6-9 |
| USB isolators Adafruit 2107, 4, bought, arrival not recorded | H-25; D-686; D-687; N-25 |
| NCE BD20: 4 in hand by invoices, 3 more bought | H-49; C-12; D-697; D-737 |
| Strips, tap fuses (32 mA), bus wire 16 AWG: designed (to buy) | H-39 to H-45 |
| TRACK POWER STOP candidate POWERTEC 71755, 120 V 9 A, proposed | H-18; OV:141 |
| Insulated rail joiners code 100, 16 for 8 cuts, in hand or not not known | H-50; OV:155 |
| Power ban since the 15 December 2026 fault | fact sheet header; SAF; D-215; D-451 |
| Return conditions: isolators fitted in line on every USB link, 0 V confirmed floating; H6 check of every item connected during the fault; main passed the audit; coordinator records G1 to G3; each power-on needs the yes of the owner or the person at the hardware (source wording); none met; owner decision (D-215 amended by D-451, 21 December) | S-31 to S-34, S-44; SAF:50-69; D-215; D-451 |
| GFCI required for the full layout only; none fitted | C-18; D-451; S-44 |

Not sourced, left as not known: track voltage under load; whether the insulated joiners are in hand; motor shield condition.

## Revision of 27 December (host marks on the 219-page sample)

| Change on the page | Source |
|---|---|
| Cuts "placed where the final layout needs them" | host mark p9: rail cuts "WILL JUST DEPEND ON THE FINAL LAYOUT AND IS NOT A BIG DECIOSN" |
| Row "Hut supplies": oval PSU-A, PSU-B 12 V; full size one 24 V main, bucks to 12 V, ratings not known | A P-11, P-12 (D-633); host marks p184, p187 ("24V MAIN AND BUCK CONVERTOR") |
| Full-size stop and 24 V row: safety relays, K-T, K-S; 24 V main and bucks | A H-29, H-30, H-72; host marks p184, p187 |
| Table heading "what the oval proves before the shelves" | host mark p50 (every table says why it matters) |
| Return conditions and node bullet shortened, same facts | as above (S-31 to S-34; D-412) |

## Revision after the Fable check (27 December)

| Change | Source |
|---|---|
| Chain box: "rails laid B1 to B6, not tested", bought colour (was built, tested) | D-206, D-323; A status words; page 020 (turnouts "BOUGHT laid") |
| "(owner decision)" for the latch-off and the return conditions; last condition in the source wording | D-441, D-215, D-451 (writer matthew-wahl-FLOW); SAFETY.md lines 66-68; page 203 uses "owner decision" for D-566 |
| Heading "Rail Feed" (noun title) | host marks p3, p13 |
| Hardware Status heading gives its reason ("what is in hand and what is missing before the oval runs"); full-size stop and 24 V row removed, since it is not an oval part (on pages 202 to 204) | host mark p50 |
