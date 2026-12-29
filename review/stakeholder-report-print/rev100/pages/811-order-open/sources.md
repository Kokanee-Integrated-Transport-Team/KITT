# 811 Order Station: Card Tap to Train, Not Known: sources

Keys: `F x.y` fact sheet; `P:` = PR 189 head c06d8f4 firmware/bos1/BOS1_PROTOCOL.md (opened with git show).

## Message drawing
| Fact | Source |
|---|---|
| Order station BUILT, TESTED (bench, not with the Pi) | F 1.4 row BOS-1 perfboard |
| Main computer program NOT KNOWN (not written) | F 1.4 row Pi side; F 4.4 item 3 |
| UID read at 13.56 MHz | F 2.5 rows Card reader, Tags |
| Ring blue spin on a new card | F 5.2 row READING |
| TAP 12 04A1B2C3D4E5F6 (protocol example) | P: "One order" example (lines after 44) |
| Answer due within 4 s | F 4.3 firmware facts (P:42; main.py:46) |
| OK, QUEUED or NO; green fill and chase, amber spin, two red flashes | F 4.3 message table; F 5.2 |
| Start of the next leg by the Pi: not written | F 4.4 items 3 and 6 |
| Can at B, unloader clear, to the Pi: not defined | F 8 item 5; F 4.2 row Unloader clear switch |
| DONE 12: blue breathing; green chase ends by itself after 2 min | F 4.3 message table; F 6.2 row DONE never arrives (120 s) |
| HB once a second, both ways; no line for 3.5 s: OFFLINE, taps ignored | F 4.3 message table (station HB once a second; Pi HB); P:13 |
| TAKEN typed at the Pi closes the order | F 4.4 item 7 (D-744) |

## Bullets
| Fact | Source |
|---|---|
| Reader and ring work on the perfboard (bench), not tested with the Pi | 189:hardware/bos1/README.md:8 |
| No program on the main computer reads a tap | F 1.4 row Pi side (search of services/ on main) |
| Ordering KITT LINK in person or order station only, for now | F 4.4 item 1 (D-501) |
| An order for a place not built is accepted and held | F 4.4 item 4 (link_order_places.py:16) |

## Ring states table
| All rows | F 5.2 (main.py:205-209, 224, 359-378, 398) |

## Failure cases
| Row | Source |
|---|---|
| Pi silent 3.5 s | F 6.2 |
| No answer to a TAP in 4 s | F 6.2 |
| DONE never arrives: 120 s | F 6.2 |
| Station restarts: HELLO sent; ids start again at 1; repeats not handled | F 4.3 message table (HELLO after every restart); F 4.3 firmware facts (taps = 0); F 6.2 not-covered list |
| Junk on the serial line: over 200 bytes cleared; unreadable line skipped | F 6.2 |
| Tag cloned or held by another: no guard; card list and limits are Pi placeholders | F 6.2 not-covered list; F 4.4 item 3 |

## Not known
| Row | Source |
|---|---|
| Pi program, card list, limits: coordinator | F 8 item 21 |
| Adapter model: lift designer (designs the order station) | F 8 item 22 (BOS designer; the host gave the order station to the lift designer, host-preferences.md "Respect scopes") |
| 5 V supply model, rating, fusing: lift designer | F 8 item 23 |
| Tag type and read range: lift designer | F 8 item 27 |
| Board v1 sockets mirrored (coordinator finding, not re-checked): lift designer | F 8 item 29 |
| Place at B, cable route, 5 m limit: host | F 8 item 24 |
| Station bus instead of USB: coordinator | F 8 item 25 |
| ES6 wiring: coordinator | F 8 item 26 |
| Wi-Fi radio off at commissioning: coordinator | F 8 item 28 |
| Board v1 power behind the isolator: lift designer | F 7 conflict 22 |

## Foot
| Fact | Source |
|---|---|
| Order 12 and tag ID are the protocol example | P: "One order" block |

## Revision of 27 December (host marks on sample pages 73 and 166)
| Fact | Source |
|---|---|
| Title now "Order Station: Card Tap to Train" (as in order.py) | order.py |
| Ring states drawn as 24-LED rings; colours and patterns per state, entry and exit | F 5.2 (all rows); F 2.5 row LED ring (24 LEDs); F 3.2 row LED ring (300 mA cap) |
| QUEUED, asked: circling green; "requested by the host, 27 December; not yet changed by the lift designer" | host mark p73 "TELL RILEY TO CHANGE THIS TO CIRCLING GREEN" (host-marks-219.md, Equipment); firmware unchanged: F 5.2 row QUEUED (amber spin) |
| Accepted and queued both green after the change; how they differ is for the designer | consequence of the mark and F 5.2 row ACCEPTED; not designed |
| Lane name "R.O.N.A.L.D. on the Pi" | host decision of 27 December (main computer software named R.O.N.A.L.D.); host mark p12 |
| Web or mobile ordering explored later | host marks p10, p13, p14 (host-marks-219.md) |
| Order cancelled: still delivered, no return to the fridge; CANCEL line use not designed | host mark p10 "NO RETURN A CANCELLED BEER AFTER BEING ORDERED IS STILL DELIVERED"; F 4.3 message table row CANCEL |
| B shown as not built; order held | F 4.4 item 4 (places file `exists = false`; link_order_places.py:16) |
| Removed: ring table (replaced by the drawing); row "junk on the serial line" (still in F 6.2) | |

## Revision after the Fable check (27 December)
| Fact | Source |
|---|---|
| Message drawing: the four notes ("green fill and chase ...", "ring: blue breathing", "no line from the Pi for 3.5 s ...", "TAKEN typed at the Pi ...") set on a white ground, so the lifelines no longer run through them | layout only; text unchanged |

## Host answers of 28 December (D-826)

Source for every line below: decisions.md D-826 (01:20 UTC 29 December, 18:20 Vancouver 28 December, UTC-7).

- Checked against D-826 items (1) to (4); no text on this page is settled by it (no "to be confirmed" triangle reading, no place C, D or E lettering, no 24 V machine supply text, no KITT name). No change; page not re-run.
