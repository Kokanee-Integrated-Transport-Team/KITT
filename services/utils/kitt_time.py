"""Shared time helper for KITT (D-357, D-358).

All recorded and scheduled KITT times are UTC. Vancouver time is shown for reference only, at a fixed
UTC-7 (D-358: BC is on permanent daylight time). The offset is fixed on purpose and no tz database is
read (D-357: never assume or look up a zone; the offset is stated).

Display format (D-358), 24-hour clock:
    00:52 UTC (17:52 Vancouver, UTC-7)
and, when the time is not today in UTC or the Vancouver date differs from the UTC date:
    00:52 UTC 2026-12-21 (17:52 Vancouver 2026-12-20, UTC-7)

Records written before the UTC fix are left as they are and shown with OLD_RECORD_NOTE (D-380).
Dense panes show UTC on each line and VANCOUVER_REF in the pane header and tooltip (D-383).
"""

from __future__ import annotations

import logging
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

UTC = timezone.utc
VANCOUVER = timezone(timedelta(hours=-7), "UTC-7")
VANCOUVER_REF = "Vancouver, UTC-7"
OLD_RECORD_NOTE = "(local, old record)"
BOOT_ID_PATH = Path("/proc/sys/kernel/random/boot_id")


def utc_now() -> datetime:
    """Current time as an aware UTC datetime."""
    return datetime.now(UTC)


def _require_aware(dt: datetime, what: str) -> None:
    if dt.tzinfo is None or dt.tzinfo.utcoffset(dt) is None:
        raise ValueError(f"{what}: naive datetime {dt!r} refused; give it a zone")


def iso_utc(dt: datetime) -> str:
    """ISO 8601 in UTC with a trailing Z, for example 2026-12-21T00:52:00Z. Naive input is refused."""
    _require_aware(dt, "iso_utc")
    text = dt.astimezone(UTC).isoformat()
    if not text.endswith("+00:00"):
        raise AssertionError(f"iso_utc: unexpected form {text!r}")
    return text[: -len("+00:00")] + "Z"


def parse_iso_utc(text: str, naive: timezone | None = None) -> datetime:
    """Parse ISO 8601 text and return an aware UTC datetime.

    Text with a Z or an offset is converted to UTC. Text with no zone is refused with ValueError unless
    the caller says how to read it by passing ``naive`` (for example ``naive=UTC`` or ``naive=VANCOUVER``).
    """
    if not isinstance(text, str):
        raise TypeError(f"parse_iso_utc: expected str, got {type(text).__name__}")
    s = text.strip()
    if s.endswith(("Z", "z")):
        s = s[:-1] + "+00:00"
    dt = datetime.fromisoformat(s)
    if dt.tzinfo is None:
        if naive is None:
            raise ValueError(f"parse_iso_utc: {text!r} has no zone; pass naive= to say how to read it")
        dt = dt.replace(tzinfo=naive)
    return dt.astimezone(UTC)


def fmt_ref(dt: datetime, now: datetime | None = None) -> str:
    """D-358 display: UTC first, Vancouver (UTC-7) for reference.

    Both dates are added when ``dt`` is not on today's UTC date (``now``, default utc_now()) or when the
    Vancouver date differs from the UTC date. Naive input is refused.
    """
    _require_aware(dt, "fmt_ref")
    if now is None:
        now = utc_now()
    else:
        _require_aware(now, "fmt_ref now")
    u = dt.astimezone(UTC)
    v = dt.astimezone(VANCOUVER)
    if u.date() != now.astimezone(UTC).date() or v.date() != u.date():
        return f"{u:%H:%M} UTC {u:%Y-%m-%d} ({v:%H:%M} Vancouver {v:%Y-%m-%d}, UTC-7)"
    return f"{u:%H:%M} UTC ({v:%H:%M} Vancouver, UTC-7)"


class UTCFormatter(logging.Formatter):
    """Logging formatter that writes record times in UTC with a trailing Z.

    Without a datefmt the time reads 2026-12-21T00:52:03.123Z. With a datefmt, time.strftime is used on
    the UTC time and the caller is expected to name the zone in the format.
    """

    converter = time.gmtime

    def formatTime(self, record: logging.LogRecord, datefmt: str | None = None) -> str:  # noqa: N802
        if datefmt:
            return time.strftime(datefmt, self.converter(record.created))
        dt = datetime.fromtimestamp(record.created, UTC)
        return dt.strftime("%Y-%m-%dT%H:%M:%S") + f".{int(record.msecs):03d}Z"


def log_to_stderr(level: int | str, fmt: str = "%(asctime)s %(levelname)s %(message)s") -> None:
    """``logging.basicConfig`` for a service, with record times in UTC (UTCFormatter, D-358). Like
    basicConfig, it does nothing if the root logger already has handlers."""
    handler = logging.StreamHandler()
    handler.setFormatter(UTCFormatter(fmt))
    logging.basicConfig(level=level, handlers=[handler])


def boot_id(path: Path | str = BOOT_ID_PATH) -> str | None:
    """The Linux boot id, read from /proc/sys/kernel/random/boot_id. None where the file is absent
    or cannot be read (for example on Windows)."""
    try:
        text = Path(path).read_text(encoding="ascii").strip()
    except OSError:
        return None
    return text or None
