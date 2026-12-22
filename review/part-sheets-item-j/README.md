# Item J part sheets in the proposed hardware-library format (D-527)

Written 2026-12-22 for the Cirkitt hardware library. Format: `coord:review/cirkitt-status-2026-12-22.md` section 4.3, with the base keys of the part files on main (`hardware/parts/*.toml` at origin/main 030fe21). Every datasheet below was read on 2026-12-22. Every rated or physical value is in exactly one of `verified`, `derived` or `observed`; facts not known are in `unverified` with what must be checked. No `observed` entries exist: no unit has been bought (D-215).

Skipped because a file already exists on main: none. `hardware/parts/` on main has no file for any of these parts (it has `optocoupler-6n137`, `max485`, `arduino-mega-2560` and 17 others).

## Files

| File | Part | Sources (key: document) | UNVERIFIED |
|---|---|---|---|
| `oki-78sr-5-1-5.toml` | Murata OKI-78SR-5/1.5-W36-C | MU: Murata MDC_OKI-78SR-W36.C07 (pim.murata.com, linked from DigiKey.ca); SR: C01 as recorded in system-review item J, named only, not a value source | 6 |
| `omron-g2r-1-e-dc5.toml` | Omron G2R-1-E DC5 | OM: Omron G2R catalogue K13-E1-11A (RS Components copy of an older catalogue) | 4 |
| `omron-g2r-2-dc5.toml` | Omron G2R-2 DC5 | OM: as above | 3 |
| `ti-iso1042-dw.toml` | TI ISO1042BDWR (SOIC-16 DW, basic isolation, BOM line 4) | TI: SLLSF09F revised August 2026; MC: MCP2515 DS20001801K for one level note | 3 |
| `recom-r1sx-0505.toml` | RECOM R1SX-0505-R | RE: R1SX datasheet REV 7/2023 | 6 |
| `mcp2515-i-p.toml` | Microchip MCP2515-I/P with 8 MHz crystal and 22 pF (BOM line 26) | MC: DS20001801K; BOM: node BOM line 26 (selection record, for the crystal frequency only) | 4 |
| `elechouse-pn532-v3.toml` | Elechouse PN532 NFC RFID Module V3 | EH: Elechouse user guide V3 rev. B (2013); NX: NXP PN532/C1 Rev. 3.6, doc 115436 | 15 |
| `toshiba-tbd62083apg.toml` | Toshiba TBD62083APG | TO: TBD62083A/TBD62084A datasheet 2026-05-13 | 3 |
| `vishay-tssp4038.toml` | Vishay TSSP4038 | VI: TSSP40.. doc 82458 Rev. 2.4, 23-May-2025 | 4 |
| `meanwell-gst40a12-p1j.toml` | MEAN WELL GST40A12-P1J | MW: GST40A-SPEC 2026-04-03 | 7 |
| `meanwell-gst60a12-p1j.toml` | MEAN WELL GST60A12-P1J (candidate, item J J-10) | MW: GST60A-SPEC 2026-04-03 | 6 |
| `ds3231-rtc-module.toml` | DS3231 RTC module for D-555 (candidate; module UNVERIFIED, chip facts given) | DS: Maxim 19-5170 Rev 10, university copy of the maker's PDF | 10 |

Total UNVERIFIED entries: 71. The count is the number of keys in all `unverified` tables of a file; `?` notes on pins (the four PN532 header pins) are not counted.

## How the files were checked

- Every file parses with Python `tomllib`.
- Every file loads through `cirkitt_model.load_parts` taken from origin/main (with `cirkitt_wire.py` and `link_system.py` from main), run against this folder.
- The rules of main's `tests/unit/test_hardware_parts.py` that apply to any part pass: each source has a URL and a revision or date, a licence is stated, connector pin lists agree with the pins and positions, and no bridge joins two `power_out` pins.
- Re-run after the review fixes of 2026-12-22: all of the above pass again.
- A provenance check: every `verified` locator starts with a key defined in `sources`; every value field of a record is in exactly one of `verified`, `derived`, `observed`; no `unverified` field has a value; no em-dash or en-dash; no banned word.

## Points for the record

1. **MCP2515 identity.** BOM line 26 and order list line 26 name the bare MCP2515-I/P (PDIP-18) with an Abracon ABL-8.000MHZ-B2 crystal and two 22 pF capacitors. No MCP2515 module is on either list, so the sheet is the chip. Microchip Table 8-2 lists 22 pF for an 8 MHz crystal as design guidance; these are the values of C1 and C2 (field `c1_c2_pf`), not a crystal load capacitance: in series they give about 11 pF plus stray, the figure to compare with the crystal CL. The Abracon datasheet was not read (CL and drive level UNVERIFIED).
2. **OKI revision.** Murata's current datasheet is C07. The system review cites C01 for "Start-Up Voltage NA" and "Undervoltage Shutdown NA" (J-2); C07 prints neither row, but C07 p.19 refers to an "undervoltage shutdown voltage" and p.7 lists a shut-down mode input current of 1 mA. C07 therefore implies a shutdown exists, with no threshold printed. Recorded as a conflict; the sheet keeps "no lockout" as the conservative reading for J-2 until Murata gives the threshold. C07 also has no text on pre-biased start-up (J-37 cites it).
3. **MCP2515 revision.** The system review cites DS20001801J; Microchip's site serves K. The values used here are from K.
4. **G2R coil wording and source.** The RS copy of the Omron catalogue prints "70% min." and "15% min." for must-operate and must-release in the standard DC coil table, where the other tables print "max.". Recorded as a conflict on both relay sheets. OM is an RS copy of an older Omron catalogue (K13-E1-11A): re-read the current G2R datasheet from omron.com before these facts go to main; the NC-contact listing (J-38) and the coil wording may differ there.
5. **G2R pin functions** were read from the terminal arrangement figures (G2R-1-E p.12, G2R-2 p.14): coil 1-8, common 3 and 6, normally closed 2 and 7, normally open 4 and 5. A second reader should re-read the figures before wiring.
6. **GST approvals.** Both MEAN WELL specifications list UL62368-1 and CSA C22.2 No.62368-1 (BOM note 5 asked for a Canadian listing). The mark on a unit bought is still to be read (D-327).
7. **GST40A12 has no over-temperature protection row**; the GST60A12 has one.
8. **R1SX quiescent figure.** The table gives 40 mA maximum (200 mW at 5 V); the description says under 150 mW. The 40 mA figure is kept.
9. **PN532 board.** The on-board level shifter and the 5 V TTL level on I2C and UART are stated by Elechouse (EH p.2 feature 5); the HSU level is 5.0 V on that basis, with a conflict against the EH p.3 "3.3V~24V TTL". The Elechouse schematic was not read, so the shifter part, its pull-ups and open-drain stage, the VCC path, PVDD source, SPI series resistor placement and RSTPDN pads stay UNVERIFIED. EH p.3 also says the SPI may connect directly to a 5 V Arduino; item J J-14 finds the opposite from the NXP limits, and the sheet records the conflict and keeps the conservative reading.
10. **TSSP4038 datasheet URL.** `vishay.com/docs/82458/tssp4038.pdf` returns 404; the series sheet is `vishay.com/docs/82458/tssp40.pdf`.
11. **DS3231 source host.** analog.com did not answer on 2026-12-22. Document 19-5170 Rev 10 was read from a University of Illinois copy of the maker's PDF. Re-read from analog.com before these facts go to main.
12. **PN532 HOST4 order is not a physical fact.** The `pins` list of connector HOST4 (GND, VCC, SDA_TX, SCL_RX) is the order item J cites from the unread schematic; EH p.5 lists VCC before GND and no pad order is printed. The four pins have no `position`; the list is kept only so main's connector test can tie the pins to HOST4. Read the silkscreen before wiring.
13. **DS3231 on the 5 V bus.** DS p.2 limits SDA and SCL VIH to VCC + 0.3 V; DS p.9 allows pull-ups to 5.5 V regardless of VCC. Recorded as a conflict; the rule on the sheet is to run the module VCC at 5 V on the Mega bus (VIH max 5.3 V), or level-shift. `tolerant_5v` holds only with VCC 5 V. The module chip grade is not known, so no variant is default: DS3231SN (-40 to +85 C), DS3231S (0 to +70 C) and DS3231M or unmarked chips (CANNOT CHECK until the marking is read) are listed.
14. **Supplies.** GST V_NEG is typed `passive`, matching `psu-dc.toml` on main, so two supplies with joined 0 V do not put two `power_out` pins on one net. The GST sheets no longer have `[ratings] v_in`, which is DC volts on every other part; the 90 to 264 VAC range is in `[[power_inputs]] AC`. The OKI-78SR and R1SX-0505 now have `[[drives]]` (5.0 V) so main's solver treats them as sources; the R1SX output is unregulated (RE p.2 envelope).
15. **Logic keys.** ISO1042, MCP2515 and DS3231 `[logic]` now give the section 4.3 numeric keys (`level_v`, `vih_min`, `vil_max`, and `voh_min`, `vin_abs_max` where they apply) as DERIVED values at the node supply of 5.0 V. The ratio keys are kept, and the supply rail name moved to `level_ref`.
16. **Pin current convention.** `i_max_a` is the operating or specified current, as on main (Mega I/O 0.02 A). The absolute maximum moved to `i_abs_max_a`: TBD62083APG O8 0.4 A operating (TO p.4, one circuit on), 0.5 A absolute; ISO1042 RXD 4 mA test current (TI p.9), 15 mA absolute; TSSP4038 OUT 0.5 mA test current (VI p.3), 5 mA absolute.
17. **G2R release time and characteristics.** The 20 ms "with built-in diode" release time (OM p.6) applies to the -SD and -SND plug-in models only, so it was removed from both PCB relay sheets. Release time with the node's external flyback diode is UNVERIFIED and must be measured before the J-38 wait is fixed. The OM p.6 table is headed "Standard Relays"; on the G2R-1-E sheet its values (contact resistance, operate and release time, life, ambient range, coil-contact dielectric strength) are DERIVED by inference, since OM has no high-capacity characteristics table.

## Corrections to raise on item J

- **J-11 and J-13 (OKI current limit).** Item J uses the 3.5 A typical current limit. MU p.8 gives 2.50 min, 3.50 typ, 5.00 max A. The soft-fault band is 2.5 to 5.0 A per rail, and at 5.0 A out the input is about 2.3 A at 12 V (DERIVED, 90 % efficiency), above the 2 A node fuse, so that fuse may or may not open. Size the per-rail fuse or PTC (J-13 action) against 5.0 A.
- **J-44 (TBD62083APG threshold).** TO p.4 (VIN(ON) 2.5 V min, operating range) and TO p.5 (VIN(ON) 2.5 V max at IOUT 100 mA) agree that 2.5 V turns the output on.
- **J-38 (relay switching wait).** The 25 ms wait rests on a release time that OM does not give for a relay with an external flyback diode; measure it first.
- **J-14 and J-15 (PN532).** The maker states the shifter and 5 V UART level (EH p.2); only the shifter part and stage need the schematic. The maker's direct 5 V SPI claim (EH p.3) conflicts with J-14; J-14's conservative reading is kept.

## Not done

- No price was read for any part (none was asked). BOM prices quoted in notes are the BOM's, read 2026-12-20 or 2026-12-21.
- Package lead pitches: read for the ISO1042 DW (1.27 mm, TI p.33), the TSSP4038 (2.54 mm nom., VI p.5) and the G2R hole grids (OM p.12 and p.14). The MCP2515 PDIP-18 pitch was not read from the MC package drawing and stays UNVERIFIED; the TBD62083APG pitch is DERIVED from its package code.
- Derating curves (OKI, GST40A, GST60A, R1SX) were not read as numbers.
