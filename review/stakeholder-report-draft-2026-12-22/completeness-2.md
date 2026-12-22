# Completeness check of the KITT stakeholder report, draft 2

Report checked: kitt-stakeholder-report-draft2.md. Draft 2 stamp: 22:09 UTC 2026-12-22 (15:09 Vancouver, UTC-7), states as at that time (decisions to D-575). Assembled after the stamp, at about 22:35 UTC (15:35 Vancouver, UTC-7), from the revised and verified sections rev2/out/A.md to rev2/out/E.md (each with its log and Verification section in rev2/out/A-log.md to E-log.md), the first draft's front matter and glossary (rev2/parts/0-front.md, rev2/parts/Z-glossary-figures.md), rev2/out/appendix-4-parts.md and rev2/out/fig-cited-log.md. Decision rows read to D-580; the rows after the stamp (D-574, D-576 to D-580) are listed in the report's status block and noted at the entries they affect. Requirements are those of completeness.md (draft 1), from D-525, D-526, D-527, D-533, D-550, D-564 and D-569 and the assembly task. No git command that changes anything was run.

## 1. Requirements and where draft 2 meets them

Status: Met; Partly met (a gap is listed in section 2); Gap.

| # | Requirement | Source | Where draft 2 meets it | Status |
|---|---|---|---|---|
| 1 | One full KITT summary report, written after Phase 5 and joe-braun-FLOW's site information | D-525 | Whole report; status line names the missing site material; A.5.6 lists what it must settle | Partly met (G1) |
| 2 | The basis of design | D-525 | A.3 (A.3.1 to A.3.5) | Met |
| 3 | A system overview naming every component not yet defined | D-525 | A.4.3 summary in the body (counts by group: 39 DECIDED, 25 PROPOSED, 38 NOT DEFINED of 102); Appendix 1 (all 102 rows, SA-01 to SA-102); A.4.5 lists the 38 NOT DEFINED items in the body; Figures A1 and A3 | Met |
| 4 | Communication items to finalise, with a few solutions each | D-525 | D.2.1 to D.2.12 with option tables, Ron's advice, Expansion (D-569) lines and card status; E.1.1 to E.1.3 | Met |
| 5 | Power items to finalise, with a few solutions each | D-525 | C.3.1 to C.3.10 with option tables, D-527 status and Expansion lines; C.3.11 summary; E.1.1 | Met |
| 6 | The 2026-12-15 electrical incident | D-525 | C.1.1 to C.1.3, Figure C1; A.1.3 | Met |
| 7 | Proposed mitigations for the incident | D-525 | C.1.4 to C.1.6, C.2.8 | Met |
| 8 | Many diagrams, meaningful and representative | D-525 | 13 figures drawn (fig/); 14 cited repository figures copied unchanged into fig/cited/ and checked (8 CURRENT, 6 OUT OF DATE in part); List of figures gives each verdict and where cited; each citation of an OUT OF DATE figure is marked in the text | Met; six cited figures not redrawn (G8 partly) |
| 9 | Every option very clear: how it works, pros, cons, effect on the rest of the design | D-525 | Option tables in B.5.5, B.9, C.3, D.2 and E.1; added in draft 2: PQ-123 (E.1.1), PQ-111 and PQ-117 (C.3.7), JQ-16 (D.2.5), full-size reader pros and cons (D.2.6); Q-173 question 10 states why it has no table | Met (G6 closed) |
| 10 | Everyone understands the full beer chain | D-525 | A.2, Figure A2; step 3 figures cited (the sequence figure is OUT OF DATE on D-574, after the stamp) | Met |
| 11 | Everyone understands the fail-safes and safety considerations | D-525 | C.4.1 to C.4.8, Figure C3; A.2.6; executive summary | Met |
| 12 | Usable by the stakeholders to finalise outstanding items | D-525 | Section E: E.1 (43 items), E.2 with card status and a pointer to the one entry holding the advice, E.3, Figure E1 | Met |
| 13 | Every card answered "Wait for stakeholder report" shown as an open question with options and Ron's advice | D-526, D-533 | E.1 entries; Q-190 now among them (D-568); Q-194 answered Wait after the stamp (D-577), noted at its four entries | Met |
| 14 | Parts already answered shown with the open part | D-533 | "Already answered" line in every E.1 entry; post-stamp answers added there (D-574, D-577 to D-580) | Met |
| 15 | Q-190: an open question under D-533 (D-568), with the 20:14 UTC row for (b) shown only as a superseded partial lean | Task; D-568 | E.1.5 Q-190 (card status, partial answer); D.2.11; A.5.3; A.5.8; E.2; executive summary ("held open" wording of draft 1 removed) | Met |
| 16 | Cards answered "Not yet" whose question stands (Q-129, Q-131) shown as open | D-533 | C.3.5, C.3.10, E.1.1, E.2 | Met |
| 17 | Physical connection audit: power input and every data port of every part, from datasheets or the part | D-527 (1), (3) | D.3.1 to D.3.3; Appendix 4 (64 rows, P-1 to P-64, power input, data ports with logic level, verdict or status, source line; owner decisions after the audit added to 22 rows) | Met (G2 closed) |
| 18 | Every proposed link and power path checked end to end | D-527 (1) | D.3.4 summary (counts by group, the 16 not-possible audit rows and 4 not-possible later rows by id); Appendix 2 (123 audit rows and 17 later rows, with growth ceilings notes); Figures D2 and D3 | Met |
| 19 | No option put as workable unless its connections are verified or marked UNVERIFIED | D-527 (2) | D-527 columns and lines in C.3, D.2 and E.1; D.3.5; D.3.6; section checks confirmed no "possible" claim lacks a source (B, D) | Met |
| 20 | The audit and its diagrams are a section of the report | D-527 (3) | D.3, Appendices 2 and 4, Figures D2 and D3, audit figures in fig/cited/ | Met |
| 21 | Physical possibility first, stated for future readers | D-527 (4) | D.3.1; A.1.1; executive summary | Met |
| 22 | System overview covers KITT LINK, Cirkitt and the whole codebase | D-564 (2) | Section B; B.7 summary table in the body, excerpts in Appendix 3 | Met |
| 23 | Written for engineers who read code, with short code excerpts | D-564 (2) | B.2, B.3, B.5, B.6; B.7 and Appendix 3; glossary | Met |
| 24 | Software parts written for the O&M manual | D-564 (3) | O&M marks on each B chapter (B.7 mark kept on the summary) | Met |
| 25 | One O&M manual for both layouts (Ron's reading) | D-564 (4) | B opening, B.10, E.3 item 7, glossary | Partly met (G4) |
| 26 | Proposals and advice emphasise flexibility for future expansion of the full layout | D-569 | An "Expansion (D-569)" line or column on every option table, proposal, recommendation and piece of Ron's advice in A to E (confirmed by each section check; all 43 E.1 entries); A.5.7 headroom table and list; front matter "What changed in draft 2" item 1; executive summary "Room to grow" | Met (G3 closed); the reading of D-569 is unconfirmed (G7) |
| 27 | The draft shows every open card as open; the final draft takes the owner's answers | D-550 | Status line; "Moved after the stamp" list; notes at entries; E.2 card status column | Met |
| 28 | Title, status line, "How to read this report" | Task | Title "KITT: summary report for the stakeholders (draft 2)"; status line with the stamp, G1 and D-550; "What changed in draft 2"; How to read updated for the appendices and fig/cited/ | Met |
| 29 | One-page executive summary | Task | Revised for the moved states, with a "Room to grow (D-569)" paragraph pointing to A.5.7; 893 words | Partly met: about 1.3 pages (G12) |
| 30 | Table of contents | Task | Regenerated with links, sections and subsections, glossary, list of figures and the four appendices; every link resolves to a heading | Met |
| 31 | Sections A to E in order, consistent numbering | Task | Unchanged; A.4.3, B.7 and D.3.4 keep their headings and anchors, now as summaries | Met |
| 32 | Cross-references fixed | Task | Every pointer to A.4.3, B.7 and D.3.4 names its appendix or is the summary itself; the appendix 4 pointer to the D.3.4 growth notes names Appendix 2; a scan finds no reference to a section, figure or appendix that does not exist | Met |
| 33 | Duplicate explanations reduced to one, with a pointer; no other content dropped | Task | G10 pointers in A.2.7, A.3.5, A.4.6, A.5.8 and E.2; every moved row present in its appendix (102 SA rows, 123 plus 17 link rows, 8 excerpts, 64 P rows) | Met |
| 34 | Terms used consistently | Task | One glossary | Met |
| 35 | Combined glossary and list of figures | Task | Glossary kept; List of figures updated with fig/cited/ copies, verdicts and where cited | Met |
| 36 | Final scan: no em-dash, en-dash, the banned word in any form, emoji, email address or local path | Task | Scan of the final file: ASCII only, none found; every table has a consistent column count | Met |
| 37 | Length: a main body for stakeholders and appendices for reference | Task (G5) | Appendices 1 to 4 (17,252 words); main body 103,770 words | Partly met (G5) |
| 38 | States moved to the stamp | Task | Front matter; A, B, C, D and E updated for D-572, D-573, D-575 | Met; rows after the stamp noted, not worked in (G11) |

## 2. Gaps G1 to G10 and new gaps

| Id | Gap (draft 1) | Status in draft 2 | What closed it, or what remains |
|---|---|---|---|
| G1 | joe-braun-FLOW's site material not received | Open | Not received. The full-size parts still rest on the preliminary floor plan (D-519) and the layout study. A.5.6 lists what it must settle; D-574 adds the keyboard's cable run at full size, and PQ-405 (a) geometry (U-425, with the moved U-turn clear of pod 1) waits for it |
| G2 | Per-part audit rows cited, not reproduced | Closed | Appendix 4 reproduces P-1 to P-64 (system-review.md:1314-1420; identical to review/physical-audit-2026-12-22.md), each field checked against its source line by script; owner decisions after the audit added as "After the audit" notes; P-32's "10 ordered" has the system-review.md:1290 caveat |
| G3 | 17 register entries without an Expansion line | Closed | Every option table, proposal and piece of Ron's advice in A to E now has an "Expansion (D-569)" line or column, including "no effect on growth; advice unchanged" with the reason; confirmed by the A to E section checks (E: all 43 E.1 entries) |
| G4 | One O&M manual for both layouts is Ron's reading | Open | No card or confirming row yet (decisions.md read to D-580). Needs the owner's answer or a card |
| G5 | Report about 79,000 words | Partly closed | Appendices 1 to 4 made (A.4.3, D.3.4, B.7 moved with summaries left in the body; Appendix 4 new). The main body grew to 103,770 words because draft 2 added an Expansion line to every recommendation and the section checks' corrections. No other single body table exceeds about 8,000 words (largest: A.5.7 headroom table, about 1,600), so no Appendix 5 was made. To close: issue the front matter, A.1, A.2, A.5.7, C.4 and E as the core review pack, or shorten the D-569 lines in the final draft |
| G6 | Some options in prose | Closed | Tables added: PQ-123 (E.1.1), PQ-111 and PQ-117 (C.3.7), JQ-16 (D.2.5), full-size reader pros and cons (D.2.6); Q-173 question 10 gives the reason it has no table |
| G7 | Readings of D-564 and D-569 not confirmed by dashboard rows | Open | No confirming row (decisions.md to D-580). Every "revised under D-569" is Ron's reading, to confirm. D-577 confirms that the PQ-405 entry keeps the D-569 passing-place note |
| G8 | 14 cited figures not beside the report | Partly closed | Copied unchanged into fig/cited/ (13 byte-identical to the coordination files; the main track plan from origin/main, unchanged by the #245 and #93 merges) and checked to D-575: 8 CURRENT, 6 OUT OF DATE (power-tree, data-links, mega-node-pinmap on D-554, D-555 and D-567; step3-beer-chain-sequence and step5-operator-day on D-574; step5-kitt-link-roles on the #92 and #93 merges and D-574). Marked in the List of figures and at each citation. Redraw or caption notes are for Ron to decide |
| G9 | Sections written from different bases | Partly closed | States brought to the stamp (D-575) in every section. Remaining: D-574 and D-576 to D-580, recorded after the stamp, are noted at their entries but not worked in (G11); the dashboard export (20:35 UTC) was not re-read; handoff/ron.md lines are cited at coordination a380ef0 (one line later at 5216f15 and after); `main` moved to c5683a6 and the sections read 01e24ed (effect on statements about main UNVERIFIED, A.4.4, D.1.8) |
| G10 | Advice repeated in short-form tables | Closed | A.2.7, A.3.5, A.4.6, A.5.8 and E.2 point to the one entry that states the advice. Remaining copies, compared with E.1 at assembly: A.5.3 (Q-190 narrative), C.3.11, the D.2 summary table, C.4.8 bullets. Aligned at assembly: PQ-405 (pod 1 and D-531 (1) condition added to A.5.7 item 1 and A.5.8) and PQ-406 (E.1.1 given C.3.3's second condition, the Phase II receptacles, FS:746, :756-757) |
| G11 (new) | Decision rows after the stamp not worked into the sections | Open | D-574 (Q-197 answered), D-576 (#243 approved), D-577 (Q-194 Wait), D-578 (Q-192 (a); #250 head will change and needs re-review and a new approval), D-579 (Q-187 JQ-2 (a)), D-580 (Q-196, one person for any testing, Ron's reading to confirm). Noted in the status block, at the E.1 entries, in E.2 and in B.5.4, B.9, C.3.8, D.2, D.2.10; other mentions (A.2.7, A.5.8, C.4.8, A.4.4's "#250 ready") show the stamp state. The final draft takes them in (D-550) |
| G12 (new) | Executive summary longer than one page | Open | 893 words against about 660 in draft 1, after the D-569 paragraph and the post-stamp notes. Shorten in the final draft once the post-stamp answers are worked in |
| G13 (new) | Node id strap count differs between D.2.5 and E.1.3 | Open | D.2.5 sizes the node id field at six straps (64 ids, the length-limited node count, computed); E.1.3 notes five binary straps give 32 ids (computed). Both exceed 17 to 22 nodes plus growth; the J-6 encoding is UNVERIFIED. Ron to settle which the JQ-15 link spec reserves |

## 3. Advice changed by D-569

Ron's reading of D-569, to confirm with a dashboard row (G7). Safety rules and D-527 come first. Costs are in CAD before tax, duty and shipping where the source says so.

### 3.1 Advice changed

| # | Place in the report | Item | Old advice | New advice | Cost | Source |
|---|---|---|---|---|---|---|
| 1 | A.5.7 item 1; A.5.8; E.1.5 Q-194 (PQ-405); C.4.8 defers to E.1.5 | Q-194 PQ-405 (SAFETY), north passing siding's turnouts over the desks | (b) delete the siding (12 turnouts), unless a scale drawing shows (a) fits | Make the U-425 scale drawing before the owner answers; choose (a) if both turnouts fit on open floor and the moved U-turn stays clear of pod 1 (L1 allows track over desks only on the straight, D-531 (1)), which keeps the passing place; (b) only if (a) does not fit; (c) not advised, because it relaxes L11. Under D-527, (a) is not put as workable until the drawing shows it fits | Keeping the siding against (b): two Peco turnouts (price not in the record) and two turnout nodes at about $237.64 CAD each, about $475.28 CAD (computed; system-review.md:3267, :3548, D-408 figure, before item J's additions); under (a) also the redrawn U-turn and PD-4 block plan (not costed) | system-review.md:3510-3524, :3031; D-501 (2); D-531 (1); D-569; D-577 keeps the note |
| 2 | E.1.5 Q-175 part 2 | Q-175 (SAFETY), turnout count | Confirm 12 (card); on revision 2, 14 as drawn or 12 if PQ-405 (b) | 14 turnouts if PQ-405 (a) fits, 12 only if it does not; the count is the build-out the design is sized for, not a ceiling (Ron's reading) | As item 1 | D-554; E.1.5 |

### 3.2 Option unchanged, provision for growth added

| # | Place in the report | Item | Option advised (unchanged) | Added provision | Cost | Source |
|---|---|---|---|---|---|---|
| 3 | A.5.7 item 2; C.3.4; C.3.11; E.1.1 | Q-195 PQ-402 (MAJOR), boosters at full size | (a) CSB1 boosters, one per two districts, with the P5-110 fix as a gate | Reserve an enclosure position for a fourth CSB1 and its supply within 0.5 m RailSync reach, terminal block positions 6 and 7, and a spare master relay pole; size enclosure, relay poles and supply positions for at least one CSB1 more than the build-out's three | A fourth CSB1 about $164.00 to $173.11 CAD (system-review.md:3548) or about $173 to $190 CAD (D-384) when used; reservation, supply and pole not priced; option (b) shield $57.70 CAD (SR:955), fit UNVERIFIED | system-review.md:3102, :3264; D-384 |
| 4 | A.5.7 item 3; C.3.3; C.3.11; E.1.1 | Q-195 PQ-406 (MAJOR), node supply position | (a) for phase 1; (b) revisited for PD-4 and PD-5 once receptacles can change | Enclosure space, heat allowance and GFCI leakage margin for more than the 7 to 9 supplies of the build-out; the layout study's Phase II receptacles (including the west-end K receptacle) when receptacle changes are next possible (Q-172, D-542). E.1.1 aligned with C.3.3 at assembly | Not estimated (GST60A12 price not read, system-review.md:2593; enclosure not designed) | FS:746, :756-757; system-review.md:3043, :3533 |
| 5 | E.1.5 Q-170 | Q-170 (MAJOR), screen and enclosure positions | As on the card | The same enclosure sizing as items 3 and 4 | Not priced | E.1.5 |
| 6 | C.2.6 (P5-414); C.3.1; C.3.11; D.3.3 (PA-1); E.1.1 | Q-181 PAQ-1 (SAFETY), track power stop latch | As in C.3.1 | Master relay with at least four DC contacts (one spare pole), or a scheme that adds contacts without replacing the relay; a shield's own J201 lead also needs a contact (this report's reading) | Not known | system-review.md:3102, :3264 |
| 7 | A.5.7 item 4; D.2.7; E.1.4 | Q-184 PAQ-6 (MAJOR), full-size machine links | Decide the enclosure first; links (a) for the first runs, (c) as the long-term path | Keep the raceway route along the track for the station bus and the e-stop loop; size the enclosure for a fourth CSB1 and its supply with a fourth master relay contact; keep spare labelled USB ports on H1 in the enclosure, never within reach of a Rev H (PA-7); check L-110 and U-38 before phase 1 is wired | CSB1 as item 3; isolator about $51.00 CAD per added BOS on USB (D-503, repository figure, unverified); rest not priced | study:761; PA-7; D-503 |
| 8 | C.2.7 | PA-15, the Pi's USB hub | Self-powered hub of 7 or more ports | Choose the hub port count from the device register with spare ports, or plan a second station hub H2 (Q-184) | Not known | PA-15 |
| 9 | A.5.7 item 5; D.2.5; E.1.3 | Q-189 JQ-15 (MAJOR), CAN turnout link spec | (a) | Size the node id field and straps for the full node count plus growth, with an id range for monitor and reader nodes (D.2.5: six straps, 64 ids; E.1.3: five binary straps, 32 ids; both computed; see G13) | Two Mega pins per node and the strap parts, not priced | J-6; system-review.md:3043 |
| 10 | D.2.4 | Q-189 JQ-14 (MAJOR), CAN cable | As in D.2.4 | End the phase 1 CAN chain at T-S with a jack for the extension, with a 60 ohm check after each stage | Not recorded | P5-410 |
| 11 | A.5.7 item 6; D.2.9; E.1.2 | Q-195 PQ-408 (MAJOR), block light data | (a) | Reserve accessory addresses for added blocks; confirm two free I2C addresses on each node (U-418, U-423) | None recorded | D.2.9 |
| 12 | D.2.3; D.2 summary row | Q-164 PQ-111 = Q-183 PAQ-2 (MAJOR), RailSync source | Test oval: PAQ-2 (b), unchanged | Full size: grow by an added CSB1 booster per two districts (PQ-402 (a)), not PAQ-2 (b), because a PD-1 short would then drop every booster district (safety first) | CSB1 about $164.00 to $173.11 CAD (system-review.md:3548; about $190 CAD at the D-384 store price), plus a floating supply and a master relay contact (not priced) and the PA-24 resistor | P5-127; system-review.md:3106 |
| 13 | D.2.8; C.4.4; E.1.4 | Q-193 PQ-305 (SAFETY), station holds to the CSB1 | (b) with (a) for the remaining inputs | (a) in its I2C expander form, because direct pins cannot cover the full build-out (about 17 inputs against about ten pins, computed); depends on U-302; if U-302 fails, direct pins take about 5 inputs (oval) or about 3 (five full-size detectors) | Not priced | U-301, U-302 (UNVERIFIED) |
| 14 | B.9; E.1.4 | Q-197 PQ-306 (MAJOR), unloading confirmation at full size | (c) a wired CONFIRM if an input is free, otherwise Wait with Q-170 | Put the CONFIRM input on a board with inputs to spare (for example the second Glacier Station board), not the wall-lift board's only spare; UNVERIFIED until the input allocation is made. After the stamp the owner chose (a), against this advice (D-574) | Not recorded | system-review.md:2983, :2837 |
| 15 | B.9; B.8; E.1.6 | Q-197 PQ-503 (MAJOR), KITT LINK work before the first live run | (a); answered (a) after the stamp (D-574) | Build the link registry for any number of named links read from data | Not estimated | link_monitor.py:63; P5-506 |
| 16 | B.9; D.2.10; E.1.6 | Q-197 PQ-501 (MAJOR), e-stop indication | (a); answered (a) after the stamp (D-574) | Give every new station type a Rev H or a written link spec with an e-stop message class | Not estimated | D.2.10 |
| 17 | B.8 | Code limits on `main` (no card) | Not applicable | The CAN reader takes node ids and their blocks and turnouts from layout data, sized for 17 to 22 nodes with room above; districts, latches and node contacts as lists (P5-507); the block light logic reads the layout folder and its 16-block limit (block_lights.py:77) is justified or lifted; link registry and link owners read from data (link_monitor.py:63) | Not costed | system-review.md:3206; P5-507 |
| 18 | B.5.4 | PR #93 LIVE compare | Approve the ready heads (merged, D-575) | Key the LIVE compare per district rather than by track letter (M3) once districts are in the wiring data | Not costed | review/pr93-245-review-2026-12-22.md:45, :61 |
| 19 | E.1.2 | Q-166 PQ-120 (MAJOR), signal heads at district edges | As on the card | The node design keeps a spare input for a second DCC-presence tap (this report's reading) | Not in the record | E.1.2 |
| 20 | C.2.8 | Step 17 before the first power-on (Ron's proposal) | As written | Repeat the D-331 nuisance-trip test and update the leakage register whenever supplies are added for growth | Not costed | D-331 |
| 21 | C.2.5 | Track beyond the build-out (this report's reading) | Not applicable | Feed added track as a new district, not by extending a bus (D-412) | One output per district | D-412 |
| 22 | D.3.3 | PA-7 action | Unchanged | Growth capacity is kept on H1 in the enclosure | None recorded | PA-7 |

### 3.3 Checked, no change

1. JQ-8 departure at full size (no card yet; A.5.7 item 7): no advice given. Result: growth favours (a) or (c) over (b) (P5-127; system-review.md:3106); that more districts drop with each booster added is this report's reading.
2. Q-190 (D.2.11, E.1.5): expansion supports Ron's advice (b), 8 turnouts; cost of (b) over (a) is two turnouts bought now (price not in the record). The card stays an open question (D-568).
3. Q-126 (C.1.4): superseded by D-451; the decisions in that table apply again to every added item.
4. Every other proposal and piece of advice: "no effect on growth; advice unchanged", with the reason on its own line.

## 4. Unverified after draft 2

1. joe-braun-FLOW's site material (G1), including PQ-405 (a) geometry (U-425, the moved U-turn clear of pod 1), the enclosure position, receptacles, cable routes and the keyboard's USB cable run under D-574.
2. Ron's readings of D-569 and D-564 (G7); every "revised under D-569" and every added provision.
3. Whether the #245 and #93 merges (c5683a6) change any statement about `main` (A.4.4, D.1.8); D.1.8 was read at 01e24ed.
4. Ready states against meta/prs (D-379); #249 has no review record; #250 minors: nine ids in the record against ten in the handoff; #250's head will change (D-578).
5. #93 N2's GUI side at runtime.
6. The 20 AWG rating (D-566) from the maker's datasheet for the cable bought; whether the CEC governs in BC is not confirmed here.
7. The PQ-306 input allocation; the two free hut 0 inputs and status contact parts for PQ-501 (HW-6).
8. The reason for MAX_BLOCKS = 16; open PR heads not read for count limits; EX-RAIL id limits; the number of track outputs a CSB1 has.
9. Zone runs over 25 m and district buses over 41 m; rail resistance.
10. Loco draw for D-501 growth against 2.25 A per output; current headroom per district for more trains; DCC traffic above 20 blocks.
11. Prices: GST60A12, CSB1 supplies, the relay pole, the hub, receptacle work, the enclosure and its allowance, Peco SL-E88 and SL-E89, the second DCC-presence tap.
12. E-stop loop current, relay coil and reach distance (U-414).
13. 8874 shield fit, jack rating and BOOST on tracks C and D (PQ-402 (b)).
14. About 5 free command station pins (U-301) and expander support (U-302).
15. The 30 m USB camera reach in the Q-196 bullet (from B.9's reading; PA-16 does not state it).
16. The J-6 strap encoding (the 16-id ceiling is conditional) and the strap count to reserve (G13).
17. Whether D6 (JQ-2 (a) switch pin) is already counted in the 49 to 53 Mega pins; the servo supply switching part and pin under D-579.
18. The JQ-8 "rises with each booster" reading.
19. Section A: elaborations/Q-166 was not read; the reviser's 11-item list stands as given (Section A check).
20. D.2.2: the dashboard card's own advice text was not re-read (questions.md:54 confirmed).
21. Appendix 4: P-32 "10 ordered" (D-530) not confirmed by riley316 (system-review.md:1290); P-8 keyboard cable run (D-574); P-63 20 AWG rating (D-566); 13 UNVERIFIED marks in all.
22. Six cited figures OUT OF DATE in part, not redrawn (G8).
23. Decision rows after the stamp (D-574, D-576 to D-580) not worked into the text (G11); D-580's scope (test runs only, or also supervised delivery runs) is open and is Ron's reading to confirm.
24. The dashboard export of 20:35 UTC was not re-read; card states after it come from decision rows only.

## 5. Word counts

Counted as whitespace-separated tokens, as `wc -w` counts them (table pipes and code included), on the final file.

| Part | Words |
|---|---|
| Front matter (title, status, moved after the stamp, what changed, how to read, executive summary) | 3,269 |
| Executive summary alone (included above) | 893 |
| Contents | 285 |
| Section A | 19,447 |
| Section B | 13,413 |
| Section C | 21,622 |
| Section D | 19,821 |
| Section E | 22,396 |
| Glossary | 3,517 |
| **Main body (front matter to the end of the glossary)** | **103,770** |
| List of figures (between the body and the appendices) | 2,010 |
| Appendix 1, component register | 3,888 |
| Appendix 2, links and power paths | 5,992 |
| Appendix 3, code excerpts | 1,348 |
| Appendix 4, parts | 6,024 |
| **Appendices** | **17,252** |
| Whole file | 123,032 |

For comparison, the first draft file was 87,721 tokens by the same count.

## 6. Checks made at assembly

- Decision rows D-565 to D-580 read in decisions.md; handoff/ron.md lines 100 to 131 read; line numbers cited in the sections confirmed at coordination a380ef0 (the ready list moved from :127 to :128 at b011f72).
- Every text replacement at assembly was matched exactly once against the section files before it was applied.
- Row counts after the move: 102 SA rows in Appendix 1; 123 audit rows and 17 later rows in Appendix 2; 8 excerpts in Appendix 3; 64 P rows in Appendix 4.
- Counts in the summaries recomputed from the moved rows: A.4.3 by group (39, 25, 38); D.3.4 by group (22, 71, 16, 14, matching D.3.3).
- Cross-reference scan: every section id cited exists as a heading; Appendix 1 to 4 and Figures A1 to E1 exist; every contents link resolves.
- Final scan of the file: ASCII only (no em-dash or en-dash), no form of the banned word, no emoji, no email address, no local path; every table has a consistent column count.

## Critic: main body

Checked at 22:38 to about 22:50 UTC 2026-12-22 (15:38 to 15:50 Vancouver, UTC-7), on kitt-stakeholder-report-draft2.md from the start through the end of the glossary, against decisions.md D-560 to D-581 (coordination branch at 6418a0a), handoff/ron.md lines 100 to 131 and system-review.md:3267, :3548. No git command that changes anything was run. Small edits only, each logged below.

### Findings and fixes

| # | Check | Finding | Fix made (place) | Source |
|---|---|---|---|---|
| 1 | (2), (6) states | D-581 (22:31 UTC (15:31 Vancouver, UTC-7), committed 22:32:53 UTC as e88bd26, after the assembler's read to D-580 at 22:32 UTC): Q-166 PQ-120 answered (b), as Ron advised; fallback (a) comes back as a new card, not assumed; Q-166 fully answered. Draft 2 showed Q-166 as open everywhere | Added item 7 to "Moved after the stamp" and its read time to that block's opening line; "Basis" names D-581; executive summary "Decisions needed" lists Q-166 with D-581; A.4.6 row Q-166 (partly answered column); D.2.11 status row; E.1.2 Q-166 "Already answered" (with the note that the spare-input condition stays this report's reading and does not choose (a)); E.2 row status; E.2 post-stamp counts now 7 open (named), 13 Wait, 2 not yet, 4 answered (computed); E "Source and date" list | decisions.md:378 (D-581) |
| 2 | (2) states | D-578 (#250 head will change, needs re-review and a new approval) was noted only in E.1.7 and E.2; A.4.4, B.5.4 (#250 row), B.5.5 (Q-192 status paragraph) and C.3.8 still said the approval at 0425bd6 comes with the Q-192 answer, with no post-stamp note | Post-stamp sentence added in A.4.4, B.5.4 #250 row, B.5.5 status paragraph and C.3.8 ("Q-192 (SAFETY, open at the stamp)"); front matter items 2 and 4 now name A.4.4, B.5.4, B.5.5 and C.3.8 | decisions.md:373, :375 (D-576, D-578) |
| 3 | (1), (3) PQ-406 | A.5.7 item 3 and the A.5.8 PQ-406 row gave the provision as "more supplies than the seven of the build-out" and omitted the GFCI leakage margin and the Phase II receptacles named in C.3.3 and E.1.1 (FS:746, :756-757) | A.5.7 item 3 and the A.5.8 row aligned with C.3.3 and E.1.1: space, heat allowance and GFCI leakage margin (Q-129) for more than the 7 to 9 supplies; the Phase II receptacles including the west-end K receptacle when receptacle changes are next possible (Q-172, D-542); cost not estimated | C.3.3 conditions 1 and 2 (report); system-review.md:3533, :3043 |
| 4 | (1), (3) PQ-402 | A.5.7 item 2 omitted the 0.5 m RailSync reach and the sixth and seventh terminal block positions that C.3.4 and the completeness note give | Added to A.5.7 item 2, with a pointer to C.3.4 | C.3.4 (report); system-review.md:3102, :3264 |
| 5 | (2) stale strings | Every hit for 04cee58, 81b9e35, d9681d9, "changes needed", #92, Q-190 checked: all are history stated with the later state (#92 merged 01e24ed, D-570; #93 round 2 ready at 0a186a8, approved D-573, merged c5683a6, D-575; Q-190 Wait, D-568, card closed, 20:14 UTC row superseded). No hit for "held open", "to confirm in Ron" or "approved, not queued"; "not queued" appears only for #243 (D-576), correct | None needed | decisions.md:362-377 |
| 6 | (1) Expansion lines | All 43 E.1 entries have an "Expansion (D-569)" line (script); every B, C and D subsection with a "Ron's advice" line has an Expansion line. PQ-405 states plainly that the advice changes, with the expansion-friendly option (a) and its cost (two Peco turnouts, price not in the record; two nodes about $475.28 CAD); PQ-402 and PQ-406 state plainly that the option is unchanged and give the provision and its cost ($164 to $190 CAD per CSB1; PQ-406 not estimated). Cost figures checked at system-review.md:3267 and :3548 | None beyond fixes 3 and 4 | system-review.md:3267, :3548; D-384 |
| 7 | (4) appendix pointers | Appendix 1 to 4 each exist; every mention of A.4.3, B.7 and D.3.4 outside its own heading names its appendix; no Appendix 5 cited | None needed | Report |
| 8 | (5) executive summary | Counts agree with the body (102 components 39/25/38; 123 links 22/71/16/14; 43 items, 23 S + 3 S and M + 14 M + 3 m, recounted from the E.2 table; 12 open, 12 Wait, 2 not yet at the stamp); safety point 4 cites main CLAUDE.md:56-57, which hold the two-person rule (read at origin/main); D-580 cites lines 56 to 58, both correct for the rule and its next line | Only fix 1 (Q-166) | origin/main CLAUDE.md:56-58 |
| 9 | (7) writing rules | After the edits: ASCII only, no em-dash or en-dash, no form of the banned word, no emoji, no email address, no local path; " - " appears only in arithmetic and a code excerpt; every table has a consistent column count; every contents link resolves | None needed | Scan script |

### Not fixed (for Ron)

1. **One source of advice (check 3), partly met.** The short-form tables in A and the E.2 table are pointers, as claimed. But every item whose options sit in B.5.5, B.9, C.3 or D.2 states Ron's advice twice: once in that section ("Ron's advice." paragraph) and once in its E.1 entry, and A.5.8 says "C.3.4 (entry in E.1.1 points there)" while E.2 points to the E.1.1 entry first. The two copies were compared by their "Ron's advice" lines (B.5.5, B.9, C.3.1 to C.3.7, C.3.10 and D.2.1 to D.2.10, D.2.12, each against its E.1 entry) and agree on the option advised; Expansion lines differ in wording and detail (for example PQ-402: E.1.1 gives $173 to $190 CAD per CSB1 from D-384, A.5.7 $164 to $190 CAD). Making one copy a pointer is a structural change, not made here; G10 should read "partly closed".
2. **G13 also touches A.5.7.** The A.5.7 headroom row "Node ids on CAN" uses four straps (16 ids, J-6) and item 5 says "No added part", while D.2.5 reserves six straps (64 ids), E.1.3 five (32 ids) and this note's 3.2 item 9 "two Mega pins per node and the strap parts, not priced". Ron to settle the strap count, then align A.5.7 row and item 5, D.2.5 and E.1.3.
3. **D-581 and the PQ-120 provision.** D-581 settles PQ-120 on (b) and sends any (a) case back as a new card. The Expansion line's "keep a spare input for a second DCC-presence tap" (3.2 item 19) is now a provision for that possible card only; whether to keep it in the final draft is Ron's call. D-581 also adds its own D-569 note (each new district boundary placed against its heads), which the final draft should quote.
4. **Word counts after these edits.** Main body (front matter to the end of the glossary) 104,329 tokens; whole file 123,591 (was 103,770 and 123,032); executive summary 892 by an awk count between its heading and Contents (G12 unchanged). Section 5 above is as at assembly.
5. **G11 now covers D-574 and D-576 to D-581.** Further rows after D-581 were not looked for after 22:38 UTC.
6. **Other mentions still at the stamp state**, by the front matter's own rule: A.2.7, A.5.8 and C.4.8 for Q-192, Q-194, Q-196 and Q-197; the A.4.6 open-card sentence and the E "Source and date" open-card list (both as at handoff/ron.md:129). Not changed.

## Critic: appendices

Check of the appendices and the List of figures in kitt-stakeholder-report-draft2.md, 22:41 UTC (15:41 Vancouver, UTC-7) 2026-12-22, coordination branch at 1182b54. Every table row was compared by script, cell by cell, against its source; the spot-check minimum of 25 rows is therefore exceeded (306 appendix rows plus the 123 audit link rows). No git command that changes anything was run.

### Row counts

| Appendix | Source | Source rows | Draft 2 rows | Result |
|---|---|---|---|---|
| 1. Component register | A.4.3 in rev2/out/A.md:327-477 | 102 (SA-01 to SA-102, contiguous, 8 group tables) | 102 | Every row identical; order identical. Against rev2/parts/A.md:323-473 (also 102 rows): 70 identical, 32 differ only by text added in the revision (30 "Expansion" lines for D-569, the D-566 note on SA-11, the #93 merge state on SA-84); no text of parts/A.md was removed |
| 2. Links and power paths | D.3.4 in rev2/out/D.md:516-715 | 140 (L-1 to L-123, plus 17 rows from later steps: J-6, J-14 to J-16, J-20, J-21, BC-301 to BC-303, BC-308, P5-410, P5-420, two step 4 bus table rows, HW-3, HW-6, HW-7) | 140 | Every row identical. The 123 L-rows were also checked against system-review.md:1429-1557: 95 exact under the stated layout (name and ends joined, verdict, change, reason added for not possible and UNVERIFIED), 28 differ only in form (14 "unverified" shown as UNVERIFIED, 12 empty change cells shown as "none", L-112 reason without a change) or by a marked note (L-17: D-544; L-56: D-567 JQ-4 (a), both checked against decisions.md:341 and :364). Verdict counts 22 possible, 71 with a stated change (65 plus 6 corrected), 16 not possible, 14 UNVERIFIED agree with D.3.3. All 7 group headers' line ranges agree with system-review.md |
| 3. Code excerpts | B.7 in rev2/out/B.md:404-544 | 8 excerpts | 8 | Text identical. Each excerpt also compared with `main` at 01e24ed (git show, read only): 8 of 8 match the cited lines. Excerpt 5 joins lap_scheduler.py:677-678 and :684-693 with one blank line and no omission mark; the heading cites both ranges, so it was left |
| 4. Physical audit parts | system-review.md:1322-1420 | 64 (P-1 to P-64) | 64 | All present, order unchanged. 42 rows exact under the stated column merge (Logic level inside Data ports, Notes as Verdict or status, source line added); 22 rows differ only by an end-of-row "After the audit" addition with its D-number (P-1, P-7 to P-11, P-15, P-21, P-25, P-27, P-32, P-33, P-41, P-43 to P-46, P-49 to P-51, P-55, P-63), each read against decisions.md D-410, D-530, D-534, D-535, D-539 to D-545, D-547, D-551, D-553, D-566, D-574. Appendix 4 is also identical to rev2/out/appendix-4-parts.md. The claim that the 64 rows in review/physical-audit-2026-12-22.md are identical to system-review.md was confirmed |

### Figures

1. fig/cited/ holds the 14 cited figures. 13 are byte-identical to their files under review/ in this checkout; main-track-plan.svg is byte-identical to kitt/layouts/oval-4x8/track-plan.svg on `main` and at 01e24ed.
2. fig/ holds the 13 drawn figures (A1 to A3, B1 to B3, C1 to C3, D1 to D3, E1). All 27 SVG files parse as XML. Every fig/ path cited in draft 2 exists; each drawn figure is embedded once.
3. Every body citation of the 6 OUT OF DATE figures has the "(OUT OF DATE in part, see List of figures)" note, and every citation of fig9-phase1.svg says it draws case (a) only, except in Appendix 4 (fixed, item 3 below).

### Fixes made in draft 2

1. List of figures, fig8-combined.svg note: "(01:00 Vancouver 2026-12-22, 08:00 UTC)" changed to "(08:00 UTC (01:00 Vancouver, UTC-7) 2026-12-22)" (time format rule; commit 80e0af8 time read with git show).
2. List of figures, isolation-domains.svg note: "(audit a3055cc, 23:21 Vancouver 2026-12-21, 06:21 UTC 2026-12-22)" changed to "(audit a3055cc, 06:21 UTC 2026-12-22 (23:21 Vancouver 2026-12-21, UTC-7))" (commit time checked).
3. Appendix 4 introduction: the three OUT OF DATE audit diagrams (power-tree.svg, data-links.svg, mega-node-pinmap.svg) now have the "(OUT OF DATE in part, see List of figures)" note, as the List of figures says every citation has; mega-node-pinmap.svg is also named in row P-15, which is reproduced unchanged, so the intro note says so.
4. Appendix 1, SA-84: "22:13 UTC" and "22:09:18 UTC" now give Vancouver time: "22:13 UTC (15:13 Vancouver, UTC-7)", "22:09:18 UTC (15:09 Vancouver, UTC-7)".
5. C.4.2, Figure C3 image text: "Figure C3. KITT fail-safe layers" extended to the full title used in the List of figures and in the SVG title.

The same strings as fixes 1, 2, 4 and 5 remain in rev2/out/A.md, rev2/out/C.md, rev2/out/fig-cited-log.md, rev2/parts/C.md and sections/sec-C-final.md; only draft 2 was changed. A re-assembly from those files would undo the fixes.

Writing rules scan of the List of figures and Appendices 1 to 4 after the fixes: ASCII only in the whole file; no em-dash or en-dash; no form of the banned word; no emoji; no email address; no local path; every UTC time has its Vancouver time.

### Not fixed (for Ron)

1. **handoff/ron.md line numbers.** SA-84 cites handoff/ron.md:127 for the PR order and SA-83 :128 for the follow-up item. Those are the line numbers at e6ef6a0 (the basis named in rev2/out/A.md:7); in the current file the same lines are :128 and :129 (one line inserted since). 16 lines of draft 2 cite handoff/ron.md between lines 100 and 139; other critics' notes already use the current numbering (section 6 of this file, "handoff/ron.md:129"). Ron to choose one basis for the final draft.
2. **Appendices and the "Moved after the stamp" list.** Appendix 1 shows the stamp state for SA-19 (Q-187 JQ-2, answered (a) by D-579; JQ-1 and JQ-3, SA-18 and SA-20, stay open) and SA-84 (#250 head changes from 0425bd6 under D-578; #243 approved at 5253c24, D-576, not mentioned). The front matter list does not name Appendix 1 among the places with notes. Appendix 4 already includes D-574 (P-8, P-32, P-49), which the front matter lists as noted only in B.9, D.2, D.2.10, E.1.4, E.1.6 and E.2. The final draft should take these in (D-550) or the front matter should name the appendices.
3. **Figure caption style.** C1, C2 and C3 have a plain "Figure C1: fig/..." line after the image, not the italic caption with the full title used for A1 to B3, D1 to D3 and E1. E1's image text and SVG title ("Open decisions grouped by subsystem") are shorter than its List of figures title ("... for the stakeholders, grouped by subsystem (D-525, D-533)"). Not changed; wording only.
4. **Excerpt 5** (Appendix 3) has no omission mark between its two line ranges (lines 679 to 683, the _SOUTH_STRAIGHT constant and blank lines, are left out). The heading names both ranges. Adding "# ..." would change the B.7 text, so it was left for Ron.
