# 310 Control Hardware and Communications: sources

Fact sheet = rev100/facts/H-control-safety-software.md; corrections file.

| Fact on the page | Source |
|---|---|
| R.O.N.A.L.D. expansion; central control system = the Pi, hut 0 and the control network they run; KITT is the whole railway | fact sheet line 5 (D-767, D-690); STYLE.md rule 2 |
| Pi to command station by USB serial, commands and replies | fact sheet 4.1 L1 |
| Rev H and BOS-1 by USB serial adapters with heartbeat | fact sheet 4.1 L4, L5 |
| Turnout and zone nodes report on CAN; the Pi only listens | fact sheet 4.1 L3 (D-400) |
| Station bus RS-485 proposed | fact sheet 4.1 L6 |
| Stops wired to relays at the supplies; no stop path through the Pi | fact sheet 4.3 rule (D-509); ESD 3.1 (supply outputs, proposed) |
| Every link USB; Rev H isolates at J5 (ISO7742DWR); other layout links through a USB isolator | fact sheet 4.1 (D-267), L4 (J5 isolated UART), L1-L3, L5 (isolators) |
| Pi 5 16 GB replacement; lost in the 120 V fault of 15 December; approved; order not recorded | fact sheet 2.1 (D-206; D-401; FIN F-2) |
| Pi supply 27 W approved unless old supply passes H6; replace regardless is an open question | fact sheet 2.1 (D-401; Q-131) |
| M.2 HAT+ approved, order not recorded; NVMe 512 GB in hand, reused after H6 | fact sheet 2.1 |
| Screen EDID "AVC VTF-6510", in hand; position not decided | fact sheet 2.1 (HWR:34; D-543) |
| Keyboard wired with touchpad proposed; wired or not waits for the report | fact sheet 2.1 (D-544 (4); PQ-118) |
| Hut 0 Mega 2560 pin test 16 December 67 of 68 | fact sheet 2.2 |
| 4 USB isolators Adafruit 2107, ordered 23 December, not fitted | fact sheet 2.4 (D-686; FIN F-12); SAFETY.md:62 |
| SH-C30G listen only, decided, not ordered | fact sheet 2.4 (D-400 (3)) |
| USB-to-serial adapters FTDI or CP2102N class with serial number, model not chosen | fact sheet 2.4 (D-545 (1)) |
| EX-CSB1 x2 with 15 V 5 A supplies; delivery estimated 2027-01-04 to 2027-01-12 | fact sheet 2.8 (FIN F-1; D-687) |
| Control enclosure: test-table printed concept; full-size position not decided | fact sheet 2.5 (ENC:1-8; D-543, D-746) |
| USB only, nothing on the 40-pin header | SAFETY.md "USB only (D-267)"; fact sheet 4.1 heading |
| Every Arduino own supply, USB data only; no common ground point | fact sheet 3 rule set (D-242; INS:160-165) |
| Booster: no USB link to any computer; RailSync from command station | fact sheet 2.8 (INS:162-163); 9.1 |
| Fixed device names keyed on serial number or labelled port; identity checked before first write; udev rules not written | fact sheet 2.4 (D-545 (1); deploy/udev/99-kitt-devices.rules:10-18) |
| Radios off on every layout board, checked at commissioning | fact sheet 2.8 (D-553 (1)) |
| Wi-Fi client only; no SSH; firewall blocks incoming; no screen sharing; outbound git fetch, NTP, assistant sessions | fact sheet 2.9 (D-544 (1)-(3); D-553 (3)) |
| No web ordering; orders from KITT LINK in person or BOS-1 | fact sheet 2.9 (D-501 (1)) |
| Power ban conditions; none met | origin/main docs/SAFETY.md:50-63; corrections MISSING |

## Revision of 27 December (host marks)

| Change | Source |
|---|---|
| Replacement Pi: ordered (host statement), status BOUGHT | host decision of 27 December |
| Control enclosure row: Columbia Brewery, proposed on top of the fridge; model drawn for the test table | host mark sample page 120; FE README |
| Ordering: KITT LINK in person or the order station; web or mobile ordering to be explored later (replaces "No web ordering") | host marks sample pages 10, 13, 14; D-501 (1) |

## Fable check of 27 December

| Change | Source |
|---|---|
| "Fixed device names keyed on serial number or labelled port" (the two EX-CSB1 share one USB id; the command station name is keyed on the socket) | decisions.md D-545 (1); fact sheet H 2.4, 4.1 L1 |
| Row split: "M.2 HAT+ / approved; order not known: host / NOT KNOWN" and "NVMe 512 GB / in hand; reused after its check / BOUGHT". The host's "ORDERED" of 27 December names the replacement main computer and command station, not the HAT | finances.md F-2 ("Approved; order not recorded"); decisions.md D-401, D-825 (7) |
