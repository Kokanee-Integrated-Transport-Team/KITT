# 810 Order Station: Hardware, Power and Logic: sources

Keys: `F x.y` fact sheet; `189:` = PR 189 head c06d8f4 (opened with git show), paths from the repo root.

## Power
| Fact | Source |
|---|---|
| 5 V USB-C supply or USB-C power outlet; model not named; 1 A or more against 2 A or more: not settled; NOT KNOWN | F 2.5 row 5 V supply; F 7 conflict 17; 189:hardware/bos1/housing/README.md:78 |
| +5 V and GND leads soldered at holes (1,9), (1,10); gauge and fuse not stated; load about 0.5 A | F 3.2 row "Perfboard 5 V rail" |
| 5 V rail: D2 1N5819 to the Zero 5V pin; D1 1N4001 to the ring; direct to PN532 VCC; Zero 3V3 not connected | F 3.2 rows PN532, LED ring, ESP32-S3-Zero; F 9.3 |
| LED current capped at 300 mA in firmware | F 3.2 row LED ring (main.py:34) |

## Perfboard and logic
| Fact | Source |
|---|---|
| Perfboard 40 x 38.9 mm, BUILT, TESTED (built and working; not tested with the Pi) | F 2.5 row Perfboard; 189:hardware/bos1/README.md:8, 10 |
| ESP32-S3-Zero in sockets (two 1 x 9 sockets), BUILT, TESTED (bench) | F 2.5 rows MCU, Perfboard |
| MicroPython main.py imports machine, neopixel, math, time; no network module | F 4.3 firmware facts (main.py:20-23) |
| R1 220 ohm built; 330 ohm in the first design | F 4.3 row LED data; F 7 conflict 18 |
| GP1 SCK, GP2 MISO, GP4 MOSI, GP5 SS; SPI 1 MHz; IRQ and RSTO not connected | F 4.3 row SPI |
| PN532 V3, 13.56 MHz, switches set to SPI; reads the tag ID only, ISO 14443A; BUILT, TESTED | F 2.5 rows Card reader, Tags; 189:hardware/bos1/README.md:19, 28-29 |
| Card and key fob from the kit, BOUGHT; type not confirmed | F 2.5 row Tags |
| LED ring 24 LEDs, 72 mm, GP6 through R1 to DIN; on the diffuser skirt behind the window; BUILT, TESTED | F 2.5 row LED ring; 189:hardware/bos1/README.md:20 |
| GP7 TX, GP8 RX, GND to the adapter; 3 wires, 3.3 V, 9600 8N1, 5 m or less | F 4.3 rows Station TX, RX, GND; 189:firmware/bos1/BOS1_PROTOCOL.md:3-9 |
| USB-to-serial adapter, 3.3 V logic, model not named: NOT KNOWN | F 2.5 row USB-to-serial adapter; F 8 item 22 |
| USB isolator Adafruit 2107, ordered: BOUGHT | F 2.5 row USB isolator (D-686, D-687) |
| Fixed name and identity check on the Pi | F 4.3 row Adapter to Pi (D-545) |
| Main computer: tap intake not written | F 1.4 row "Pi side of the BOS-1 link"; F 4.4 item 3 |
| Order queue on main accepts an order to a place not built, which waits | F 4.4 item 4 (link_order_places.py:16) |
| Beer train to the unloading place B: not built (ELEV-UNLOAD-01, exists = false) | F 4.4 item 4 (kitt/beer_places.toml:37-44) |

## Case rev 4
| Fact | Source |
|---|---|
| DESIGNED, not printed or test fitted | F 2.5 row Case rev 4; 189:hardware/bos1/housing/rev4/README.md:3 |
| Front plate, light shield and diffuser one print, white and blue | 189:hardware/bos1/housing/rev4/README.md:7 |
| Reader carrier dark; reader behind the window, antenna to the front | 189:hardware/bos1/housing/rev4/README.md:8, 19; F 2.5 row Card reader |
| 8 magnets 8 x 3, plate to box | F 2.5 row Case fixings (housing/README.md:54) |
| Back box holds the perfboard; 40 mm deep | 189:hardware/bos1/README.md:9 (rev2 for the 72 mm ring and 40 mm deep box); housing/README.md:59 (board to the box posts) |
| Single-gang low-voltage bracket, 2 x #6-32 | F 2.5 row Case fixings (housing/README.md:57, 61) |
| Face about 90 x 140 mm; two USB-C openings in the bottom wall | F 2.5 row Case rev 4; 189:hardware/bos1/housing/rev4/README.md:15 |
| Text TAP CARD FOR HAPPINESS | F 2.5 row Case rev 4 |
| Ring 72 mm drawn to the face scale | F 2.5 row LED ring |

## Board v1
| Fact | Source |
|---|---|
| 54 x 46, to replace the perfboard; DESIGNED; passes the design rule check; not ordered, built or tested | F 2.5 row Board v1 (pcb_v1/README.md:3, 9) |
| J3 PN532 6-pin (XH-6); J4 ring through 74AHCT1G125, 330 ohm, 10 k, 470 uF; J5 serial backup | F 2.5 row Board v1 |
| BZ1 12 mm buzzer on GP12 through Q1; no buzzer code yet | F 2.5 row Board v1; 189:hardware/bos1/README.md:44 |
| F1 0.75 A PTC on the 5 V rail | F 2.5 row Board v1; F 3.2 row Board v1 |
| JP1 USB: the Pi powers everything through the Zero, about 0.5 A; JP1 EXT: charger in J6 powers reader, ring, buzzer | F 3.2 row Board v1 |
| Conflict: isolator gives 5 V 100 mA isolated; host rule bars Pi USB 5 V; v1 as drawn does not suit it | F 7 conflict 22 |

## Legend and foot
| Fact | Source |
|---|---|
| ES6 at the order station required by the host, proposed by the coordinator with 2 NC, wiring not designed; station has no motor | F 2.5 row Station e-stop ES6 (D-509); F 8 item 26 |
| Board v1.1 approved as a design, designer moved to v1.2; neither file in PR 189 | F 7 conflict 23 |

## Revision after the Fable check (27 December)
| Fact | Source |
|---|---|
| "Main computer (Pi)" renamed "R.O.N.A.L.D. (on the Pi)", as on page 811 | host mark p12 (host-marks-219.md, System overview: "Main computer" struck, "R.O.N.A.L.D." written) |

## Host answers of 28 December (D-826)

Source for every line below: decisions.md D-826 (01:20 UTC 29 December, 18:20 Vancouver 28 December, UTC-7).

- Checked against D-826 items (1) to (4); no text on this page is settled by it (no "to be confirmed" triangle reading, no place C, D or E lettering, no 24 V machine supply text, no KITT name). No change; page not re-run.
