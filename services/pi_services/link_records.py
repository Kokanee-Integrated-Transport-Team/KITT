"""Records and logs another program writes for KITT LINK to show: read, size, version and age (D-358). Reads
only. Everything is read on the window's own thread, so no file is read without a size limit."""
from __future__ import annotations

import json
import math
import os
import pathlib
from dataclasses import dataclass
from typing import Optional, Tuple

from services.utils import kitt_time as kt

MISSING, DAMAGED, STALE, FRESH = "missing", "damaged", "stale", "fresh"
AHEAD_S = 1.0
RECORD_LIMIT = 1_000_000                    # bytes: a larger record is damaged
LOG_LIMIT = 4_000_000                       # bytes: of a longer log only the newest part is read


@dataclass(frozen=True)
class Record:
    state: str
    data: dict
    why: str = ""


def read_tail(path: pathlib.Path, limit: int = LOG_LIMIT) -> Tuple[str, bool]:
    """The newest ``limit`` bytes of a log as whole lines, damaged bytes marked, and whether older lines were left
    out. Raises OSError."""
    with open(path, "rb") as fh:
        start = max(0, fh.seek(0, os.SEEK_END) - limit)
        fh.seek(start)
        data = fh.read(limit)
    if start:
        data = data.partition(b"\n")[2]         # the first line is probably only a part of one
    return data.decode("utf-8", "replace").replace("\r\n", "\n"), start > 0


def read_record(path: pathlib.Path, now: float, limit_s: float, boot: Optional[str] = None) -> Record:
    """``now`` is time.monotonic(). Only FRESH may be shown as the state now."""
    try:
        with open(path, "rb") as fh:
            raw = fh.read(RECORD_LIMIT + 1)
        if len(raw) > RECORD_LIMIT:
            return Record(DAMAGED, {}, "the record is too large")
        data = json.loads(raw.decode("utf-8"))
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
