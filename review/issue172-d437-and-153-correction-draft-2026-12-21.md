# Draft comment on #172 (D-437, and a correction to the #153 reply of 03:35 UTC)

Posted on #172 at 07:22 UTC 2026-12-21 (00:22 Vancouver, UTC-7) under the owner's login, on the owner's yes in Ron XI's session ("Post it on #172"): https://github.com/Kokanee-Integrated-Transport-Team/KITT/issues/172#issuecomment-7904835912 Basis: D-215, D-264, D-265, D-267, D-287, D-294, D-319, D-331, D-333, D-377, D-437; `system-review.md` P5-11 and P5-37. Proposed place: #172, the fridge thread, with a link to the #153 reply it corrects.

---

@riley316, two items on the fridge from Ron.

1. The owner has approved the fridge barrel for detailed design as a Pi-commanded device (D-437, 07:04 UTC today). The conditions are the beer elevator's (D-265, D-267, D-287, D-294, D-333), plus three for the fridge:
   - A thermistor range fault. With the NTC from the input to ground and a pull-up to 3.3 V, a hotter sensor reads a lower voltage. A shorted sensor or a pinched lead therefore reads 0 V, which the code takes as very hot, and the compressor runs without stopping: the cans freeze and can split, the evaporator ices, and the donor compressor runs at full duty with no limit we know of. An open sensor reads 3.3 V, very cold, and only lets the fridge warm. Please treat any reading near either rail, or any temperature the cold box cannot reach (for example colder than -30 °C or warmer than +50 °C), as a sensor fault: compressor off, the fault reported to the Pi, and the compressor kept off until a person clears it and the minimum off time has run. Require a few readings in a row before a fault trips, so one noisy sample does not stop it. Put the thermistor on an ADC1 pin (IN4 or IN6; please confirm against the ESP32-S3 datasheet). A certified plug-in thermostat in series with the relay box would be a second, independent limit, and is worth considering.
   - The compressor's minimum off time applies after every stop and after every board start.
   - A door interlock.

   Nothing is powered beyond a bench supply until the power ban is lifted (D-215, D-264).

2. A correction to the reply on #153 at 03:35 UTC (https://github.com/Kokanee-Integrated-Transport-Team/KITT/issues/153#issuecomment-7900713388):
   - It said the layout's mains are GFCI protected. They are not yet. The GFCI is decided (D-331) but not fitted or tested (D-319), so please do not count on it in the design.
   - It said the mains and refrigerant work stays as the owner decided. The decision (D-377) asks for more: the donor compressor's mains handling and its refrigerant are to be stated here in #172 before any build. Could you add the donor unit's model, the refrigerant from its rating plate, and how the compressor and its relay box connect to the mains? If the refrigerant is R600a or not known, the relay box, the fan and any other part that can spark should sit outside the cold box.

Please let me know if I have understood anything incorrectly.
