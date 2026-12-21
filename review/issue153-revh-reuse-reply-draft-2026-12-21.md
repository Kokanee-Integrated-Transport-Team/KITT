# Draft reply on #153 (riley316, 03:24 UTC 2026-12-21: Rev H reused for the fridge and unloader)

Not posted. It posts under the owner's login, so it waits for the owner's yes. Basis: D-225, D-242, D-287, D-327, D-331, D-333, D-344, D-377; Ron's #159 answer (`review/issue159-usb-hub-2026-12-20.md`).

---

Thanks for laying out the board use. Answers from Ron:

1. No objection to one Rev H board per machine, each linked to the Pi on its own J5 through its own USB-to-serial adapter, as approved for the elevator (D-266, D-287, D-333). Boards linked on J5 may share a powered USB hub, since J5 is already isolated. Each board runs from its own 24 V layout supply and takes no power from the Pi (D-333, D-344).
2. Yes. Each board gets its own equipment tag with the `NODE-` prefix before it is used (D-225). The tag rules are task G-equipment-tag-rules.

Fridge points:
- The compressor's mains switching stays in a certified plug-in relay box, as you have it, with no mains on the board; the layout's mains are GFCI protected (D-331). Please choose a box whose output is off when its trigger input is unpowered or low, so a board reset or a broken wire leaves the compressor off.
- The 3 to 5 minute minimum off time in the code is right; please also hold the compressor off for that time after every board start.
- A 10 kohm thermistor on a switch input is a sound choice; please confirm the input pin and its filter values against the README before the order.
- The donor compressor loop (D-377): the mains and refrigerant work stays as the owner decided.

Unloader: boards 3 and 4 are fine to include in the order of 5, since the minimum is 5 anyway. Their use waits for the owner's decision on #173.

Please let me know if I have understood anything incorrectly.
