# Sources, page 409 Turnout: Conflicts and Not Known

Fact sheet: rev100/facts/B-turnouts.md and B-turnouts.corrections.md (row ids). FIN = coordination finances.md.

| Fact on the page | Source |
|---|---|
| PASS state: PR 280 latch PASS vs D-709 "no separate PASS state"; decision stands, PR text not changed | TC-01 |
| Latch ids: PR 280 200 to 219 vs TOS 211 to 224, 215 to 218; neither decided | TC-02 |
| Lined expiry: PR 280 per-turnout task 1.0 s vs TOS guard loop 500 ms; neither decided | TC-03 |
| Lost proof: PR 280 only that train vs TOS full stop, all off; owner question open | TC-04 |
| Accessory addresses: board 200 + hut vs linear 101 to 104; neither decided | TC-05 |
| Copies per packet: TOS 3 vs PR 263 4 (DCC-EX on the CSB1's ESP32); not in section 7 | Corrections file, third item (PR 263 docs/cror-signals.md:1031-1032; TOS:764) |
| Frog relay rating: TIL G5V-1 1 A too small vs TOS G2R-1-E 16 A; open | TC-23 |
| Relay mounting: P2RF screw sockets vs D-735 do not fit | TC-12 |
| Node board: 100 x 160 mm vs FHC not possible in the hut | TC-13 |
| IR plug: 6 pins vs 8 conductors needed; drawing not revised | TC-16 |
| Mega pins: TOS 54; OBN 53 (56); LHD and HUT hut2 58; not settled | TC-18 |
| DCC tap parts: D-440 and DCCF 1 kohm 1 W vs TOS 2 x 510 ohm 0.5 W + fuse; TOS for the oval, full size open | TC-19 |
| 12 V feed full size: TOS 18 AWG to 3 m vs D-746 proposal 18 AWG to 17 m, 16 AWG to 27 m; not decided | TC-26; TH-63 |
| Lamp driver: PCA9685 (D-320, TIL) vs TBD62083APG (D-408); KQ-1 open | TC-25 |
| IR wire broken: TOS reads FOULED vs FHC may float low | TL-11; TF-34 |
| 1 AD002 datasheet, stall, running current, twitch | TN-01 |
| 2 Servo travel time; waits around D8; blade rest after abort | TN-02; TN-05 |
| 3 Microswitch maker and force; spring force; tie-bar throw; blade held at both ends | TN-03; TN-04 |
| 4 Turnout length 258 or 259 mm (Peco pages, 0.22 m guessed); beam positions; blind spot | TN-06 |
| 5 Brackets, link, hut drawings; hut place against the tie bar | TN-07; TN-16 |
| 6 Peco model under each oval turnout; frog polarity | TN-08; TN-09 |
| 7 Coil MOSFET, resettable fuses, reverse diode, plug part numbers, tap fuse | TN-12 |
| 8 Timer R and C; TL7705A capacitors; pull-ups on D34 to D36 | TN-13; TN-14 |
| 9 Hut fit 44 mm; plug grip 10 mm slot | TN-15 |
| 10 Direction bit; NmraDcc with two DCC streams and three serial ports in a 5 ms loop | TN-17; TN-18 |
| 11 Final latch ids and addresses | TN-19 |
| 12 Huts for roughed-in turnouts | TN-22 |
| 13 Node ids: 4 straps give 15, about 20 needed; fifth strap on A13 proposed | TN-23; corrections file, fourth item (DEC D-746) |
| 14 Full-size 12 V supplies, place, wire size | TN-24 |
| 15 Triangle and wye polarity-swap section and frog feeds | TN-26 |
| 16 Street lamp type, supply, fuse, pins, plug | TN-28 |
| 17 "Servo controller" in the expense list, model not named | TN-29; FIN section 4 ("8 servos, 16 microswitches, tags, servo controller, wire $244.24 CAD") |
| 18 "Infrared beam sensors" in the expense list, $55.17 CAD, model not recorded | FIN section 4 ("Infrared beam sensors $55.17 CAD"); not in the fact sheet; primary source opened for this page. Whether they are TSSP4038 / TSAL6200: not known (host) |
| 19 Node program not written | TN-31 |
| Roles: "hut designer" as written in the fact sheet section 8 | TN-01 to TN-31 |
