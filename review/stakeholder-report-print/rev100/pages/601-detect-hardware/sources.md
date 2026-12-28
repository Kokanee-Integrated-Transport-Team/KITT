# 601 Occupancy Detection: Hardware, Power and Logic: sources

Fact sheet = rev100/facts/D-detection.md (row ids); corrections = D-detection.corrections.md. TOS = C:review/drafts/test-oval-2026-12-24/test-oval-system.md (coordination branch, draft "do not build"). FIN = C:finances.md. LHD/BKD/BAD = study design files named on the fact sheet, line numbers of those files.

| Fact on the page | Source |
|---|---|
| 120 V receptacle: circuit and breaker not known (NOT KNOWN) | fact sheet N01 |
| Mains cord: not known (Fable check of 27 December: the IEC C13 cord of TOS item 51 belongs to the GST40A12 supply, C14 inlet, item 50, which D-825 (1) replaced; no source gives the inlet or cord of the 24 V main supply, model not known) | TOS items 50, 51; decisions.md D-825 (1) |
| PSU-A MEAN WELL GST40A12-P1J, 12 V 3.34 A, hiccup above 105 % | fact sheet P03; TOS:205-208 |
| PSU type decided, purchase of the second not recorded (DESIGNED) | TOS item 50: "1 APPROVED; second decided (D-633), purchase not recorded" |
| One supply feeds two nodes (PSU-A: TC-01, TC-04; PSU-B: TC-02, TC-03) | TOS section 2.3 table |
| 2 A fast-blow 5 x 20 mm at the supply; 12 V pair 18 AWG (0.82 mm2) up to 3 m | fact sheet P03; TOS item 45, item 65 |
| 12 V in: 5.08 mm plug, Schottky diode | fact sheet P03 |
| MEGA-NODE-TC-01, one of four; Keyestudio KS0002 Mega 2560 R3 + KS0006; Mega or Nano reopened; PROPOSED | fact sheet H16; TOS items 25, 26; D-539 via H16 |
| Program every pass under 5 ms | fact sheet S10 (TOS:707) |
| D32 read through 10 kohm and 0.47 uF; 4.7 ms filter | fact sheet L04, H17, L05 ("20 ms drive + 4.7 ms filter") |
| Self-test: D11 drives 20 ms once a second while the block reads clear; BD20 must then read occupied, else unproven; occupied bit held in the window | fact sheet L05, S11 (TOS:715) |
| OKI no. 1 logic 5 V 1.5 A | fact sheet P03; TOS:315 (Logic rail OKI no. 1) |
| 0.5 A hold resettable fuse, both BD20 V+ feeds | fact sheet P03; TOS:329 |
| Pins: V+, 0 V, D32 in (10 kohm to 5 V, 0.47 uF), D11 out through 330 ohm | fact sheet L04, L05, P05; TOS:402, 477 |
| D33 in, D12 out: second BD20 B3 north main, same lead | TOS:93 (B3 read by TC-01 D33); TOS:402 (D32 or D33, loop-back D11 or D12) |
| CAN interface MCP2515, ISO1042, isolated, RJ45 x 2 | TOS items 39, 40, 42 |
| BD20 lead 4-core 24 AWG (0.20 mm2) up to 1.1 m: 0 V, LOGIC, V+, loop-back | fact sheet H18; TOS:240, 402 |
| JST PH 4-pin at the node, part number not chosen | fact sheet H19 (TOS:555) |
| NCE BD20 model 524-205; 4 in hand | fact sheet H01; C02 (4 newest count) |
| Senses the feeder in its hole, no contact | fact sheet H01 |
| B1 unit: bench test passed 16 Dec.; DCC test after power returns still to do (BUILT, TESTED) | corrections, H04 (inventory.toml:369-376) |
| Terminal 3 lights block light 1 (LED) | fact sheet H13, P04, L09 |
| Terminals 4 V+, 1 0 V, 2 LOGIC | fact sheet H06 |
| Loop-back 4 turns 30 AWG (0.05 mm2), back to terminal 1, 15 mA pulses | fact sheet H11, P05 (TOS:402) |
| Trip 8 mA at one turn (maker) | fact sheet H07, H09 |
| Nodes TC-02 to TC-04, Cat5e UTP daisy chain, 120 ohm end (PROPOSED) | TOS items 53, 54; TOS L11 (line 400) |
| CAN 125 kbit/s | fact sheet L06 |
| CAN adapter DSD TECH SH-C30G, listen-only (PROPOSED) | fact sheet L06; TOS section 1.3 (CAN adapter not ordered) |
| Raspberry Pi 5: first one lost 15 Dec.; replacement approved, order not recorded (NOT KNOWN) | origin/main:docs/test-track-sensors/README.md "The 2026-12-15 track fault" (Pi destroyed); FIN:14 (F-2 replacement "Approved; order not recorded"); decisions.md D-401 |
| Pi sets an expiring "block clear" latch per block; Pi off: all occupied | fact sheet L07 (D-587) |
| EX-CSB1 command station, output J101 (CS-MAIN), 15 V 5 A supply (BOUGHT) | fact sheet P01; TOS:91 (B1 on command station J101); decisions.md D-687 (CSB1s ordered) |
| Trip 3.0 or 2.0 A: not settled | fact sheet P01 (D-822) |
| Red and black bus 16 AWG (1.31 mm2) stranded | fact sheet P01 |
| Red feeder 20 AWG (0.52 mm2), about 0.3 m, once through the hole: 8 mA | fact sheet H09, H10, P01 |
| Black feeder direct to the bus | fact sheet H09 |
| B1 west curve 2.2 m, both rails cut at each end; inner rail red | TOS:91; D-214 (fact sheet 9.1); TOS:84 (red = inner rail) |
| Sensed: locomotive, or car with four 3.3 kohm axles | fact sheet H14 (D-386, D-822) |
| LOW = occupied (8 mA or more) | fact sheet L01, L04 |
| HIGH, test passed: Pi counts clear 1.0 s after occupied, only while track power is proven live | fact sheet L03 (occupancy.py clear_holdoff_s; live proof) |
| HIGH, test failed: open lead or dead BD20: unproven, occupied | fact sheet L04, F02 |
| Frame over 250 ms old: occupied | fact sheet L06, L08 |
| M9 ids 0x041 to 0x044, byte 3 occupied bits, byte 4 loop-back proven bits | fact sheet L06 |
| Foot: hut 0 reads BD20 on D24 with internal pull-up; cut lead reads clear | fact sheet L01, F01, C11 |
| Foot: BD20 draw under 0.05 A, not published | fact sheet P03 (TOS:329) |
| Foot: release time not published; window 100 ms or less | fact sheet L05, N03 |

Not sourced, left as not known: the mains circuit and breaker of the supplies (N01).

## Revision of 27 December (host marks of 27 December (rev100/host-marks-219.md))

| Change | Source |
|---|---|
| PSU-A GST40A12 replaced by "24 V main supply, one for the layout; rating and model not known yet" (DESIGNED: decided, not specified) | host marks p184 "24v MAIN ???? BUCK CONVERTOR", p187 "24V MAIN AND BUCK CONVERTOR"; decision of 27 December |
| "Buck converter, 24 V to 12 V, replaces the node supply; rating, model, place not known" (NOT KNOWN) | same marks; no source gives a rating, model or place |
| 2 A fuse and 18 AWG 12 V pair removed: "fuse and feed wire for 24 V: not set" | the old values belonged to the 12 V node supply (TOS:205-208, 302); no source gives them for the 24 V design |
| Raspberry Pi 5: "runs R.O.N.A.L.D.; replacement ordered (host)", BOUGHT | host marks p13 "ORDERED" (twice) and p159 "replacement not installed" struck; task brief: replacement main computer and command station ordered (host statement) |
| EX-CSB1: "replacement ordered (host)" | same |

## Fable check of 27 December

| Change | Source |
|---|---|
| Cord label "mains cord: not known" (was "IEC C13 cord"): the C13 cord of TOS item 51 belongs to the removed GST40A12 supply (C14 inlet, item 50); no source gives the cord of the 24 V main supply | TOS items 50, 51; decisions.md D-825 (1) |
| "B1, west curve, 2.2 m (estimate)": the TOS column is headed "Length (E)" | TOS:89-91 (section 2.2 table) |
