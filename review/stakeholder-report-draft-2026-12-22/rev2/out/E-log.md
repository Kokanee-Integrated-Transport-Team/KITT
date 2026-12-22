# Section E, draft 2: change log

Part revised: `review/stakeholder-report-draft-2026-12-22/rev2/parts/E.md`, written as `rev2/out/E.md`. Every line of the original is kept or revised; the only text removed is the E.2 "Ron's advice" column, replaced by a pointer column as G10 asks (each removed cell was checked against its E.1 entry or topic table, which states the same advice). Moved states were checked against `decisions.md` D-565 to D-571 and `handoff/ron.md` lines 100 to 131.

Categories: D569 (expansion check, D-569), MOVED (state changed after the section was written), G6 (options in prose), G10 (single source for advice), FIX (error against the sources).

1. **E intro, "Source and date".** MOVED. Was: sources up to D-569; "an answer given after the export is not reflected". Now: adds that draft 2 re-checked the moved states; Q-190 answered "Wait for stakeholder report", confirmed 20:42 UTC (13:42 Vancouver, UTC-7), card closed; Q-188 and Q-191 answered; the 12 open cards listed. Source: D-566, D-567, D-568; handoff/ron.md:107, :128.
2. **E intro, "Standing conditions".** D569. Was: an Expansion line only "where that changes the picture". Now: every entry has one, with the D-569 criteria (spare outputs and inputs, bus and node headroom, supply margin, enclosure space, far-end extension, no ceiling), safety and D-527 first, Ron's reading of D-569 to confirm with a dashboard row. Source: D-569.
3. **E intro, "How to read an entry".** D569. Was: no bullet for the Expansion line. Now: bullet defining it. Source: D-569.
4. **E.1.1 Q-181 (PAQ-1).** D569. Was: no Expansion line. Now: advice unchanged; master relay needs a DC contact per CSB1 J201 lead, a fourth for a fourth CSB1; a spare DC pole keeps growth open (not chosen or priced). Source: C.3.1; system-review.md:3102.
5. **E.1.1 Q-164 (PQ-104).** D569. Was: none. Now: advice unchanged; reset button per added booster under (b); added booster districts inherit P5-110. Source: C.3.7; system-review.md:3108 (item 7).
6. **E.1.1 Q-164 (PQ-111) = Q-183 (PAQ-2).** D569. Was: none. Now: advice unchanged; shield uses every header pin; PAQ-2 (b) leaves about 5 (U-301 UNVERIFIED); added districts come from boosters and each needs a CSB1-side detector input. Source: D.2.3; PA-25; P5-401.
7. **E.1.1 Q-164 (PQ-116).** D569. Was: none. Now: advice unchanged; (a) is per-node firmware; each added district needs one more detector and CSB1 input. Source: D.2.12.
8. **E.1.1 Q-164 (PQ-117).** D569 (G3). Was: none. Now: no effect on what can be added; advice unchanged; (b) and (c) stop more trains as districts grow (this report's reading); the advice already moves to (a) once EX-RAIL has a loco-to-district map. Source: system-review.md:998 to :1005.
9. **E.1.1 Q-164 (PQ-123).** G6. Was: options in prose. Now: short table (how, pros, cons, effect) for (a) and (b). Source: system-review.md:1043 to :1048; D-567 (JQ-8 (a)); P5-144.
10. **E.1.1 Q-164 (PQ-123).** D569 (G3). Was: none. Now: no effect; advice unchanged; the full-size plan's names (PD-1 to PD-5) already follow the no-clash rule for added districts. Source: system-review.md:3031.
11. **E.1.1 Q-194 (PQ-401).** D569. Was: "the D-569 revision pass ... is not yet done (handoff/ron.md:107), so the card's advice (a) stands". Now: result of the pass: advice (a) unchanged because (b) and (c), the only options that leave CS output B free, are UNVERIFIED and D-527 comes first; a second reversing section would need (b) or (c) proven first (this report's reading). Source: handoff/ron.md:110, :125; D-527; system-review.md:3454.
12. **E.1.1 Q-194 (PQ-403).** D569. Was: facts without a result. Now: advice unchanged; growth favours (a) over (b) because CSB1 header pins do not grow. Source: D.3.6 item 4; PA-25.
13. **E.1.1 Q-194 (PQ-404).** D569. Was: none. Now: advice unchanged; (b) needs a master contact per added supply, (a) nothing. Source: C.3.6.
14. **E.1.1 Q-129.** D569. Was: facts without a result. Now: advice unchanged; (c) is the option that scales; register kept up to date; full build-out GST leakage about 2.6 to 3.4 mA (UNVERIFIED). Source: C.3.5; P5-415; D-522 L7.
15. **E.1.1 Q-131.** D569 (G3). Was: none. Now: no effect; one Pi supply whatever the layout size. Source: C.3.10.
16. **E.1.1 Q-195 (PQ-402).** D569. Was: "Headroom figures are not yet computed (UNVERIFIED)". Now: no spare output at build-out (2 boards phase 1, 3 at build-out, all outputs used); D-501 growth needs a fourth CSB1 or a shield; step 4 plan recommends a booster for growth; current headroom for more trains not estimated (UNVERIFIED); costs per option; option advised unchanged ((a) is the only growth path possible under D-527); condition added: size enclosure, master relay poles and supply positions for one more CSB1. Cost about $173 to $190 CAD per CSB1 (D-384; currency of the lower quote not confirmed); allowance not priced. Source: system-review.md:3102, :3103, :3106, :3356; D-384; C.3.4; Q-164 card ($57.70 CAD shield).
17. **E.1.1 Q-195 (PQ-406).** D569. Was: "Neither is sized yet (UNVERIFIED)". Now: supply counts (4 to 7 GST60A12, 5 and 8 to 9 with fans; two worst-case nodes per run); enclosure already full at build-out; (b) needs receptacle changes (D-542); options advised unchanged; condition added: enclosure space, heat allowance and GFCI margin for more than 7 to 9 supplies; not priced. Source: system-review.md:3533, :3043, :3236, :2593; C.3.3; P5-409.
18. **E.1.1 Q-195 (PQ-407).** D569 (G3). Was: none. Now: advice unchanged; growth supports (a) because the oval stays the bench for every later change; cost of (a) over (b) as in the table. Source: system-review.md:3548; D-408 figure.
19. **E.1.2 Q-163 (PQ-103).** D569. Was: none. Now: advice unchanged; A uses no pins; B uses the only spare UART and rules out the shield. Source: D.2.2; D-249; L-32.
20. **E.1.2 Q-163 (PQ-115).** D569. Was: none. Now: advice unchanged, growth adds weight to (a): 10 to about 20 BD20s read by nodes on CAN; (b) does not grow; (c) has no full-size form. Source: D.2.1; system-review.md:3042; P5-410; U-301.
21. **E.1.2 Q-178 part 6.** D569 (G3). Was: none. Now: advice unchanged; nearest controller uses two of 15 to 19 spare Mega pins; hut 0 needs long leads and has no full-size form. Source: D.2.1; system-review.md:636.
22. **E.1.2 Q-166 (PQ-120).** D569 (G3). Was: none. Now: added districts add edges; (b) constrains every gap, (a) adds one input per edge node; option advised unchanged; condition added: node design keeps a spare input for a second DCC-presence tap (this report's reading); cost not in the record. Source: the entry's own table; Q-183 PAQ-4 pin count (system-review.md:1565).
23. **E.1.2 Q-195 (PQ-408).** D569. Was: facts without a result. Now: adds (c) effect; advice unchanged; address plan reserves addresses for added blocks. Source: D.2.9.
24. **E.1.3 Q-187 (JQ-1, JQ-2, JQ-3).** D569 (G3 for JQ-2 and JQ-3). Was: none. Now: advice unchanged; JQ-1 growth favours (b) or (c) (C.3.2); JQ-2 (a) one pin and switch per node; JQ-3 per-node procedure or part; no ceiling. Source: C.3.2; system-review.md:1565.
25. **E.1.3 Q-165 (PQ-108, PQ-121, KQ-1).** D569 (G3). Was: none. Now: no effect; all made inside each node; PQ-108 (a) three of about 19 spare pins; lamp count per turnout set by D-396. Source: system-review.md:930; D-396.
26. **E.1.3 Q-165 (PQ-110) = Q-183 (PAQ-3) = JQ-9.** D569. Was: none. Now: advice unchanged; HSU caps three readers per Mega; reader nodes added at the far end. Source: D.2.6; P5-410; U-409.
27. **E.1.3 Q-183 (PAQ-4) = JQ-17, JQ-18.** D569. Was: facts without a result. Now: advice unchanged; spare Mega pins take later per-node additions; pair controller does not fit. Source: J-33, J-34; system-review.md:1565.
28. **E.1.3 Q-178 part 7 = JQ-6.** D569 (G3). Was: none. Now: no effect; one relay per node, sized on one output's short. Source: J-38.
29. **E.1.3 Q-167 (PQ-112).** D569. Was: facts without a result. Now: advice unchanged; supports reader nodes on CAN at the far end. Source: D.2.6.
30. **E.1.3 Q-189.** FIX. Was: "The number of ids the strap scheme allows ... is not stated in the record (UNVERIFIED)". Now: four straps on A8 to A11 (J-6); if binary, 16 ids, fewer than 17 to 22 nodes (computed; encoding not stated, UNVERIFIED). Source: system-review.md:1957, :3042; D.2.5.
31. **E.1.3 Q-189.** D569. Was: no result. Now: JQ-11 to JQ-13 and JQ-16 set no ceiling; chain extended at the far end (D.2.4); advice unchanged; condition added: JQ-15 spec reserves strap pins for the full count plus growth (five binary straps, 32 ids, computed); no purchase cost. Source: D.2.4; D.2.5; system-review.md:1565.
32. **E.1.4 Q-180 (PAQ-7).** D569 (G3). Was: none. Now: advice unchanged, growth supports it; (a) protects every later Rev H board; (c) uses one more USB tier (U-18 UNVERIFIED). Source: D.2.7; D-501 (2).
33. **E.1.4 Q-193 (PQ-301).** D569 (G3). Was: none. Now: no effect; per-siding parts; (a) needs no CSB1 pin. Source: D.3.6 item 4; the entry's table.
34. **E.1.4 Q-193 (PQ-303).** D569 (G3). Was: none. Now: no effect; per transfer point; station board inputs already short. Source: PA-10.
35. **E.1.4 Q-193 (PQ-304).** D569 (G3). Was: none. Now: no effect; per lift; hand-clear input competes for IN6 (IN5 only with JP3 re-bridged). Source: system-review.md:2837, :2838, :2842; U-315.
36. **E.1.4 Q-193 (PQ-305).** D569. Was: result given. Now: adds that the expander form of (a) suits growth (U-302 UNVERIFIED); direct pins do not; no cost sourced. Source: D.2.8.
37. **E.1.4 Q-197 (PQ-306).** D569 (G3). Was: none. Now: advice unchanged; one input per pickup; (b) scales but is a train-release trigger open to a copied UID (safety first). Source: system-review.md:2983; P5-138.
38. **E.1.4 Q-184 (PAQ-6, PAQ-8).** D569. Was: facts without a result. Now: H1 takes 7 to 10 devices (U-318); each BOS unit on USB needs an isolator (D-503); advice unchanged for first runs, (c) strengthened long-term; wellness cables added later pass the hatch frames (L19; this report's reading). Source: D.2.7.
39. **E.1.5 Q-175.** D569. Was: advice "12 if PQ-405 (b), otherwise 14"; Expansion pointed to PQ-405 only. Now: part 2 advice revised to follow PQ-405's revised advice (14 if PQ-405 (a) fits, 12 only if not); confirmed count is the design build-out, not a ceiling (Ron's reading of D-569, to confirm); CAN chain extends at the far end. Source: D-501 (2); D-554 (3); D-569; system-review.md:3206, :3207.
40. **E.1.5 Q-169.** D569 (G3). Was: none. Now: advice unchanged because safety rules come first; L1 (a) narrows later routes. Source: the entry's table; D-569.
41. **E.1.5 Q-190 heading.** MOVED. Was: "(held open)". Now: "(open, D-568)". The heading anchor changes; no link in any part targets it (checked 0-front.md contents and parts A to E). Source: D-568.
42. **E.1.5 Q-190.** D569. Was: "(b) leaves the two junctions to later phases already in the track". Now: adds result (growth supports (b), advice unchanged) and cost of (b) over (a): two turnouts now (price not in the record). Source: system-review.md:3042.
43. **E.1.5 Q-190.** MOVED. Was: "Partial answer, shown as open ... The item is open, with a lean to (b)". Now: "Card status" line (Wait for stakeholder report confirmed 20:42 UTC (13:42 Vancouver, UTC-7), card closed, open question under D-533) and "Partial answer" line (20:14 row superseded by D-568, shown only as a partial lean; both cases kept, M-PD1 with 6). Source: D-568; handoff/ron.md:107; D-533.
44. **E.1.5 Q-194 (PQ-405).** D569 (priority item). Was: advice "(b), unless a scale drawing shows (a) fits"; Expansion said the revision pass was not done (handoff/ron.md:107). Now: advice revised: scale drawing (U-425) first, (a) if it fits, (b) only if not, never (c); Expansion states plainly that (b) removes one of two passing places and reduces growth, gives the cost of keeping the siding, says (c) is excluded because it amends the safety rule L11, and notes that PD-4 is not in phase 1, so waiting does not delay phase 1. Source: system-review.md:3031, :3036, :3510 to :3524, :3548; D-408; D-501 (2); D-554 (3); D-569; handoff/ron.md:110, :125.
45. **E.1.5 Q-170.** D569. Was: "Space allowances are not yet sized (UNVERIFIED)". Now: adds E2 and E3 trade-offs, result (advice unchanged) and the enclosure condition shared with PQ-402 and PQ-406; not priced. Source: D.2.7; system-review.md:3236.
46. **E.1.5 Q-173 question 10.** G6. Was: options in prose. Now: states why no table is given: a factual question; both options lead to a survey before any anchor. Source: the entry; Ron's advice on the card.
47. **E.1.5 Q-173 question 10.** D569 (G3). Was: none. Now: no effect; one survey of the suite's coffer finish serves every later anchor. Source: the entry's question.
48. **E.1.6 Q-162 (PQ-118).** D569 (G3). Was: none. Now: no effect; one keyboard and mouse; uses hub ports also needed by added stations. Source: U-318; D.2.7.
49. **E.1.6 Q-196 (PQ-502).** D569. Was: none. Now: advice unchanged; (a) is the expansion-friendly option; cameras cannot reach past about 30 m. Source: B.9; PA-15; L5.
50. **E.1.6 Q-197 (PQ-501, PQ-503, PQ-504).** D569. Was: none. Now: advice unchanged; PQ-501 Rev H or link spec per new station type; PQ-503 data-driven link registry (cost difference not estimated); PQ-504 no effect. Source: D.2.10; B.9.
51. **E.1.7 Q-192.** D569. Was: none. Now: no effect; settings judge wiring, not what is added. Source: B.5.5.
52. **E.1.7 Q-192, Status.** MOVED. Was: #250 and #244 heads only. Now: adds their place in the owner's approval order after #245 945fc4f, #93 0a186a8, #243 5253c24 and #242 388ef24. Source: handoff/ron.md:126; review/pr244-250-review-2026-12-22.md:117, :138.
53. **E.2 intro.** G10. Was: Blocks and severity key only. Now: adds the card status key and the rule that Ron's advice is stated once in E.1, with markers for entries the D-569 pass changed. Source: D-526, D-533; completeness.md G10.
54. **E.2 table.** G10. Was: column "Ron's advice" with a copy of each advice. Now: columns "Card status" and "Advice and options in" (pointer to the E.1 entry and the full table); severity, topic and blocks kept. Source: E.1 entries; completeness.md G10.
55. **E.2, Q-129 severity.** FIX. Was: S. Now: "S, M", matching E.1 ("SAFETY, MAJOR") and C.3.5's heading. Source: E.1.1 Q-129; C.3.5.
56. **E.2, Q-165 PQ-108, PQ-121, KQ-1 severity.** FIX. Was: S. Now: "S, M", matching E.1 (PQ-121 MAJOR). Source: E.1.3 Q-165.
57. **E.2, Q-190 topic.** MOVED. Was: "(held open, lean (b))". Now: "(Wait, D-568; partial lean (b))". Source: D-568.
58. **E.2 counts.** G10. Was: "43 lines covering 26 cards ...; 26 lines include a SAFETY part". Now: recounted from the table: 26 cards (12 open, 12 Wait, 2 not yet); 26 lines with a SAFETY part (23 S, 3 SAFETY and MAJOR), 14 M, 3 m. Source: the E.2 table; handoff/ron.md:107, :128.
59. **E.3 intro.** D569. Was: none. Now: Expansion line: these items have no options or advice here, so they are checked under D-569 when asked; items 2 and 3 are fed by E.1 entries with expansion results. Source: D-569; E.1.

Totals: D569 46, MOVED 5, G6 2, G10 3, FIX 3 (59 changes).

## Advice changed by D-569

Recommended option changed:

1. **Q-194 PQ-405 (E.1.5).** From "(b), unless a scale drawing shows (a) fits" to: make the scale drawing (U-425) first; (a) if both turnouts fit on open floor (passing place kept); (b) only if (a) does not fit; not (c) (it keeps growth only by amending the safety rule L11). Cost of keeping the siding against (b): two Peco turnouts (price not in the record) and two turnout nodes at about $237.64 CAD each, about $475.28 CAD (D-408 figure, system-review.md:3548); under (a) also the redrawn U-turn and PD-4 block plan (not costed).
2. **Q-175 part 2 (E.1.5).** Turnout count follows PQ-405's revised advice: 14 if PQ-405 (a) fits, 12 only if not; the count is the design build-out, not a ceiling (Ron's reading of D-569, to confirm). Cost as item 1.

Expansion-friendly condition added, option unchanged:

3. **Q-195 PQ-402 (E.1.1).** Size the enclosure space, master relay poles and supply positions for at least one CSB1 more than the three of the build-out. The fourth CSB1 costs about $173 to $190 CAD before tax, duty and shipping when bought (D-384); the allowance itself is not priced.
4. **Q-195 PQ-406 (E.1.1).** Enclosure space, heat allowance and GFCI leakage margin for more node supplies than the 7 to 9 of the build-out. Not priced (GST60A12 price not read, system-review.md:2593; enclosure not designed).
5. **Q-170 (E.1.5).** Same enclosure sizing as items 3 and 4. Not priced.
6. **Q-166 PQ-120 (E.1.2).** The node design keeps a spare input for a second DCC-presence tap so that (a) can be fitted at any later district edge (this report's reading). Part cost not in the record.
7. **Q-189 JQ-15 (E.1.3).** The CAN link spec reserves enough node id strap pins for the full count plus growth (four binary straps give 16 ids against 17 to 22 nodes; five give 32, computed). No purchase cost (spare Mega pins).

Conditions brought into E from the topic sections (already stated there; option unchanged): Q-181 relay with a spare DC pole (C.3.1, not priced); Q-193 PQ-305 expander form of (a) (D.2.8, U-302 UNVERIFIED, not priced); Q-195 PQ-408 accessory addresses reserved for added blocks (D.2.9, no cost); Q-197 PQ-501 a Rev H or written link spec with an e-stop message class for each new station type and PQ-503 a link registry read from data (B.9, cost difference not estimated).

## Not resolved

1. Peco SL-E88 and SL-E89 turnout price: not in the record, so the PQ-405 and Q-190 costs are incomplete.
2. Enclosure allowance, a relay with a spare DC pole, the GST60A12 and the second DCC-presence tap: not priced in any source.
3. Node id strap encoding (J-6): not stated, so the 16-id ceiling is conditional (UNVERIFIED).
4. PQ-405 (a) geometry: UNVERIFIED until the scale drawing (U-425) and joe-braun-FLOW's site material.
5. The revised advice on PQ-405 and Q-175 part 2, and the added conditions, are the result of this D-569 pass written for Ron; Ron's own confirmation of the revised advice is not recorded. Ron's reading of D-569 itself is still to be confirmed with a dashboard row (D-569, proof column).
6. Current headroom for more trains per district (system-review.md:3103) and DCC traffic above 20 blocks (PQ-408) are not estimated.
7. Other parts that repeat E's advice or counts and are now stale against this part (for the assembler, G10): 0-front.md:57 ("Thirteen cards are open ... Q-190 among them, held open", and "25 SAFETY, 1 MAJOR and SAFETY"; E.2 now gives 12 open and 23 S plus 3 SAFETY and MAJOR); A.md:683 (A.5.7: "The revision pass over every recommendation is still to be done"); A.md:693 and :705 (PQ-405 advice "(b), unless a scale drawing shows (a) fits"; now revised in E.1.5).
8. Card and PR states after 21:53 UTC 2026-12-22 (14:53 Vancouver, UTC-7) were not re-read (no dashboard or GitHub access in this task; D-550: do not chase).

## Verification

Adversarial check of this revision against the cited sources (`decisions.md` D-384, D-408, D-501, D-522, D-527, D-531, D-533, D-554, D-565 to D-572; `system-review.md`; `handoff/ron.md` lines 100 to 131 as the file stands now; parts B, C and D of draft 1 for the topic tables), a word diff of `rev2/parts/E.md` against `rev2/out/E.md`, an entry-by-entry check for the Expansion line, and a text scan. Results: CONFIRMED 50, CORRECTED 11, UNVERIFIED 8.

### Corrected in `rev2/out/E.md`

1. **Handoff line numbers, intro "Source and date".** `handoff/ron.md` now has the 21:56 UTC entry at :111, so the next-steps items are one line lower than the revision cited. Open cards: :128 became :110, :129 (item 7 and the 21:49 entry); range ":126 to :128" became ":126 to :129".
2. **Handoff line numbers, PQ-401 and PQ-405 Expansion lines.** "(handoff/ron.md:110, :125)" became "(handoff/ron.md:107, :110, :126)": :125 is the usage item; the D-569 revision pass is asked at :107 and in item 4 (a) at :126.
3. **Q-192 Status.** Approval order cited at :126 became :127 (item 5). Added the moved state in `decisions.md`: #245 approved by the owner at 945fc4f at 21:59 UTC (14:59 Vancouver, UTC-7), not yet queued (D-572); the intro's source line notes that Q-192's status uses D-572.
4. **Q-189 Expansion.** The 17 to 22 full build-out nodes were cited to system-review.md:3042 (detection and readers); the node count is at :3043. Citation corrected.
5. **Q-164 PQ-117 Expansion.** Said "Ron's advice already moves to (a)" once EX-RAIL has a locomotive-to-district map. The advice (E.1 and system-review.md:1005) is "then review (a)". Now: "already says to review (a) ... (system-review.md:1005); (a) is the option that scales (this report's reading)".
6. **Q-178 part 6 Expansion.** Said each added BD20 is read "using two Mega inputs of the 15 to 19 spare per node". The BD20 inputs D32 and D33 are already counted in the 49 of 68 pins used (system-review.md:1565), so the spare pins are not drawn on. Corrected.
7. **Q-187 Expansion, JQ-2 (a).** Said the extra pin is "within the 15 to 19 spare pins". The item J design puts the servo switch on D6 (system-review.md:2406), and whether D6 is inside the 49 to 53 pins already counted (system-review.md:2367) is not stated. Now says so, marked UNVERIFIED.
8. **Q-194 PQ-405, revised advice (safety first).** Option (a) moves the U-turn west, "over or against pod 1" (system-review.md:3517); L1 allows track over desks only on the straight (D-531 (1)). The revised advice "choose (a) if it shows both turnouts fit on open floor" now also requires the moved U-turn to stay clear of pod 1 under L1 and D-531 (1). Without this, the expansion-friendly option could have been taken at the cost of a safety rule, against D-569.
9. **Q-194 PQ-405 Expansion, wording.** "does not hold up phase 1" became "does not delay phase 1" (team writing rule on "hold").
10. **Q-195 PQ-402 Expansion, CSB1 price.** The line gives about $173 to $190 CAD per CSB1 (D-384) while PQ-407 gives about $164.00 to $173.11 CAD each (system-review.md:3548). Both are sourced; PQ-402 now names the second figure and where it is used, so the two entries do not read as a contradiction.
11. **Q-175 Expansion.** "The route's buses allow it to be extended at the far end" was supported only for the CAN chain (system-review.md:3206, :3207). Now: "The route's CAN chain can be extended at its far end".

### Confirmed

1. Q-190 state: "Wait for stakeholder report", confirmed 20:42 UTC (13:42 Vancouver, UTC-7), card and inbox row closed, 20:14 row superseded and shown only as a partial lean (b), both cases kept, M-PD1 with 6 (D-568; D-533; handoff/ron.md:107).
2. Q-188 answered (D-567) and Q-191 answered (D-566).
3. The 12 open cards named in the intro match handoff/ron.md:110 and :129.
4. The Q-190 heading change breaks no link: no part in `rev2/parts/` or `rev2/out/` links to it.
5. G10: each of the 43 removed E.2 "Ron's advice" cells is stated in its E.1 entry or the option list it points to (for example "latching relay, VBUS-open lead" in Q-181's option (a); "expiring latch" in PQ-115's option (a); "the card advised a heavier relay" in Q-178 part 7; "settled in substance by D-567" in PQ-123's Already answered; "Chairs count (study)" in Q-169's advice).
6. E.2 counts: 26 cards (12 open, 12 Wait, Q-129 and Q-131 not yet); 43 lines: 23 S, 2 "S, M", 1 "M, S" (26 with a SAFETY part), 14 M, 3 m.
7. FIX of E.2 severity for Q-129 ("SAFETY, MAJOR" in E.1 and C.3.5) and the Q-165 line (PQ-121 MAJOR in E.1).
8. FIX on Q-189: four straps on A8 to A11 (system-review.md:1957); 16 binary ids against 17 to 22 nodes is arithmetic; the encoding is not stated, and the entry marks it UNVERIFIED.
9. G6 PQ-123 table matches system-review.md:1043 to :1048 and D-567 (JQ-8 (a)).
10. G6 Q-173 question 10: the reason for no table is stated and matches the card options.
11. PQ-402 figures: outputs (system-review.md:3102), booster for D-501 growth (:3356), 2.25 A and growth current not estimated (:3103), about 4.8 mA per booster (:3106), $346.22 to $380.85 CAD for two (D-384, so about $173.11 to $190.43 each), $57.70 CAD per shield (C.3.4), D-527 statuses (only (a) possible with a stated change).
12. PQ-406 figures: 4 (5) GST60A12 in phase 1, 7 (8 to 9) at full build-out, two worst-case nodes per run (system-review.md:3043, :3533); enclosure contents (:3236); GST60A12 price not read (:2593); advice from C.3.3.
13. PQ-407 figures: $164.00 to $173.11 CAD per CSB1 and $237.64 CAD per node (system-review.md:3548; D-408: ($922.34 + $28.20) / 4).
14. PQ-405 facts: two passing sidings T-PN1, T-PN2 and T-PS1, T-PS2 (system-review.md:3031); PD-4 at full build-out, not phase 1 (:3036; D-554 (3)); two nodes 2 x $237.64 = $475.28 CAD; Peco price not in any source (searched).
15. PQ-405 advice change has the owner's rule behind it: D-569 names PQ-405 (b) as a case where flexibility changes the advice; handoff/ron.md:107 and :126 item 4 (a) ask for the pass. The revised advice keeps D-527 first ((a) only after the scale drawing, U-425) and excludes (c) because it amends L11.
16. Q-175 part 2 advice follows PQ-405; "not a ceiling" is marked as Ron's reading of D-569 to confirm; D-501 (2) supports the growth statement.
17. Q-181: one DC contact per CSB1 J201 lead, two and three CSB1 (system-review.md:3036, :3102, :3236; C.3.1).
18. Q-164 PQ-104: C.3.7; P5-110 for booster districts (system-review.md:3108).
19. Q-164 PQ-111: D.2.3 (about 5 pins left, U-301; A RailSync only, B reversing section).
20. Q-164 PQ-116: D.2.12.
21. Q-194 PQ-401: (b) and (c) are the options that leave CS output B free, and both are UNVERIFIED in the entry's D-527 line.
22. Q-194 PQ-403: system-review.md:3040; D.3.6 item 4.
23. Q-194 PQ-404: 4 to 9 supplies (system-review.md:3503); C.3.6.
24. Q-129: C.3.5; 2.6 to 3.4 mA (P5-415, UNVERIFIED as stated).
25. Q-131: C.3.10.
26. Q-163 PQ-103: D.2.2.
27. Q-163 PQ-115: 10 to about 20 BD20s (system-review.md:3042); D.2.1.
28. Q-166 PQ-120: (a) one opto input per edge node (entry table); 15 to 19 spare Mega pins (system-review.md:2367); the added condition is marked as this report's reading.
29. Q-195 PQ-408: D.2.9.
30. Q-187 JQ-1 (about 98 % of rating, C.3.2) and JQ-3.
31. Q-165 PQ-108, PQ-121, KQ-1: three pins of about 19 (system-review.md:930).
32. Q-165 PQ-110: D.2.6; U-409.
33. Q-183 PAQ-4: 49 to 53 of 68 pins used (system-review.md:2367, :2536).
34. Q-178 part 7: 6 A minimum, 10 A typical (J-38, in the entry).
35. Q-167: system-review.md:3206; D.2.6.
36. Q-189 condition: five binary straps give 32 ids (arithmetic); D.2.5 states the requirement.
37. Q-180: D.2.7; U-18 tier limit marked UNVERIFIED.
38. Q-193 PQ-301, PQ-303, PQ-304: entry tables; PA-10 (system-review.md:1646); IN6 and IN5 (system-review.md:2837 to :2842).
39. Q-193 PQ-305: D.2.8; U-302.
40. Q-197 PQ-306: system-review.md:2983; (b) copied UID con from the entry table (P5-138); safety kept first.
41. Q-184: D.2.7; U-318; D-503; the hatch frame statement is marked as this report's reading.
42. Q-169: entry table; safety rules kept first.
43. Q-190 Expansion: M-PD1 with 6 (system-review.md:3042); turnout price not in any source.
44. Q-170: D.2.7 (E2 and E3 trade-off); system-review.md:3236.
45. Q-162, Q-196 PQ-502, Q-197 PQ-501, PQ-503, PQ-504 and Q-192: B.9 (part B lines 575, 587, 599, 611) and B.5.5 (part B line 334); U-318.
46. E.3 Expansion paragraph.
47. All 43 E.1 entries have one "Expansion (D-569)" line; every option table and every "Ron's advice" in E.1 is followed by one. E.2's tables are pointers and E.3 has its own line.
48. Silent drops: the word diff shows no removed fact other than the logged replacements (the "not yet done" pass notes on PQ-401 and PQ-405, "Headroom figures are not yet computed" on PQ-402, the Q-189 "not stated" sentence, the Q-190 partial answer reworded with every fact kept, and the E.2 advice column, item 5).
49. Text scan of `rev2/out/E.md` and this log: ASCII only, no em or en dash, no form of the banned word, no emoji, no email address, no local path.
50. No new D-527 "possible" claim: the added text states no option as workable that its D-527 line does not already support; unpriced allowances are stated as not priced.

### Unverified (stays open)

1. Peco SL-E88 and SL-E89 price: in no source (searched `decisions.md`, `system-review.md`, `review/`); PQ-405 and Q-190 costs stay incomplete.
2. Enclosure allowance, a relay with a spare DC pole, the GST60A12 and the second DCC-presence tap: not priced in any source.
3. Node id strap encoding (J-6): not stated; the 16-id ceiling stays conditional.
4. PQ-405 (a) geometry, now including the moved U-turn clear of pod 1: UNVERIFIED until the scale drawing (U-425) and joe-braun-FLOW's site material.
5. Whether the JQ-2 servo switch pin D6 is inside the 49 to 53 pins already counted (system-review.md:2367, :2406).
6. Current headroom per district for more trains (system-review.md:3103) and DCC traffic above 20 blocks (PQ-408): not estimated.
7. Ron's confirmation of the revised advice on PQ-405 and Q-175 part 2 and of the added conditions; Ron's reading of D-569 still needs a dashboard row.
8. Card and PR states after D-572 (21:59 UTC, 14:59 Vancouver, UTC-7) were not re-read (D-550: do not chase).

### Advice changed by D-569 (final, after verification)

1. **Q-194 PQ-405 (E.1.5).** From "(b), unless a scale drawing shows (a) fits" to: make the scale drawing (U-425) first; (a) if both turnouts fit on open floor and the moved U-turn stays clear of pod 1 under L1 as amended by D-531 (1) (passing place kept); (b) only if (a) does not fit; not (c) (keeps growth only by amending the safety rule L11). Cost of keeping the siding against (b): two Peco turnouts (price not in the record) and two nodes at about $237.64 CAD each, about $475.28 CAD (D-408 figure, system-review.md:3548); under (a) also the redrawn U-turn and PD-4 block plan (not costed).
2. **Q-175 part 2 (E.1.5).** 14 turnouts if PQ-405 (a) fits, 12 only if not; the count is the build-out the design is sized for, not a ceiling (Ron's reading of D-569, to confirm). Cost as item 1.
3. **Q-195 PQ-402 (E.1.1), condition added.** Enclosure space, master relay poles and supply positions for at least one CSB1 more than the build-out's three; a CSB1 is about $173 to $190 CAD (D-384) or $164.00 to $173.11 CAD (system-review.md:3548); allowance not priced.
4. **Q-195 PQ-406 (E.1.1), condition added.** Enclosure space, heat allowance and GFCI leakage margin for more than the 7 to 9 supplies of the build-out; not priced.
5. **Q-170 (E.1.5), condition added.** The same enclosure sizing as items 3 and 4; not priced.
6. **Q-166 PQ-120 (E.1.2), condition added.** A spare node input kept for a second DCC-presence tap (this report's reading); cost not in the record.
7. **Q-189 JQ-15 (E.1.3), condition added.** Strap pins reserved for the full node count plus growth (five binary straps give 32 ids, computed); no purchase cost.

Conditions brought into E from B, C and D, option unchanged: Q-181 relay with a spare DC pole (C.3.1); PQ-305 expander form of (a) (D.2.8, U-302); PQ-408 reserved accessory addresses (D.2.9); PQ-501 Rev H or link spec per new station type and PQ-503 link registry read from data (B.9).

### For the assembler

Besides the stale lines the reviser listed (0-front.md:57; A.md:683, :693, :705), any part that repeats the PQ-405 advice should take the L1 and D-531 (1) condition of correction 8, and any part citing `handoff/ron.md` next-steps items by line should be re-checked against the current file (item 4 is :126, item 5 :127, item 7 :129).
