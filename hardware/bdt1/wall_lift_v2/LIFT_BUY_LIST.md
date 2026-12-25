# Gondola wall lift v2: buy list

Made 2026-12-22, changed 2026-12-23 (owner chose the 8 mm lead screw; magnet catch added), for buying from 2026-12-26. Nothing is ordered. Prices are in $CAD before tax, shipping and card fee, read from the project files `buy_list_2026-12-26/DIYCNC_ORDER_OPTIONS.md`, `PRICED_LINES_BY_SELLER.md` and `C_BEAM_SECOND_PASS.md` (seller pages read 2026-12-21 and 2026-12-22). "Not priced" means no price is in the project files. Quantities are the design count; add 20 percent on small fasteners as the main buy list does.

This list is the complete lift: rail, screw, end hardware, switches, stops, wall fixing, motor. The gondola, hanger and sensor brackets have their own lists (`gondola_cart_mount/README.md`, `basket_gondola_print/README.md`, `sensor_on_cbeam_print/README.md`). Electronics (board, driver, supply, beams, lamps, leads) are in `gondola_lift_test_kit/hardware_list.md`.

## 1. Lead screw

| Line | Item | Spec | Qty | On hand | Best seller | Unit price | Line total |
|---|---|---|---|---|---|---|---|
| **1A CHOSEN** | T8 lead screw, **8 mm lead** (4 start, 2 mm pitch) | 1500 mm, sold at that length. 1495 to 1505 is acceptable | 1 | no | Spool3D (stock not confirmed). Fallback: DIYCNC per cm, 150 cm, $73.50 CAD plus $2.99 CAD fee | about $33.00 CAD | about $33.00 CAD |
| 1A nut | Anti-backlash nut block, OpenBuilds type, **8 mm lead** | Must match the screw lead. Bolt spacing not stated on the page (20 expected) | 1 | possibly 1 (look at the cart) | DIYCNC $1.19 CAD (in stock 8) or Spool3D $12.00 CAD | $1.19 CAD | $1.19 CAD |
| 1B alternative | T8 lead screw, **4 mm lead** (2 start), 304 stainless, with a 4 mm lead nut block | Cut length 150 cm, one piece | 150 cm | no | DIYCNC, "Lead Screw Only Per CM" | $0.49 CAD per cm | $73.50 CAD plus $2.99 CAD fee, nut $1.19 CAD |

Owner's choice (2026-12-23): 1A, 45 s each way at 225 rpm. The 8 mm lead is not self-locking. With the motor off, an empty gondola stays up on screw friction and motor detent (estimated margin 6.9 to 8.7), and the magnet catch in section 4 holds it at the top without relying on either. With a can aboard the driver stays on at the hold current. The 4 mm lead holds a full can with the power off on friction alone and takes 90 s.

Faster than 45 s: see the README. A 10, 12 or 14 mm lead (DIYCNC lists them) would give 36, 30 or 26 s at the same 225 rpm, with less holding margin. Not recommended before the 8 mm lead has passed the drop test.

## 2. Rail and cart

| Item | Spec | Qty | On hand | Best seller | Unit price | Line total |
|---|---|---|---|---|---|---|
| C-beam 40 x 80, black, V-slot | Cut to 150 cm | 150 cm | no | DIYCNC (pre-order) | $0.59 CAD per cm | $88.50 CAD plus $6.00 CAD process fee |
| C-Beam gantry plate, standard 77.15 x 77.15 x 6, with 4 mini V wheels, spacers, 2 eccentric spacers, M5 x 25 low profile screws, nyloc nuts | The owner's cart | 1 | **yes** | | | $0.00 CAD |
| M5 x 20 low profile screw for the nut block | Head must stand no more than 2.1 above the plate. The screw end must not reach the channel floor (20 from the wall). Buy only if the cart has none | 2 | check the cart | not priced (DIYCNC end plate set includes low profile screws; a separate listing was not read) | not priced | not priced |
| Spacer between plate and nut block | About 4.4 long, M5 clearance (plate back 40.4, block face 36). Only if the block is the flat type with no stand-offs. Can be printed, or M5 washers stacked | 2 | check the cart | own stock or printed | $0.00 CAD | $0.00 CAD |

## 3. Screw ends and motor

| Item | Spec | Qty | On hand | Best seller | Unit price | Line total |
|---|---|---|---|---|---|---|
| Flanged bearing F688ZZ | 8 x 16 x 5, flange 18 | 2 | no | DIYCNC (in stock 2). Spool3D $1.50 CAD, out of stock | $0.99 CAD | $1.98 CAD |
| Lock collar, 8 mm bore | Any collar up to 25 outside diameter and 8 high. One only: above the top bearing | 1 | no | DIYCNC (25 x 8) $0.89 CAD, or Spool3D lead screw collar $1.50 CAD | $0.89 CAD | $0.89 CAD |
| Shim 8 x 12 x 1 | Under the collar and on top of the coupler, so they bear on the bearing inner ring only. A printed ring 8.2 x 11.5 x 1 is acceptable for this load (estimate) | 2 | no | not priced | not priced | not priced |
| Flexible coupler 5 to 8 mm | D19 L25. Set screw or clamp type | 1 | possibly 1 | DIYCNC (in stock 8). Spool3D $5.00 CAD | $1.29 CAD | $1.29 CAD |
| NEMA 17 stepper, 48 long, 5 mm shaft | One for the lift | 1 | **yes**, count unknown (the unloader needs one too) | if short: DIYCNC $6.49 CAD (0.5 N.m) or Spool3D $24.00 CAD | $0.00 CAD | $0.00 CAD |
| M3 x 10 socket head | Motor to the bottom mount (3.5 of thread in the motor) | 4 | not stated | DIYCNC pack of 20 | $0.59 CAD per pack | $0.59 CAD |
| M3 x 8 pan or button head | Motor cover to the bottom mount; cut their own thread in 2.5 holes | 2 | not stated | on the main list already (M3 x 8 pack) | $0.49 CAD per pack | $0.00 CAD |

## 4. End mount fixing, switches and stops

| Item | Spec | Qty | On hand | Best seller | Unit price | Line total |
|---|---|---|---|---|---|---|
| M5 x 10 button head | End mounts to the rail side slots, 4 per mount | 8 | not stated | DIYCNC pack of 20 | $0.99 CAD per pack | $0.99 CAD |
| M5 T-nut, hammer head, 20 series | For the 8 screws above | 8 | not stated | DIYCNC pack of 10 | $0.79 CAD per pack | $0.79 CAD |
| Lever microswitch, SS-5GL or KW11-3Z size, plain hinge lever | Top (home) and bottom (over-travel) | 2 | **yes**, count not stated | if short: DIYCNC SS-5GL $1.39 CAD, PiShop $1.95 CAD | $0.00 CAD | $0.00 CAD |
| M2 x 12 screw | Switch to the ear, 2 per switch | 4 | not stated | DIYCNC pack of 20 | $0.79 CAD per pack | $0.79 CAD |
| M2 nut | Behind the ear | 4 | not stated | hardware store (DIYCNC does not sell it; Spool3D out of stock) | not priced | not priced |
| Self-adhesive rubber strip, 2 thick | Stop pads: 4 pieces 17 x 5 | 1 small strip | not stated | hardware store | not priced | not priced |
| **Neodymium disc magnet, 8 diameter x 3 thick**, N35 or stronger, nickel plated | Magnet catch at the top. Glued on the top face of the hanger. One used; buy a pack. 8 x 2 is too weak (est.); 10 diameter does not fit (8.7 wide face) | 1 (pack of 10) | not stated | Amazon.ca or AliExpress pack, or a hardware store (Lee Valley sells 3/8 in. x 1/8 in., which is 9.5 diameter: too wide) | not priced (about $8.00 to $12.00 CAD for 10, est.) | not priced |
| M4 x 20 socket head cap screw, plain or zinc plated **steel** (not stainless: A2 stainless is only weakly magnetic) | Magnet catch: hangs head down through the nose of the top mount. Head 7 diameter x 4 | 1 | not stated | hardware store | not priced | not priced |
| M4 nyloc nut and M4 washer | On top of the nose; sets how far the screw hangs | 1 each | not stated | hardware store | not priced | not priced |
| Cyanoacrylate or epoxy glue | Magnet to the hanger (ASA). Roughen both faces | small | likely yes | | | |

## 5. Wall fixing (owner's call: confirm stud positions and services on site)

Wall: 3-5/8 in. steel stud, 1/2 in. gypsum board each side.

| Item | Spec | Qty | On hand | Best seller | Unit price | Line total |
|---|---|---|---|---|---|---|
| 2020 corner bracket, black | 4 levels, one each side, in the rear side slot at 150, 550, 950 and 1350 above the rail bottom end | 8 | no | DIYCNC set (each set includes 2 x M5 x 10 and 2 T-nuts; in stock 4, can be backordered) | $0.79 CAD | $6.32 CAD |
| Snap toggle bolt, 3/16 in. | One per bracket where the bracket is on gypsum board only. Needs a 1/2 in. hole. Read the rated load on the pack | up to 8 | not stated | Home Depot, Paulin Snaptoggle 2 pack | $5.28 CAD per pack | $21.12 CAD (4 packs) |
| Self-drilling screw for steel stud, no. 8 x 1-1/4 in., fine thread | In place of a toggle where a bracket lands on a stud flange | as needed | not stated | hardware store | not priced | not priced |

Load: the lift is about 5 kg (estimate), about 6 N shear per fixing. Pull-out from the gondola overhang is under 1 N per fixing.

## 6. Wiring for the lift (lengths depend on where the board goes)

| Item | Spec | Qty | On hand | Best seller | Unit price |
|---|---|---|---|---|---|
| Motor lead, 4 core, 22 to 24 AWG | Motor is at the bottom; the board is taken to be in the Glacier Station bay at the top: about 3 m | 3 m | not stated | Lee's Electronic 4 x 26 AWG per foot (price not read); 22 or 24 AWG preferred for the motor | not priced |
| Two-core lead, 26 AWG | Top switch and bottom switch | about 2 m and 3 m | not stated | Lee's Electronic, $0.27 CAD per foot | about $4.50 CAD for 5 m |

Route: down the rear side slot of the rail under the printed slot covers of the sensor bracket design, motor lead on one side of the rail and the switch and sensor leads on the other.

## Totals for the lift (priced lines, 8 mm lead screw from Spool3D)

| Seller | Lines | Amount |
|---|---|---|
| DIYCNC | C-beam 150 cm and fee $94.50; nut block 8 mm lead $1.19; coupler $1.29; bearings $1.98; collar $0.89; bracket sets $6.32; T-nuts $0.79; M5 x 10 $0.99; M3 x 10 $0.59; M2 x 12 $0.79 | $109.33 CAD |
| Spool3D | T8 lead screw, 8 mm lead, 1500 | about $33.00 CAD |
| Home Depot | Snap toggles, 4 packs | $21.12 CAD |
| **All** | | **about $163.45 CAD** |

Not in the total: magnets (about $8.00 to $12.00 CAD a pack, est.), M4 screw, nut and washer, shims, rubber strip, M2 nuts, wire. If the screw comes from DIYCNC instead (8 mm lead, 150 cm, $73.50 CAD plus $2.99 CAD fee): $206.94 CAD. Shipping is not known for any seller.

## Changes to `buy_list_2026-12-26/BUY_LIST_2026-12-26.md`

| Existing line | Action |
|---|---|
| Gondola lift rail, C-beam 40 x 80, 1500 mm, black (Spool3D, no price) | **Replace** with the DIYCNC line: 150 cm at $0.59 CAD per cm plus $6.00 CAD fee |
| Gondola lift, T8 lead screw, 8 mm lead, 1500 mm (Spool3D, no price) | **Keep** (line 1A). Price about $33.00 CAD, stock not confirmed |
| Gondola lift, anti-backlash nut block, 8 mm lead screw ($12.00 CAD, Spool3D) | Keep the part (8 mm lead). Seller DIYCNC at $1.19 CAD if the cart has none |
| Gondola lift, flexible coupling 5 to 8 mm ($5.00 CAD) | Keep the part; seller DIYCNC at $1.29 CAD. Status confirmed |
| Gondola lift screw ends, flanged bearing F688ZZ, 2 (no price, out of stock) | Keep qty 2; seller DIYCNC at $0.99 CAD. Status confirmed |
| Lock collar, 8 mm bore: unloader 2, lift 2 | Lift needs **1**, not 2. Total 3 |
| Gondola lift wall fixing, 2020 corner bracket, 8 | Keep. Status confirmed. The DIYCNC sets include their own screws and T-nuts |
| M5 T-nut: lift wall brackets (16), sensor brackets (8) | Lift is now 8 for the end mounts plus 8 for the wall brackets (those 8 come with the DIYCNC bracket sets). Total to buy 16 with the sets, 24 without |
| M5 x 10 button head: lift T-nuts (14), sensor brackets (8) | Lift is now 8 (end mounts) plus 8 for wall brackets (in the DIYCNC sets). Total to buy 16 with the sets, 24 without. Add 4 for the hanger (next row) |
| Gondola hanger to the standard 77 cart plate, M5 x 12 countersunk, 4 | **Delete.** The cart mount now uses 4 x M5 x 10 button head; its README says not to use M5 x 12 |
| Lift nut cradle, M5 x 16 screw with M5 heat-set insert, 6 | **Delete.** There is no cradle. The nut block bolts to the cart plate with 2 x M5 x 20 low profile |
| Gondola lock screw, M3 x 35 | Cart mount README says M3 x 30. Change the length |
| Lift switches, M2 x 12 screw and nut, 4 | Keep. Status confirmed |
| FLOW panel clips (4), lift motor (4), M3 x 10 | Keep. Status confirmed for the lift |
| Lift wall brackets on gypsum board, snap toggle 3/16 in., 8 | Keep |
| Lift hard stops, rubber pad strip 2 mm and foam pad 4 mm | Keep the 2 mm rubber. The 4 mm foam is not used by the lift |
| Lever microswitch, lift top and bottom (2) | Keep |
| NEMA 17, unloader (1) and lift (1) | Keep. Count the motors on hand |
| New | Shim 8 x 12 x 1, 2 off (or print two rings) |
| New | Magnet catch: neodymium disc 8 x 3 (pack), 1 x M4 x 20 steel socket head cap screw, 1 x M4 nyloc nut, 1 x M4 washer |
| New | Motor lead, 4 core, about 3 m |
| New | M3 x 8 pan head, 2 more (motor cover) |
| New, only if the cart has none | 2 x M5 x 20 low profile for the nut block |

Not on the old list and still not needed: bought C-Beam end mount plates (DIYCNC, two plates with screws $12.09 CAD). The lift uses printed end mounts. See the README for the reasons.

## Check before paying

1. Spool3D: the 1500 T8 screw in 8 mm lead is in stock, and its price. DIYCNC: ship date for the C-beam (pre-order), shipping, the process fee.
2. Count the NEMA 17 motors and the lever switches on hand.
3. Look at the cart: is a nut block fitted, for which lead (8 needed), and with which screws.
4. Magnet: 8 diameter x 3, and a steel (magnetic) M4 screw: try it on the magnet in the shop.
