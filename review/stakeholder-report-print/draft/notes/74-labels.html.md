# Notes for 74-labels.html
DEC = KITT-coordination/decisions.md, ST = KITT-coordination/review/drafts/host-questions-2026-12-25/stations.md, CHK = check-test-table-stations.md in the same folder, TAGS = KITT/docs/equipment-tags.md.

| Fact on the page | Source |
|---|---|
| Printed plates with 15 mm letters plus embossed tape | D-724; 15 mm in CHK line 117 |
| Plates read from the floor, tape up close; neither suits wires, a label maker is for cables | ST section 6 |
| One name on the part, in the registry, drawings and KITT LINK | TAGS intro |
| Names T, B, HUT-, PSU-, ESTOP-, CBL- (three digits), COLD-01, BEER-01 | TAGS section 2 |
| RFID-B1-01, number has no order meaning | D-485 |
| ELEV-LOAD-01 (A), -02 (Creston); ELEV-UNLOAD-01 (B), -02 (D), -03 (C), -04 (Nelson) | D-719, D-739 (numbers are a proposal) |
| 16 blocks, 16 turnouts | D-739, D-741 |
| Same name for a new part in the same place; a name is never reused | TAGS section 1, D-448 |
| Labels in matt black and white only | ST section 6, "Rules to add" (proposal) |
| Block light colours | D-731, fig/block-lights.png |
| Map colours | out-2026-12-24/layout_map_figure.py line 29 |
| Red wire is both +5 V and one rail | fig/turnout-hut-wires.png |

Open or left out
- B1 to B16, T1 to T16 and HUT-01 are the tag rules applied to today's counts. No numbering of the full-size plan is recorded. In TAGS, HUT- means a block hut H1 to H6 on the test track; its use for one hut per turnout is our reading.
- fig/block-lights.png shows its example sign as "B1 NELSON LINE". Here B1 is on the Windermere Line (Phase 1). One of the two should change.
- TAGS says FRT-01 for freight; newer decisions say FREIGHT-01 (D-733). PASS- is not in TAGS. The page uses the newer names.
- The unloader has no tag class (ST section 2), and a signal has no short plate name. Not on the page.
- "A supply also says what it feeds" is our proposal, not in a record.
- Wire colours: red has two meanings, orange has three on the hut page. A colour rule should be decided.
- The drawing is not to scale.

## Draft 3
Language revised to STYLE.md. Changed or added in substance:
- Basis of the 15 mm letters: ratio 1:150 at about 2.12 m needs 14 mm: check-test-table-stations.md section (6). The 1:150 rule was read there only from a search summary (unverified).
- Reasons for keeping and retiring identifiers are plain consequences of the rules in equipment-tags.md section 1.
- "Identify conductors by label, not by colour" was "always read the label". A colour standard is still not decided.

### Draft 3, checker, 2026-12-25
- "Legible from the floor" is now "sized to be read from the floor", and the 1:150 ratio is called assumed: it was only read in a search summary.
- Block light white: "train planned" as in draft 2, not "route planned".
