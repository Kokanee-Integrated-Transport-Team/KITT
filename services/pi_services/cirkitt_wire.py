"""Copper wire facts for cirKITT Designer's checks: gauge, diameter, resistance and ampacity.

Sources (docs/cirkitt-designer.md section 2.9):

- Diameter: the AWG definition, d = 0.127 mm x 92 ** ((36 - n) / 39).
- Resistance: annealed copper at 20 degC (1.724e-8 ohm m) over that diameter. Matches the
  "length-specific resistance" column of https://en.wikipedia.org/wiki/American_wire_gauge.
- Ampacity: two ratings per gauge, whose meaning depends on the gauge (RATING_BASIS):
  - 10 to 14 AWG: the 60 degC and 75 degC columns of the Wikipedia AWG table, read 2026-12-11 (its
    footnote: NFPA 70, NEC 2014, Table 310.15(B)(16): up to three conductors with load current in a
    raceway, cable or earth, 30 degC ambient).
  - 16 and 18 AWG: the same Wikipedia table, whose footnote gives "Reference Data for Engineers" Table 11
    (single unbundled wire in equipment); NEC 310.16 has no 60 or 75 degC value for them. That book
    was not read: UNVERIFIED.
  - 22 to 28 AWG: "Recommended current ratings (continuous duty) for electronic equipment and chassis
    wiring", Table 10, columns "Wiring Confined" and "Wiring in free air", as reproduced in the IEEE
    802.3af contribution vaden_1_1100.pdf, p.3 (https://www.ieee802.org/3/af/public/nov00/vaden_1_1100.pdf,
    read 2026-12-22). The table's stated basis: PVC insulation, 105 degC maximum conductor temperature,
    60 degC ambient around the wire, a 45 degC rise (40 degC for wires thinner than 22 AWG). "Confined"
    means 15 or more wires in a bundle, their load currents summing to no more than 20 % of the bundle's
    confined total; smaller bundles may be rated up toward the single-wire value. That abbreviated
    table stops at 22 AWG.
  - 20 and 30 AWG: no primary source read (the values are the Wikipedia table's): UNVERIFIED.
- Bundle derating:
  - 10 to 14 AWG (the NEC rows): NEC's adjustment factors for more than three conductors with load
    current together: 4 to 6 wires 80%, 7 to 9 wires 70%, 10 to 20 wires 50% (NEC 2020 310.15(C)(1);
    NEC 2014 310.15(B)(3)(a)). Up to three: none, as the NEC values already cover them.
  - Other rows: MIL-W-5088 as quoted in a secondary source (unconfirmed): 2 wires 94%, 3 wires 89%,
    4 wires 83%, 5 or more 76%.
- Small-conductor overcurrent ceilings (check_fuse): NEC 240.4(D): 18 AWG 7 A, 16 AWG 10 A, 14 AWG 15 A,
  12 AWG 20 A, 10 AWG 30 A.
- The NEC values are a US reference. In British Columbia the Canadian Electrical Code governs
  installations; whether its values differ was not checked: UNVERIFIED. The NEC text itself was not
  read for this module; the values are as cited in review/pr242-review-2026-12-22.md.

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
RATING_BASIS: Dict[int, str] = {10: NEC, 12: NEC, 14: NEC, 16: UNVERIFIED, 18: UNVERIFIED, 20: UNVERIFIED,
                                22: CHASSIS, 24: CHASSIS, 26: CHASSIS, 28: CHASSIS, 30: UNVERIFIED}
# basis -> (lower rating's label, higher rating's label, the lower rating, the higher rating)
RATING_WORDS: Dict[str, Tuple[str, str, str, str]] = {
    NEC: ("at 60 degC", "at 75 degC", "the 60 degC rating", "the 75 degC rating"),
    CHASSIS: ("confined", "in free air", "the confined rating", "the free-air rating"),
    UNVERIFIED: ("as the lower rating", "as the higher rating, source UNVERIFIED", "the lower rating",
                 "the higher rating"),
}
GAUGES = tuple(sorted(AMPACITY))
# Wires in one bundle or cable -> share of the single-wire rating allowed (MIL-W-5088, secondary source).
BUNDLE_DERATING = {1: 1.0, 2: 0.94, 3: 0.89, 4: 0.83, 5: 0.76}
# NEC adjustment factors for the NEC rows: (most wires together, share allowed), in order.
NEC_ADJUST = ((3, 1.0), (6, 0.80), (9, 0.70), (20, 0.50))
# NEC 240.4(D): the largest overcurrent device for small conductors, amps.
NEC_FUSE_MAX: Dict[int, float] = {18: 7.0, 16: 10.0, 14: 15.0, 12: 20.0, 10: 30.0}


def diameter_mm(awg: int) -> float:
    return 0.127 * 92 ** ((36 - awg) / 39)


def area_mm2(awg: int) -> float:
    return math.pi * diameter_mm(awg) ** 2 / 4


def gauge_text(awg: int) -> str:
    """'16 AWG (1.3 mm\u00b2)'."""
    area = area_mm2(awg)
    return f"{awg} AWG ({area:.1f} mm\u00b2)" if area >= 1 else f"{awg} AWG ({area:.2f} mm\u00b2)"


def ohm_per_m(awg: int, temp_c: float = 20.0) -> float:
    """Resistance of one metre of solid copper of this gauge."""
    area_m2 = math.pi * (diameter_mm(awg) / 1000) ** 2 / 4
    return COPPER_OHM_M / area_m2 * (1 + COPPER_TEMPCO * (temp_c - 20.0))


def derating(bundle: Optional[int]) -> float:
    if not bundle or bundle <= 1:
        return 1.0
    return BUNDLE_DERATING[min(bundle, 5)]


def wires_together(bundle: Optional[int]) -> int:
    """Wires with load current run together: the count recorded, and never fewer than a circuit's own
    out-and-back pair (a single conductor is one half of a pair)."""
    return max(bundle or 2, 2)


def factor(awg: int, bundle: Optional[int] = None) -> float:
    """The share of the single-wire rating allowed. More than 2 wires together: the bundle derating. A
    circuit's own pair alone: none for the NEC and chassis rows (their values already allow for it), and
    the 2-wire derating for an UNVERIFIED row, since nothing shows a pair rating for it (D-001)."""
    n = wires_together(bundle)
    if RATING_BASIS[awg] == NEC:
        for most, share in NEC_ADJUST:
            if n <= most:
                return share
        return NEC_ADJUST[-1][1]        # more than 20: NEC's next steps are lower still; 50% is optimistic
    if n > 2:
        return derating(n)
    return derating(2) if RATING_BASIS[awg] == UNVERIFIED else 1.0


def ampacity(awg: int, bundle: Optional[int] = None) -> Tuple[float, float]:
    """(lower, higher) current ratings for this gauge (RATING_BASIS says what they are), derated by
    ``factor``: ``bundle`` counts every wire with load current run together, the circuit's own
    out-and-back pair included. The NEC values already cover up to three conductors and the chassis
    table's confined value assumes 15 or more, so a pair alone is derated only on an UNVERIFIED row."""
    low, high = AMPACITY[awg]
    k = factor(awg, bundle)
    return low * k, high * k


def rating_text(awg: int, low: float, high: float) -> str:
    """'rated 5.00 A confined, 7.00 A in free air' (RATING_BASIS and the module docstring say what the
    two ratings assume)."""
    words = RATING_WORDS[RATING_BASIS[awg]]
    return f"rated {low:.2f} A {words[0]}, {high:.2f} A {words[1]}"


def lower_rating(awg: int) -> str:
    return RATING_WORDS[RATING_BASIS[awg]][2]


def higher_rating(awg: int) -> str:
    return RATING_WORDS[RATING_BASIS[awg]][3]


def bundle_text(awg: int, bundle: Optional[int]) -> str:
    """How a rating was derated, for the messages: '' when it was not."""
    n = wires_together(bundle)
    if RATING_BASIS[awg] == NEC:
        return f"derated to {factor(awg, bundle):.0%} for {n} wires run together (NEC)" if n > 3 else ""
    if n > 2:
        return f"derated for {n} wires run together"
    if RATING_BASIS[awg] == UNVERIFIED:
        return f"derated to {derating(2):.0%} for the circuit's own pair, as the rating is UNVERIFIED"
    return ""


def metres_text(length_m: float) -> str:
    """'1.80 m (5 ft 11 in)'."""
    inches = round(length_m / 0.0254)
    feet, rest = divmod(inches, 12)
    imperial = f"{feet} ft {rest} in" if feet else f"{rest} in"
    return f"{length_m:.2f} m ({imperial})"
