"""Records another program writes for KITT LINK to show: read, version and age (D-358). Reads only."""
from __future__ import annotations

import json
import math
import pathlib
from dataclasses import dataclass
from typing import Optional

from services.utils import kitt_time as kt

MISSING, DAMAGED, STALE, FRESH = "missing", "damaged", "stale", "fresh"
AHEAD_S = 1.0


@dataclass(frozen=True)
class Record:
    state: str
    data: dict
    why: str = ""


def read_record(path: pathlib.Path, now: float, limit_s: float, boot: Optional[str] = None) -> Record:
    """``now`` is time.monotonic(). Only FRESH may be shown as the state now."""
    try:
        data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return Record(MISSING, {}, "source not built")
    except (OSError, ValueError, RecursionError) as exc:
        return Record(DAMAGED, {}, f"the record cannot be read ({type(exc).__name__})")
    if not isinstance(data, dict) or type(data.get("version")) is not int or data["version"] != 1:
        return Record(DAMAGED, {}, "the record has an unknown format")
    mono, here = data.get("mono"), boot or kt.boot_id()
    try:
        usable = type(mono) in (int, float) and math.isfinite(mono)
    except OverflowError:                       # a whole number too large for a float
        usable = False
    if not usable:
        return Record(STALE, data, "the record has no usable time")
    if here is None or data.get("boot") != here:
        return Record(STALE, data, "the record is from another start of the computer")
    age = now - mono
    if age < -AHEAD_S:
        return Record(STALE, data, "the record is dated ahead")
    if age > limit_s:
        return Record(STALE, data, f"last record {age:.0f} s ago")
    return Record(FRESH, data)
