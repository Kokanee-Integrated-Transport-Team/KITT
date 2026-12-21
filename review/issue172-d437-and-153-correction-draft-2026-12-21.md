# Draft comment on #172 (D-437, and a correction to the #153 reply of 03:35 UTC)

Not posted. It posts under the owner's login, so it waits for the owner's yes. Basis: D-215, D-264, D-265, D-267, D-287, D-294, D-319, D-331, D-333, D-377, D-437; `system-review.md` P5-11 and P5-37. Proposed place: #172, the fridge thread, with a link to the #153 reply it corrects.

---

@riley316, two items on the fridge from Ron.

1. The owner has approved the fridge barrel for detailed design as a Pi-commanded device (D-437, 07:04 UTC today). The conditions are the beer elevator's (D-265, D-267, D-287, D-294, D-333), plus three for the fridge:
   - A thermistor range fault. A shorted or open sensor stops the compressor; it should not read as "very hot" and keep the compressor running.
   - The compressor's minimum off time applies after every stop and after every board start.
   - A door interlock.

   Nothing is powered beyond a bench supply until the power ban is lifted (D-215, D-264).

2. A correction to the reply on #153 at 03:35 UTC (https://github.com/Kokanee-Integrated-Transport-Team/KITT/issues/153#issuecomment-7900713388):
   - It said the layout's mains are GFCI protected. They are not yet. The GFCI is decided (D-331) but not fitted or tested (D-319), so please do not count on it in the design.
   - It said the mains and refrigerant work stays as the owner decided. The decision (D-377) asks for more: the donor compressor's mains handling and its refrigerant are to be stated here in #172 before any build. Could you add the donor unit's model, the refrigerant from its rating plate, and how the compressor and its relay box connect to the mains? If the refrigerant is R600a or not known, the relay box, the fan and any other part that can spark should sit outside the cold box.

Please let me know if I have understood anything incorrectly.
