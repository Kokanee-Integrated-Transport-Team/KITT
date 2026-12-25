# Lit sensor holders and themed pick-up tray (concept pictures only)

Status: pictures and thoughts. No print files, nothing checked, nothing built. Every number is an estimate (est.) taken from the project models. Sizes in mm. Date: 2026-12-24.

## Pictures

| File | What it shows |
|---|---|
| `tray_best_combination.png` | Overall pick, drawn larger: big light bar, container stack cheeks, headboard stop. Green main view, red inset. |
| `tray_ideas_shipping_yard.png` | Sheet A, ideas 1 to 6: container terminal trays. |
| `tray_ideas_port_other.png` | Sheet B, ideas 7 to 12: other port ideas. |
| `tray_ideas_mountain_and_plain.png` | Sheet C, ideas 13 to 18: mountain ideas and plain trays. |
| `lit_holder_ideas.png` | First sheet: six lit holder caps on a plain grey bin, and the construction detail (panel 7). |

Scripts: `py -B all_tray_ideas.py` draws sheets A to D (add `A`, `B`, `C` or `D` to draw one). `py -B lit_holder_ideas.py` draws the first sheet. `themed_tray_ideas.py` is a module used by `all_tray_ideas.py`. The scripts read the scene parts in `../container_cart_concept` and the model and renderer in `../gondola_cart_mount` and change nothing there.

## Rules kept in every idea

- 2 degree ramp, 2 dip, 45 degree stop (the top can catcher pattern). Can 66 x 122 on its side, parallel to the wall.
- Hand reaches the can from the front and above. Idea 16 (gantry) breaks this and is shown for completeness.
- Bin front about 213 from the wall at hip height. Front corners rounded 14.
- BIN beam: Adafruit 3 mm IR break-beam pair along the can axis, one half in each cheek, at the can centre height. Pocket 30 x 10.6, 3.4 hole, as in `../sensor_on_cbeam_print`.
- CART-EMPTY beam: second pair in plain posts on the two arms, through a 6 hole in each cart end wall.
- Cheeks and arm posts about 15 thick. The arm alone is 6 thick, which is too thin for the 20 x 10 sensor body.
- Pixels (WS2812 type, cut from strip) are never in the same cavity as an IR receiver. The receiver also sits 4 back in its hole.
- Drain holes or gaps at the low line of the tray.
- Made-up marks only: KITT LINES, GLACIER FREIGHT.
- States: red = cart moving, keep clear. Green = can ready to take. Dim white = idle. Flashing = fault.

## Picks

- Overall: the best combination. Big light bar across the front (9 pixels), a stack of two mini containers as each cheek with the upper one lit (2 pixels each), orange headboard as the stop.
- Sheet A: 6, the big light bar with plain container cheeks. It is the combination without the lit containers and can be built first.
- Sheet B: 8, the quay edge with pallet and bollards.
- Sheet C: 13, the gondola base station deck, if the mountain theme is chosen. 18 is the plain fallback.

## Light bar numbers (est.)

- 144 wide x 16 tall, 9 pixels at 16.7 pitch behind a white wall of about 0.8, facing the room, top at the stop height and below the can centre.
- Worst case full white, 60 mA per pixel at 5 V: 9 pixels 0.54 A (2.7 W). With the two lit containers, 13 pixels 0.78 A (3.9 W).
- Brightness will be capped in firmware later, so the real draw is lower.

## Recommended construction (panel 7 of `lit_holder_ideas.png`)

1. The sensor pockets stay in plain rigid cheeks and arm posts, printed in one piece with the catcher. Alignment is set once.
2. A pixel sits in a recess on top of a cheek, with solid material between it and the receiver.
3. The themed lit piece is a separate white or clear cap (lantern, bollard, tower, lit container) that pushes on over the pixel. No wires in the cap, so the theme can be swapped.
4. The two receivers go on opposite sides, so each emitter faces only its own receiver.
5. Wires in a groove along the outer face of the arm, then into the C-beam side slot. Pixel data crosses under the bin as one chain.

## Does not work or needs a change

- Idea 16: the beam over the can blocks the reach from above.
- Channel markers with red one side and green the other at idle conflict with red = keep clear. Idea 11 therefore shows both lanterns in the state colour.
- Ideas 3 and 12 are tall and easy to knock at hip height.
- The first brief gave the two beam points as about 130 apart. In the model the can centre in the cart and in the bin are 78 apart. To be confirmed.

## Open questions

1. Port or mountain.
2. Does visible light from a WS2812 affect the IR receiver at all? Not tested. The baffles are there in case it does.
3. Letters and slot numbers are drawn only on ideas 2 and the combination. Printed, painted or a sticker?
