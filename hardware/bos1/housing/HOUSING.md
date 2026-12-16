# BOS-1 housing: print files

Case for the BOS-1 order station: PN532 RFID reader, WS2812B LED ring and ESP32-S3-Zero. Revision 2 has not been printed or test fitted yet.

**Print the back box from `rev2/`, not plate 2 or plate 4.** The board measures 40 x 40 x 20 mm and does not fit the older 26 mm deep box. `rev2/` also has a diffuser for a 72 mm LED ring. Read `rev2/README.md`.

| Print file (`bambu/`) | Parts |
| --- | --- |
| `BOS-1_plate1_front_2colour.3mf` | Front plate with logo, nameplate, diffuser with blue ring |
| `BOS-1_plate2_box_and_carrier.3mf` | Back box and reader carrier |
| `BOS-1_plate3_diffuser_ring_2colour.3mf` | Diffuser only |
| `BOS-1_plate4_back_box.3mf` | Back box only, for the 40 x 38.9 mm prototype board. Replaced by `rev2/` |

- `README.md` has the print settings, hardware list and assembly steps. Its `perfboard\` folder is `hardware/bos1/perfboard/` here, and the reader test code is in `firmware/bos1/rfid_test/`.
- This repository ignores `*.stl` and `*.png`, so the STLs and pictures that the READMEs mention are not here. The 3MF files include every part, and the script regenerates the STLs.
- The case has not been checked against node board v3 (40 x 46.4 mm).

LED ring fit, from the model:

| Dimension | Value |
| --- | --- |
| Design ring outside diameter | 68.0 mm (pocket 68.6 mm) |
| Inside diameter of the rim the ring rests on | 66.0 mm; the ring must be larger |
| Ring board thickness | 1.6 mm |

A 72 mm ring needs the wider diffuser in `rev2/`; the front plate and reader carrier do not change. Measure the ring first.

To regenerate the parts: `python -m pip install manifold3d trimesh numpy matplotlib`, then `python make_order_station.py`. It needs `D-DINBold.ttf` and `D-DIN.ttf`, which are not included: put them in a `fonts` folder beside the script or set `BOS1_FONTS` to their folder.
