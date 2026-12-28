# Sources, page 410 Turnout and Frog Polarity

New page for the host's mark on sample page 125: "ADD A DIAGRAM THAT DSHOWS THE POLARITY OF THE ROG AND TUNROUT AND HOW IT WORKS".
Fact sheet: rev100/facts/B-turnouts.md (row ids). TOS = review/drafts/test-oval-2026-12-24/test-oval-system.md (draft, marked do not build). INST = main:docs/om/installation.md.

| Fact on the page | Source |
|---|---|
| Red (inner) and black (outer) stock rails; K-RT NC from the red rail, NO from the black; K-RT COM to K-FE NO; K-FE COM to the frog | TOS:505 (section 6.4 table, "Frog" row); TH-25; TP-15 |
| Frog polarity rule: points closed, frog at the potential of the red (inner) rail; metered on each turnout before the relay is connected | TOS 6.4, paragraph "Frog polarity rule" (after the board layout rule); TN-09 |
| Normal = closed = main; reverse = thrown = siding | TL-41 (PR121:120-123) |
| Wire B is 1 at reverse; K-RT coil fed from X, gate on wire B; K-FE coil fed from X, gate D8 | TL-15, TL-16, TP-16, TP-17; TOS 6.4 |
| X = 0 in travel; no coil current; K-FE open with D8 low in move steps 3 to 10 | TL-16; TS-03, TS-11 |
| Frog dead during the move, K-RT changes over with the frog dead | TS-03 to TS-11; page 406 (same draft, section 6.4 and 7.3) |
| Frog isolated, closure rails bonded | TH-03 (DEC D-567 L364, JQ-7) |
| 2 closure rail bonds per turnout, 24 AWG flexible (8 for the oval) | TOS:156 (item 12) |
| After the change the frog reads open to both stock rails, blades either way | TOS:919 (step 4) |
| Factory blade-to-frog link cut so the frog is fed only through the relays; check Peco instructions for the model fitted | INST (Frog and Frog feed bullets, read on origin/main 27 December) |
| A train entering from the leg it is not set for shorts the track | TF-24 (INST:124) |
| Gaps: both rails just past each frog on the straight side, 8 locations, 16 insulated joiners on the oval | TOS:83, TOS:155 (item 11) |
| Siding frog rail also needs a joiner, else K-RT joins red to black | Derived from the circuit above (K-RT switches the frog between the two rail polarities, so no frog rail may touch a rail of fixed polarity); not stated in a source; flagged on the page as "not listed in the draft, to be checked against the Peco instructions" |
| Each blade and closure rail at the polarity of its own stock rail | Derived: a closed blade touches its stock rail, and the bonds join the closure rails to the stock rails (TH-03, TOS step 4); bond end points not written in a source |
| Frog relay contacts must take a 5 A short until the command station trips; acceptance open | TH-26 (DEC D-395 L192; D-541 L338 item 7); TN-10 |
| Status DESIGNED (decided, not done) for the modification | TH-03 |
| Triangle and wye turnouts need a polarity-swap section, not designed | TH-68 (DEC D-734 L531; D-703 L500); TN-26 |
| Nothing modified on the test oval yet | Fact sheet overall status (D-730, D-732) |

Drawing: schematic plan of a right-hand turnout (straight closed route), not to scale. The rule "drawn for a turnout whose closed route is straight" is stated on the page; which stock rail is red at each oval turnout is not known (TN-09).
