# Powering the central control enclosure: options and safety

Design note, 2026-12-12. Owner's question (via Mom): "is there a better way than a power bar? safety considerations?"
Research and a recommendation only. Nothing has been bought or wired. **Claude never does mains work**, and the
mains side is for the owner or a qualified person under provincial rules (section 5).

## 1. What needs power

| Load | Supply today or planned | Notes |
|---|---|---|
| EX-CSB1 track (A main, B prog) | 12 V, 4 A or more | DCC-EX: 12–25 V, "4A or more" suggested, 14–16 V for N/HO/OO [D1]. Track voltage follows the supply voltage [D2] |
| Raspberry Pi 5 | 5.1 V 5 A USB-C | The official 27 W supply is recommended. 5 A raises the USB budget from 600 mA to 1.6 A [R1] |
| Enclosure Mega (lights) | own supply (owner decision) | USB for data only (memory arduino-own-power) |
| LED drivers + servos | 5 V, own supply | EPICAC asks for about 0.5 A, plus the servos |
| Fans | 12 V, 0.56–0.76 A | Cooling tower 0.36 A plus two 80 mm PC fans |
| Hut links (next step) | 12 V, six home-run pairs | Test Table Wiring's P-12V |
| USB hubs | own adaptors if powered | models not known yet |

## 2. Options compared

| | 1. Power bar + plug-in adaptors (today) | 2. Fused IEC inlet + DIN-rail PSUs | 3. One multi-output PSU + fused LV distribution | 4. **Certified power bar + certified desktop/plug-in supplies + fused LV distribution** (recommended) |
|---|---|---|---|---|
| Mains side | Certified bar, certified adaptors. No custom mains wiring | **Custom mains wiring**: an inlet module (Schurter DD11: C14 + 2-pole switch + 5×20 fuse, 10 A/250 V, cURus, V-0 housing) [S1] wired to PSU screw terminals | Custom mains wiring to the PSU's terminals (open-frame or enclosed) | Certified bar and supplies only. No custom mains wiring |
| Certified as a whole? | Yes, each product | **No**: a home-built mains assembly is not a certified product. Ontario requires approval before a product is "used, sold, displayed or advertised" [C2]; BC requires a certification mark or label [C3] | No, same issue | Yes, each product |
| Low-voltage branches | Each adaptor protects itself only | DIN fuse terminals (WAGO 2002-1611, 5×20, 6.3 A, 6.2 mm wide) [F1] | Per-rail fuses or PTCs (Bourns MF-R, e.g. MF-R250: hold 2.5 A, derates with heat) [F2] | Same as 2 on the DC side: a fuse or PTC on every branch |
| Example supplies | Whatever is plugged in now | Mean Well HDR-60-12 (4.5 A, 52.5×90×54.5 mm), HDR-100-15 (6.13 A, 70×90×54.5), HDR-30-5 (3 A, 35×90×54.5); cULus/UL 62368-1 [M1–M3] | Mean Well RID-65A: 5 V 6 A + 12 V 3 A, 66 W total, 129×98×38 mm [M4] | Certified desktop bricks with a C14 inlet, or wall adaptors, one per function (models to choose with Datasheets) |
| Heat | Adaptors spread out, each warm | HDR derates from 100 % at about 45–50 °C to 50 % at 70 °C (read from graph) [M1–M3] | Same derating shape (graph) [M4]; all heat in one box | Like 1, but tidier and with fewer adaptors |
| Size in the power storey | Bar about 330 mm plus bricks standing in it (allowances) | Compact on a rail; HDR is 90 mm tall standing, so it lies flat in the 96 mm storey | One 129 mm box | Bricks on the floor, bar along the rear |
| Serviceability | Unplug and swap | Swap a DIN module, but mains terminals sit inside | One failure takes out every rail | Unplug and swap one supply; a blown branch fuse is visible |
| Relative cost | lowest | highest (inlet, rail, DIN supplies, fuse blocks, electrician) | medium | low to medium |
| Full-size layout | Doesn't scale tidily | Scales well **if** an electrician builds and signs off the mains part | One supply is a single point of failure | Scales: one certified supply per function plus fused distribution per hut |

**Recommendation: option 4.** Keep every mains connection inside certified, cord-and-plug products. Do all of the
custom work on the low-voltage side, where fuses and printed parts carry little risk. Option 2 is the neatest build, but
it makes the enclosure an uncertified mains product. Only consider it if a licensed electrician builds the mains section and the
provincial authority accepts it.

## 3. Safety points designed in

1. **Mains kept apart from low voltage.** A closed mains bay in the power storey holds the power bar and the supplies' mains ends.
   It has its own lid and a printed barrier to the DC side, and the bar's cord has strain relief where it leaves the rear-west
   corner. There are no exposed mains terminals anywhere (option 4 has none at all).
2. **Only certified supplies.** Health Canada: plug-in products "must meet Canadian national safety standards and be certified
   by an accredited certification body", for example CSA, cUL or cETL; the Standards Council of Canada keeps the list [C1].
   For supplies, the product standard is CSA C22.2 No. 62368-1 [C4]. Look for a mark with the "C" for Canada [C5].
3. **Earth, fuses, GFCI.** Use a grounded (3-prong) power bar with its own breaker and switch. Every DC branch gets a fuse or
   PTC sized to its wire. Plug the bar into a GFCI-protected outlet: a Class A GFCI trips at 4–6 mA to ground (UL 943 /
   CSA C22.2 No. 144.1) [G1, G2]. No authority requires one on a hobby bench (not found), but the table has metal track and
   people's hands on it, so it's recommended.
4. **Printed material near mains and supplies.** PLA softens around 60 °C (Tg 61 °C, HDT 58 °C) and is not flame-rated [P1].
   PETG is 81/75 °C [P2], and ASA and ABS are about 100 °C, but none of those is flame-rated [P3, P4]. For the mains bay and
   anything touching a supply, use a UL 94 V-0 material: Prusament PETG V0 (V-0 per IEC 60695-11-10, HDT 68–74 °C; the UL card
   covers only the listed printers) [P5], or Polymaker PC-FR (V-0, HDT 107 °C, but it needs a 70–100 °C enclosed printer) [P6].
   A metal box for the mains bay is the other choice. The rest of the building can be PETG; avoid PLA near the power storey.
5. **Ventilation vs derating.** The power storey's own 80 mm exhaust fan keeps the supplies near room temperature, well under the
   roughly 45 °C where the HDR-type supplies start to derate [M1–M3]. Size every supply at 50 % or more headroom anyway. The fans
   run whenever the temperature is unknown.
6. **Switching off, in a safe order.** On power-up, the CSB1 has track power "off by default" [D3].
   - **E-stop**: a latching mushroom switch, rated for 12–15 V DC at 5 A, in the CSB1's DC input lead. It's on the low-voltage
     side, so no mains work. It cuts track power at once. The software stop is `<!>` / `<0>` [D4]. DCC-EX gives no guidance on a
     physical e-stop (not found), so this is a design choice.
   - **Shutdown order**: (1) the e-stop or `<0>` cuts the track; (2) the Pi shuts down cleanly with its power button (a short press;
     a remote button can go on the J2 header) [R2]; (3) then the power bar switch.
7. **Labels.**
   - Mains bay: "120 V AC inside: unplug before opening".
   - DC leads: voltage and fuse rating on every lead and fuse block.
   - E-stop: "TRACK POWER STOP".
   - Each supply: what it feeds.
   - Equipment Tags gives every part its tag.

## 4. What the enclosure model changes if option 4 is chosen (not drawn yet)

- A closed mains bay, printed in a V-0 material, at the rear of the power storey around the power bar, with a lid and a cord
  strain-relief clamp.
- A DC distribution board: a DIN rail or printed strip with fuse terminals, between the supplies and the cable slots.
- An e-stop mount on the front or west face, near the light panel, wired in the CSB1 DC lead.
- The deck slots stay; DC only goes up through them.

## 5. Who may do the mains wiring

The Canadian Electrical Code is CSA C22.1 (26th edition, 2024), adopted province by province [E1]. In Ontario, a homeowner may do
electrical work in their own home only after filing a notification with ESA. Friends, family and neighbours may not do it
[E2]. In BC a permit is needed unless an exemption applies, and "a permit exemption does not mean that anyone may perform the work"
[E3]. A regulator statement that separates cord-and-plug equipment from hard-wired equipment was not found. That's another reason
to keep option 4 entirely cord-and-plug: it involves no electrical installation work. Anything hard-wired, or a custom mains
assembly (option 2), goes to a licensed electrician.

## 6. Questions for the owner

1. Which province is the table in? The rules and approval process differ (ESA Ontario, Technical Safety BC, and others).
2. Is option 4 OK: everything mains stays inside certified plug-in products, and the custom work stays low-voltage?
3. Is the table's outlet GFCI-protected, or should we add one (certified GFCI outlet or adaptor, by the right person)?
4. "Arduinos have their own supply": one certified adaptor per Arduino, or a fused branch each from one shared certified supply?
5. Add a physical TRACK POWER STOP (e-stop) in the CSB1's DC lead?
6. Mains bay material: Prusament PETG V0, PC-FR (needs an enclosed hot printer), or a metal box?
7. Do you have the supplies already (models), or should the Datasheets session propose certified ones?

## Sources

- [C1] Health Canada, electrical products: https://www.canada.ca/en/health-canada/services/home-safety/electrical-products.html ; SCC marks list: https://scc-ccn.ca/resources/publications/recognized-canadian-electrical-product-and-equipment-approval-marks
- [C2] ESA Ontario, recognized certification marks: https://esasafe.com/electrical-products/recognized-certification-marks/
- [C3] Technical Safety BC, approved certification marks (Bulletin B-E3 071019 3 Rev 13): https://technicalsafetybc.ca/regulatory-resources/regulatory-notices/approved-certification-marks-electrical-products
- [C4] CSA C22.2 No. 62368-1:2025: https://webstore.ansi.org/standards/csa/csac22623682025
- [C5] Intertek guide to North American marks: https://www.intertek.com/siteassets/_media/_pdfs/electrical/pdfs/intertek-guide-to-na-product-testing-and-certification.pdf
- [G1] UL, ground-fault protection: https://code-authorities.ul.com/about/blog/understanding-ground-fault-and-leakage-current-protection/
- [G2] CSA C22.2 No. 144.1-16: https://www.csagroup.org/store/product/2423810/
- [S1] Schurter DD11: https://www.schurter.com/datasheet/DD11
- [M1] Mean Well HDR-60: https://www.meanwell.com/Upload/PDF/HDR-60/HDR-60-SPEC.PDF
- [M2] Mean Well HDR-100: https://www.meanwell.com/Upload/PDF/HDR-100/HDR-100-SPEC.PDF
- [M3] Mean Well HDR-30: https://www.meanwell.com/Upload/PDF/HDR-30/HDR-30-SPEC.PDF
- [M4] Mean Well RID-65: https://www.meanwell.com/Upload/PDF/RID-65/RID-65-SPEC.PDF
- [F1] WAGO 2002-1611: https://www.wago.com/2002-1611
- [F2] Bourns MF-R: https://www.bourns.com/docs/Product-Datasheets/mfr.pdf
- [P1] Polymaker PolyLite PLA TDS: https://wiki.polymaker.com/polymaker-products/more-about-our-products/documents/technical-data-sheets/pla/polylite-tm-pla
- [P2] PolyLite PETG TDS: https://wiki.polymaker.com/polymaker-products/more-about-our-products/documents/technical-data-sheets/petg-pet/polylite-tm-petg
- [P3] PolyLite ASA TDS: https://wiki.polymaker.com/polymaker-products/more-about-our-products/documents/technical-data-sheets/abs-asa/polylite-tm-asa
- [P4] PolyLite ABS TDS: https://wiki.polymaker.com/polymaker-products/more-about-our-products/documents/technical-data-sheets/abs-asa/polylite-tm-abs
- [P5] Prusament PETG V0: https://help.prusa3d.com/article/petg-v0_1050343 ; TDS: https://cdn.shopify.com/s/files/1/1745/6181/files/prusament-petg-v0-technical-data-sheet.pdf
- [P6] Polymaker PolyMax PC-FR TDS: https://polymaker.com/wp-content/uploads/TDS_Polymaker_PolyMax-PC-FR_V5.5_2026-01-06_EN.pdf
- [R1] Raspberry Pi 27 W supply: https://www.raspberrypi.com/products/27w-power-supply/
- [R2] Raspberry Pi documentation (power button, J2): https://www.raspberrypi.com/documentation/computers/raspberry-pi.html
- [D1] DCC-EX manual: https://dcc-ex.com/ex-commandstation/rtr-manual.html ; EX-CSB1: https://dcc-ex.com/ex-csb1/
- [D2] DCC-EX power supplies: https://dcc-ex.com/reference/hardware/power-supplies.html
- [D3] DCC-EX manual (track power off by default): https://dcc-ex.com/ex-commandstation/rtr-manual.html
- [D4] DCC-EX command summary: https://dcc-ex.com/reference/software/command-summary-consolidated.html
- [E1] CSA C22.1:24: https://www.csagroup.org/store/product/CSA_C22.1%3A24_PACKAGE/
- [E2] ESA Ontario, DIY electrical work: https://esasafe.com/compliance/diy-electrical-work/
- [E3] Technical Safety BC, electrical permits: https://www.technicalsafetybc.ca/electrical-permits
