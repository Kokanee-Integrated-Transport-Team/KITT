"""Copper wire facts for Cirkitt Designer's checks: gauge, diameter, resistance and ampacity.

Sources (docs/cirkitt-designer.md section 2.9):

- Diameter: the AWG definition, d = 0.127 mm x 92 ** ((36 - n) / 39).
- Resistance: annealed copper at 20 degC (1.724e-8 ohm m) over that diameter. Matches the
  "length-specific resistance" column of https://en.wikipedia.org/wiki/American_wire_gauge.
- Ampacity: two ratings per gauge, whose meaning depends on the gauge (RATING_BASIS):
  - 10 to 18 AWG: the 60 degC and 75 degC columns of the Wikipedia AWG table, read 2026-12-11 (its
    footnote: NFPA 70, NEC 2014, Table 310.15(B)(16), enclosed wire at 30 degC ambient).
  - 22 to 28 AWG: "Recommended current ratings (continuous duty) for electronic equipment and chassis
    wiring", Table 10, columns "Wiring Confined" (15 or more wires in a bundle) and "Wiring in free
    air", as reproduced in the IEEE 802.3af contribution vaden_1_1100.pdf, p.3
    (https://www.ieee802.org/3/af/public/nov00/vaden_1_1100.pdf, read 2026-12-22). That abbreviated
    table stops at 22 AWG.
  - 20 and 30 AWG: no primary source read (the values are the Wikipedia table's): UNVERIFIED.
- Bundle derating: MIL-W-5088 as quoted in a secondary source (unconfirmed): 2 wires 94%, 3 wires
  89%, 4 wires 83%, 5 or more 76%.

Text only: no GUI toolkit, no device. Python 3.11 compatible. Standard library only.
"""

from __future__ import annotations

import math
from typing import Dict, Optional, Tuple

COPPER_OHM_M = 1.724e-8          # resistivity of annealed copper at 20 degC
COPPER_TEMPCO = 0.00393          # per degC, near 20 degC

# AWG -> (lower rating, higher rating) in amps; what the two mean is in RATING_BASIS.
AMPACITY: Dict[int, Tuple[float, float]] = {
    10: (30.0, 35.0), 12: (20.0, 25.0), 14: (15.0, 20.0), 16: (12.0, 16.0), 18: (10.0, 14.0),
    20: (5.0, 11.0), 22: (5.0, 7.0), 24: (2.1, 3.5), 26: (1.3, 2.2), 28: (0.83, 1.4), 30: (0.52, 0.86),
}
NEC, CHASSIS, UNVERIFIED = "nec", "chassis", "unverified"
RATING_BASIS: Dict[int, str] = {10: NEC, 12: NEC, 14: NEC, 16: NEC, 18: NEC, 20: UNVERIFIED,
                                22: CHASSIS, 24: CHASSIS, 26: CHASSIS, 28: CHASSIS, 30: UNVERIFIED}
# basis -> (lower rating's label, higher rating's label, the lower rating, the higher rating)
RATING_WORDS: Dict[str, Tuple[str, str, str, str]] = {
    NEC: ("at 60 degC", "at 75 degC", "the 60 degC rating", "the 75 degC rating"),
    CHASSIS: ("confined in a bundle of 15 or more", "in free air", "the confined rating",
              "the free-air rating"),
    UNVERIFIED: ("lower rating", "higher rating, source UNVERIFIED", "the lower rating", "the higher rating"),
}
GAUGES = tuple(sorted(AMPACITY))
# Wires in one bundle or cable -> share of the single-wire rating they may carry.
BUNDLE_DERATING = {1: 1.0, 2: 0.94, 3: 0.89, 4: 0.83, 5: 0.76}


def diameter_mm(awg: int) -> float:
    return 0.127 * 92 ** ((36 - awg) / 39)


def ohm_per_m(awg: int, temp_c: float = 20.0) -> float:
    """Resistance of one metre of solid copper of this gauge."""
    area_m2 = math.pi * (diameter_mm(awg) / 1000) ** 2 / 4
    return COPPER_OHM_M / area_m2 * (1 + COPPER_TEMPCO * (temp_c - 20.0))


def derating(bundle: Optional[int]) -> float:
    if not bundle or bundle <= 1:
        return 1.0
    return BUNDLE_DERATING[min(bundle, 5)]


def ampacity(awg: int, bundle: Optional[int] = None) -> Tuple[float, float]:
    """(lower, higher) current ratings for this gauge (RATING_BASIS says what they are), derated for
    the bundle. The chassis table's confined rating already assumes a bundle of 15 or more, so derating
    it again is conservative (D-334 and S61 may settle this)."""
    low, high = AMPACITY[awg]
    k = derating(bundle)
    return low * k, high * k


def rating_text(awg: int, low: float, high: float) -> str:
    """'rated 4.70 A confined in a bundle of 15 or more, 6.58 A in free air'."""
    words = RATING_WORDS[RATING_BASIS[awg]]
    return f"rated {low:.2f} A {words[0]}, {high:.2f} A {words[1]}"


def lower_rating(awg: int) -> str:
    return RATING_WORDS[RATING_BASIS[awg]][2]


def higher_rating(awg: int) -> str:
    return RATING_WORDS[RATING_BASIS[awg]][3]


def bundle_text(bundle: Optional[int]) -> str:
    """How a rating was derated, for the messages: '' for a single wire."""
    if not bundle or bundle <= 1:
        return ""
    if bundle == 2:
        return "derated for the circuit's out-and-back pair running together"
    return f"derated for {bundle} wires in a bundle"


def metres_text(length_m: float) -> str:
    """'1.80 m (5 ft 11 in)'."""
    inches = round(length_m / 0.0254)
    feet, rest = divmod(inches, 12)
    imperial = f"{feet} ft {rest} in" if feet else f"{rest} in"
    return f"{length_m:.2f} m ({imperial})"
