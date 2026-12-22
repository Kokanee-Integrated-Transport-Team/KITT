# Section D corrections (final of the first-draft section)

Input: sec-D-draft.md and fig/D1-links-test-oval.svg, fig/D2-links-full-size.svg, fig/D3-d527-verdicts.svg. Output: sec-D-final.md and the same three SVGs, corrected in place. Each SVG parses as XML; renders checked for clipping and overlaps.

Each checker problem was verified against the sources before it was applied. 31 problems: 31 applied (one with a different resolution, noted), 0 rejected.

| # | Where | Verdict | What was verified and what changed |
|---|---|---|---|
| 1 | D.3.5 pre-purchase list | Applied | system-review.md step 3 list (U-301, U-302, U-308, U-309, U-317, U-318 at :2992 to :3009), step 4 (U-409 :3585, U-418 :3594, U-423 :3599, U-426), HW-6 (:3756), item J unverified list (:2550 to :2594: SH-C30G USB serial, MCP2515 bit timing, shield identity, ISOW1044), L-94 (:1526), L-110. Lead sentence changed; group 5 added with a "When" column. U-426 (BD20 lead to M-PD1 if Q-190 is 6) added as well. |
| 2 | D.2.11 Q-190 row | Applied | D-568 (decisions.md:365) and the D-533 list (:330) confirmed. Status cell replaced with the checker's wording. |
| 3 | D-567 not reflected | Applied | D-567 (decisions.md:364) and the JQ-5 action (system-review.md:2054: rule goes into occupancy.py and the EX-RAIL path). Terms "District" note; D.1.4 and D.1.7 occupancy sentences; D.2.1 paragraph; D.2.11 Q-164 row (PQ-123 settled in substance by JQ-8 (a), card still open); L-56 note (microswitches). |
| 4 | 8f52c19 to 01e24ed | Applied | main head is 01e24ed; diff 8f52c19..01e24ed touches only the seven Cirkitt files named; CLAUDE.md:19, :81-82, udev rules :8-17, throttle_modes.py:278-279, myConfig.h:21, :28, kitt-camera.service:2 read the same; no can0, AF_CAN, SocketCAN or gs_usb under services, deploy, kitt or firmware. Commit replaced throughout; D.1.8 note added with D-570. |
| 5 | D-569 expansion | Applied | D-569 (decisions.md:366). An "Expansion (D-569)" line added to D.2.1 to D.2.10 and D.2.12, a D.2 intro paragraph, and D.3.6 item 4. Facts used: P5-410 (:3206), full-size BD20 on nearest node (:636), detection 10 to 20 BD20 and 10 to 40 readers (:3042), M-PD1 and M-PD2 (:3182-3183), 8874 takes all ten pins (:1566), U-318, D-501 (2). New point found while checking: J-6's four strap pins give 16 combinations if binary-coded, fewer than 17 to 22 nodes at full build-out (computed; encoding not stated, flagged). No advice changed; D.2.5 gains a spec requirement. |
| 6 | "Ten free header pins" | Applied | U-301 (:2992) lists the count as UNVERIFIED; pin table (:1566) and L-34 (:1463) confirm strap and input-only pins. D.2.3 (b) and D.3.6 (2) reworded with "about 5 left" (P5-301). |
| 7 | D.2.7 option (b), E3 missing | Applied | Layout study enclosure table rows E2 and E3 (review/full-size-layout-study-2026-12-22.md:641-642). (b) renamed to E2 with its verdict and distances; (d) E3 added after (c). Wording kept to the study's "hatch 1 about 12 m (beyond 5 m)"; the checker's "needs a repeater or a station bus" for E2 was not added because the study does not say it for E2. |
| 8 | D.1.3 missing links | Applied | Step 2 map rows are at system-review.md:519 (district presence), :524 (hut 0 and Grove), :527 (hut 0 I2C), :528 (turnout Mega SPI); the checker's line numbers were off by about two. Audit rows L-33 to L-35 (:1462-1464), L-97, L-98 (:1529-1530). Four rows added; station bus moved below the table as a full-size option. D.1.2 sentence and Figure D1 (detector note in the command station box) adjusted so "every link" is not overstated. |
| 9 | D.2.3 detector row | Applied | L-33 (:1462) and PA-26 (:1678). Supply condition added to both cells. |
| 10 | Rev H count | Applied | L-68 is at system-review.md:1499 (not :1508, which is L-77); BC-310 (:2810); U-318 (:3009). D.1.3 row, hub figure and Figure D1 (Glacier Station box line, hub line, legend note) changed. |
| 11 | D.2.1 J-5 conflict | Applied | J-5 action (:2060) and finding (:2057); P5-130; monitor nodes (:3182-3183). Cons and effect cells extended; a D-567 and J-5 paragraph added, with Ron's reading marked as such. |
| 12 | PQ-116 | Applied | Card text (Q-164), system-review.md:992-997 and P5-108 (:648-660, action proposing NmraDcc packet counting and a CSB1-side conditioning stage). New item D.2.12 with options, D-527 status (nodes: D3 is an interrupt pin, :1565; CSB1 side UNVERIFIED), expansion and status; summary row added; D.2.5 points to it. Placed after D.2.11 to keep numbering in order. |
| 13 | D.2.9 (a) D-527 wording | Applied | system-review.md:3571. Both places reworded. |
| 14 | D-540 cited for Pi silence | Applied | D-540 (:337) and D-545 (2) (:342). D.1.1 item 6 and the D.1.3 Rev H row corrected; the D.1.6 safe-state row keeps D-540, which covers the passive hold listed there. |
| 15 | prog_reader exception | Applied | system-review.md:485. Added to the D.1.8 bullet. |
| 16 | L-17 and PQ-113 | Applied | D-544 (1) to (3). D.1.3 Today cell and D.3.4 L-17 note changed. |
| 17 | Times without Vancouver | Applied | D-524 (decisions.md:321) at 03:25 UTC. Both times given with Vancouver. |
| 18 | Undefined terms, card part ids | Applied | Added rows: hut 0 (D-408; CLAUDE.md:82), EPICAC (D-254), Glacier Station (issue #173), the 8874 shield (PA-25), PN532 (D-409), SPI/I2C/UART/HSU, VBUS, open collector. Sources line defines PQ-, PAQ-, JQ-, KQ- (KQ- confirmed as item K, system-review.md:1114, :1215) and the U-3xx and U-4xx ranges. |
| 19 | Evaluative wording | Applied | "which is right", "scarcest physical resource" and "first purchase-gate check" removed as proposed. |
| 20 | CAN figures two ways | Applied | :1304 against :3206 and P5-410 (:3377). Step 4 sentence added in D.3.3. |
| 21 | JQ-10 (b) Nano R4 | Applied | system-review.md:2476; D-539. Row added to the full-size reader table, labelled "JQ-10 (b)" rather than "(b2)" so it does not clash with that table's option (b). |
| 22 | Hand throw (D-548) | Applied | D-548 (decisions.md:345); throttle_modes.py:306, :397 at 01e24ed. Added to D.1.1 item 1 and D.1.4. |
| 23 | Q-194 PQ-404 | Applied | Q-194 card and system-review.md:3495-3504. Master e-stop row and D.2.11 Q-194 row extended. |
| 24 | Rev H term, hatches | Applied | L-10 (:1438), L-77, Q-155, D-502. Term reworded. |
| 25 | BOS-1 Today cell | Applied | system-review.md:485 (P5-45) and the map BOS-1 row (:532). Prefix added. |
| 26 | Figure D3 list | Applied | Heading marks the list as audit rows only; two lines added naming J-14, BC-301, BC-303, HW-6, the step 4 USB row and P5-420; canvas height 694 to 730. D.3.3 caption sentence matched. |
| 27 | Figure D1 Micro-B | Applied | L-2 (:1430) "(likely)" and U-2 (:1755). Port A to C labels now say "(likely; U-2)". |
| 28 | Figure D2 test oval limit | Applied | Step 4 counts nodes only (:3206; 300 less 6 x 8 = 252, 300 less 6 x 11 = 234). Test oval label changed to 276 m for 4 nodes; red tick moved from 838.8 to 840.6 on the log scale. |
| 29 | Gateway USB serial | Applied | Item J unverified list and J-6 ("Whether its firmware reports a unique serial is UNVERIFIED"); D-545 (1). D.2.5 (a) D-527 cell extended. |
| 30 | ISO1042 rating | Applied, different resolution | P-18 (system-review.md:1349) gives both figures: 5000 Vrms for 1 minute and 1060 Vrms working. The two records do not conflict, so "UNVERIFIED which" was not used. D.1.3 row and the Figure D1 legend state both ratings with the P-18 source. |
| 31 | CLAUDE.md citation | Applied | main CLAUDE.md:19 reads "EX-RAIL must stay safe with the Pi offline". Citation added. |

Checks on the final: no em-dashes or en-dashes, no form of the banned word, no emojis, no non-ASCII characters, no local paths or email addresses; every Markdown table has a consistent column count.
