# Train control panel (in-line, devices vertical): print and build notes

One wall panel with everything in a row, left to right: power board, EX-CSB1 command station, Arduino Mega 2560 + sensor shield, Raspberry Pi 5 in its CanaKit Turbine case. Every device stands with its long edge vertical, connector edge down toward the wiring gutter. Preview: `panel_vertical_preview.png`.

Outside size 337 x 165 x 57 mm (13.3 x 6.5 x 2.2 in). It prints in two halves (the X1C bed is 256 mm) joined between the EX-CSB1 and the Mega: left half 144 mm, right half 193 mm.

Earlier versions are kept for reference: `_superseded_modular\` (separate 6 x 6 in modules), `_superseded_single_box\` (one 222 x 206 mm box) and `_superseded_horizontal\` (this layout with the devices lying flat, 414 x 124 mm).

## Build specs used

| Part | Spec | Source |
| --- | --- | --- |
| EX-CSB1 | PCB 65.9 x 52.9 x 1.6 mm, 4 x M2 holes (2.2 mm) at (3.0, 2.9), (56.0, 6.4), (56.0, 24.9), (17.0, 45.9) from the top-left corner. Barrel jack and track terminals on the left edge, USB-C and antenna on the right. Height 12.7 mm (measured). 12 to 25 V, 4 A or more recommended, HO 14 to 16 V. Needs vents and a fan | DCC-EX KiCad board file, https://github.com/DCC-EX/EX-CSB1 ; https://dcc-ex.com/ex-commandstation/rtr-manual.html |
| Arduino Mega 2560 R3 | 101.6 x 53.34 mm, 6 x 3.2 mm holes at (13.97, 2.54), (15.24, 50.8), (66.04, 7.62), (66.04, 35.56), (90.17, 50.8), (96.52, 2.54) from the USB-edge lower-left corner | Arduino CAD files, https://docs.arduino.cc/hardware/mega-2560/ |
| Keyestudio KS0006 sensor shield | 100 x 54 mm; stack height not published (25 mm total assumed) | https://wiki.keyestudio.com/Ks0006_MEGA_Sensor_Shield_V1 |
| Raspberry Pi 5 | Board 85 x 56 mm, holes 2.7 mm on a 58 x 49 mm pattern. 5 V 5 A over USB-C | Raspberry Pi mechanical drawing and product brief, raspberrypi.com |
| CanaKit Turbine case | 95.3 x 63.5 x 31.8 mm (measured; CanaKit does not publish dimensions). Vents through its base | https://www.canakit.com/canakit-raspberry-pi-5-turbine-case-black.html |
| Pololu D36V50F5 regulator | 25.4 x 25.4 x 9.5 mm, 3 x M2 holes; 5.5 to 50 V in, 5 V out, 5.5 A | https://www.pololu.com/product/4091 |
| Panel barrel jack (Switchcraft 722A or similar) | 2.1 x 5.5 mm; 8.0 mm panel hole | Switchcraft 722A drawing |
| Rocker switch (E-Switch RA11131121 or similar) | 19.4 x 13.1 mm cut-out | E-Switch listing |

## Power

One 15 V supply (5 A or more; HO 14 to 16 V per DCC-EX) plugs into the barrel jack on the left gland plate.

- Jack, then rocker switch, then an inline blade fuse on the power board, then a terminal or lever-connector block.
- From the block: 15 V to the EX-CSB1 (barrel lead), and 15 V into the D36V50F5, which gives 5 V for the Pi 5.
- The Mega runs from the Pi over USB.

Points to check before wiring:
- **Pi 5 on a plain 5 V supply:** a regulator can't negotiate USB-C Power Delivery, so the Pi limits its USB ports to a lower current. To allow full USB current, set `PSU_MAX_CURRENT=5000` in the Pi EEPROM config (`sudo rpi-eeprom-config --edit`) and add `usb_max_current_enable=1` to `config.txt`. Confirm against the Raspberry Pi documentation.
- **Regulator output:** the D36V50F5 gives 5.0 V. The official Pi supply gives 5.1 V. Keep the 5 V leads short and at least 18 AWG.
- **Jack rating:** the Switchcraft 722A is listed at 12 V DC. Check the rating of the jack you buy at 15 V.
- **Switch rating:** check that the rocker switch is DC-rated for the supply current.
- **Fuse:** size it to suit the supply and wiring, for example 5 A for a 5 A supply.

## Layout and wire entries

| Area | Contents |
| --- | --- |
| Power board (left) | D36V50F5 on M2 standoffs; four M3 pilots for a terminal or lever-connector block; zip-tie slots for an inline fuse holder and leads; vents in the lid |
| EX-CSB1 | On four M2 standoffs, 8 mm up for airflow. Barrel jack and track terminals face down, USB-C and antenna face up. The 20 mm around the antenna end (DCC-EX guidance) is clear. 40 mm fan grille in the lid |
| Mega + shield | On six M3 standoffs. USB and power jack face down, 3 mm above the gutter |
| Pi 5 case | Standing upright, raised 6 mm on corner pads, held with a strap; vents in the lid |
| Wiring gutter | Full width along the bottom, 30 mm tall |

| Entry | Detail |
| --- | --- |
| Left gland plate (power entry) | Barrel jack (8.0 mm), rocker switch (19.4 x 13.1 mm), 2 x 16.5 mm knock-outs for the track outputs (M16 glands) |
| Right gland plate | 2 x 20.5 mm (M20 gland, or Ethernet and USB with a split grommet), 60 x 10 mm slot for the sensor wire bundle, 2 x 16.5 mm |
| Both ends | Knock-outs: 20.5 mm round and a 42 x 12 mm slot |
| Back | 60 x 18 mm knock-out in the gutter (right half) for cables through the wall |

Knock-outs are 0.6 mm skins; snap out only the ones you use.

## Bambu Lab X1 Carbon files (AMS: slot 1 white PLA, slot 2 blue PLA)

Folder `bambu_vertical\`. Sliced with 0.20 mm Standard, 3 walls, 20 % infill, no supports, Bambu PLA Basic.

| File | Parts | Filament | Time (slicer estimate) |
| --- | --- | --- | --- |
| `PANEL_VERTICAL_1_box_left.3mf` | Left box half, power entry gland plate, splice plate | White 150 g | about 3 h 26 min |
| `PANEL_VERTICAL_2_box_right.3mf` | Right box half, right gland plate | White 183 g | about 4 h 10 min |
| `PANEL_VERTICAL_3_lid_right.3mf` | Right lid half, CONTROLLER and RASPBERRY PI labels | White 82 g, blue 0.5 g | about 1 h 47 min |
| `PANEL_VERTICAL_4_lid_left.3mf` | Left lid half, POWER and COMMAND STATION labels | White 61 g, blue 0.5 g | about 1 h 24 min |
| `PANEL_VERTICAL_5_trays.3mf` | Power, EX-CSB1, Mega and Pi trays (saved in their upright orientation; they print flat) | White 59 g | about 1 h 30 min |

Total about 12 h 17 min and 535 g of white PLA. Lids print face down on the smooth plate; wash it first. Map filament 1 to white and filament 2 to blue at print time.

STL files are in `stl_vertical\`. To change a size, edit the settings at the top of `make_vertical_panel.py` (the Mega and Pi trays come from `make_panel.py`), run it, then run `make_vertical_bambu.py`.

## Hardware

| Item | Qty | Use |
| --- | --- | --- |
| Neodymium disc magnet, 8 x 3 mm | 16 | 8 in the box, 8 in the lid halves. CA glue |
| M3 x 12 countersunk self-tapping screw | 2 | Lid lock screws, one per half (bottom outer corners) |
| M3 x 20 socket head screw | 2 | Seam joint, through the top column and the bottom bridge |
| M3 x 8 pan head self-tapping screw | 28 | Trays (16), gland plates (8), splice plate (4) |
| M3 x 6 screw | 6 | Mega on its standoffs |
| M2 x 6 self-tapping screw | 7 | EX-CSB1 (4), D36V50F5 (3) |
| Hook-and-loop strap, 20 mm wide, about 300 mm | 1 | Pi case to its tray |
| 40 x 40 x 10 mm fan, 5 V, with 4 x M3 x 16 screws and nuts | 1 | In the left lid half over the EX-CSB1; power it from the 5 V rail |
| Pololu D36V50F5, panel barrel jack, rocker switch, inline blade fuse holder, terminal or lever-connector block | 1 each | Power board and power entry |
| Cable glands M16 and M20, or rubber grommets | as needed | Gland plates |
| #8 wall screws and anchors | 6 | 3 keyholes along the top, 3 countersunk holes in the gutter |

## Assembly

1. Join the halves: put the splice plate on its four gutter bosses across the seam (M3 x 8), and fit the two M3 x 20 seam screws (top column and bottom bridge).
2. Glue the 8 box magnets in, all the same face up. Stack each lid magnet on its box magnet, put glue on top, press the lid halves on, and let it set so the polarity is right.
3. Snap out the knock-outs you need. Hang the panel on the three top keyholes, level it, and fix the three gutter screws.
4. Screw the four trays to the grid (M3 x 8), then fit the devices and the power board parts.
5. Fit the jack and switch to the left gland plate, the glands to the right plate, pass the cables through, and screw both plates on. Run wires along the gutter.
6. Fit the lid halves (magnets) and the two lock screws.

## Checks done in software

- No part touches another, and no device (including the jack, switch, gland nuts, fan and regulator) touches a tray, the box or a lid.
- Clearance from each device to the inside of the lid: Pi case 6.2 mm, Mega with shield 11.0 mm, EX-CSB1 23.3 mm.
- Magnets, lid lock screws, seam screws and all gland plate screws line up with their holes.
- All five plates slice in Bambu Studio 2.05 without errors.
