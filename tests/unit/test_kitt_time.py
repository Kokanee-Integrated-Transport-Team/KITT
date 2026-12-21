"""Tests for services/utils/kitt_time.py, the shared UTC time helper (D-357, D-358)."""

from __future__ import annotations

import logging
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

from services.utils import kitt_time as kt

UTC = timezone.utc


class Constants(unittest.TestCase):
    def test_vancouver_is_fixed_utc_minus_7(self) -> None:
        self.assertEqual(kt.VANCOUVER.utcoffset(None), timedelta(hours=-7))
        # Same offset in winter and summer: no tz database, no daylight saving (D-357, D-358).
        for month in (1, 7):
            self.assertEqual(datetime(2026, month, 1, tzinfo=kt.VANCOUVER).utcoffset(), timedelta(hours=-7))

    def test_notes(self) -> None:
        self.assertEqual(kt.OLD_RECORD_NOTE, "(local, old record)")
        self.assertEqual(kt.VANCOUVER_REF, "Vancouver, UTC-7")


class UtcNow(unittest.TestCase):
    def test_aware_utc(self) -> None:
        now = kt.utc_now()
        self.assertIsNotNone(now.tzinfo)
        self.assertEqual(now.utcoffset(), timedelta(0))


class IsoUtc(unittest.TestCase):
    def test_trailing_z(self) -> None:
        self.assertEqual(kt.iso_utc(datetime(2026, 12, 21, 0, 52, tzinfo=UTC)), "2026-12-21T00:52:00Z")

    def test_converts_offset_to_utc(self) -> None:
        dt = datetime(2026, 12, 20, 17, 52, tzinfo=kt.VANCOUVER)
        self.assertEqual(kt.iso_utc(dt), "2026-12-21T00:52:00Z")

    def test_keeps_microseconds(self) -> None:
        dt = datetime(2026, 12, 21, 0, 52, 3, 120000, tzinfo=UTC)
        self.assertEqual(kt.iso_utc(dt), "2026-12-21T00:52:03.120000Z")

    def test_refuses_naive(self) -> None:
        with self.assertRaises(ValueError):
            kt.iso_utc(datetime(2026, 12, 21, 0, 52))


class ParseIsoUtc(unittest.TestCase):
    def test_z(self) -> None:
        dt = kt.parse_iso_utc("2026-12-21T00:52:00Z")
        self.assertEqual(dt, datetime(2026, 12, 21, 0, 52, tzinfo=UTC))
        self.assertEqual(dt.utcoffset(), timedelta(0))

    def test_offset_converted(self) -> None:
        dt = kt.parse_iso_utc("2026-12-20T17:52:00-07:00")
        self.assertEqual(dt, datetime(2026, 12, 21, 0, 52, tzinfo=UTC))
        self.assertEqual(dt.utcoffset(), timedelta(0))

    def test_round_trip(self) -> None:
        dt = datetime(2026, 12, 21, 0, 52, 3, 5, tzinfo=UTC)
        self.assertEqual(kt.parse_iso_utc(kt.iso_utc(dt)), dt)

    def test_refuses_naive_by_default(self) -> None:
        with self.assertRaises(ValueError):
            kt.parse_iso_utc("2026-12-21T00:52:00")

    def test_naive_read_as_caller_says(self) -> None:
        self.assertEqual(
            kt.parse_iso_utc("2026-12-21T00:52:00", naive=UTC), datetime(2026, 12, 21, 0, 52, tzinfo=UTC)
        )
        self.assertEqual(
            kt.parse_iso_utc("2026-12-20T17:52:00", naive=kt.VANCOUVER),
            datetime(2026, 12, 21, 0, 52, tzinfo=UTC),
        )

    def test_naive_argument_ignored_when_text_has_zone(self) -> None:
        dt = kt.parse_iso_utc("2026-12-21T00:52:00Z", naive=kt.VANCOUVER)
        self.assertEqual(dt, datetime(2026, 12, 21, 0, 52, tzinfo=UTC))

    def test_bad_text(self) -> None:
        with self.assertRaises(ValueError):
            kt.parse_iso_utc("not a time")
        with self.assertRaises(TypeError):
            kt.parse_iso_utc(12345)  # type: ignore[arg-type]


class FmtRef(unittest.TestCase):
    def test_same_day_both_zones(self) -> None:
        dt = datetime(2026, 12, 21, 20, 52, tzinfo=UTC)
        now = datetime(2026, 12, 21, 22, 0, tzinfo=UTC)
        self.assertEqual(kt.fmt_ref(dt, now), "20:52 UTC (13:52 Vancouver, UTC-7)")

    def test_vancouver_date_differs(self) -> None:
        dt = datetime(2026, 12, 21, 0, 52, tzinfo=UTC)
        now = datetime(2026, 12, 21, 1, 0, tzinfo=UTC)
        self.assertEqual(kt.fmt_ref(dt, now), "00:52 UTC 2026-12-21 (17:52 Vancouver 2026-12-20, UTC-7)")

    def test_not_today_in_utc(self) -> None:
        dt = datetime(2026, 12, 19, 20, 52, tzinfo=UTC)
        now = datetime(2026, 12, 21, 22, 0, tzinfo=UTC)
        self.assertEqual(kt.fmt_ref(dt, now), "20:52 UTC 2026-12-19 (13:52 Vancouver 2026-12-19, UTC-7)")

    def test_brief_example_without_date(self) -> None:
        # "00:52 UTC (17:52 Vancouver, UTC-7)" without dates needs the same calendar date in both zones,
        # which 00:52 UTC never has; the short form is checked at 07:52 UTC, the first such minute.
        dt = datetime(2026, 12, 21, 7, 52, tzinfo=UTC)
        self.assertEqual(kt.fmt_ref(dt, dt), "07:52 UTC (00:52 Vancouver, UTC-7)")

    def test_input_in_other_zone(self) -> None:
        dt = datetime(2026, 12, 21, 13, 52, tzinfo=kt.VANCOUVER)
        now = datetime(2026, 12, 21, 21, 0, tzinfo=UTC)
        self.assertEqual(kt.fmt_ref(dt, now), "20:52 UTC (13:52 Vancouver, UTC-7)")

    def test_default_now(self) -> None:
        text = kt.fmt_ref(kt.utc_now())
        self.assertIn(" UTC", text)
        self.assertTrue(text.endswith("UTC-7)"))

    def test_24_hour_clock(self) -> None:
        dt = datetime(2026, 12, 21, 23, 5, tzinfo=UTC)
        self.assertEqual(kt.fmt_ref(dt, dt), "23:05 UTC (16:05 Vancouver, UTC-7)")

    def test_refuses_naive(self) -> None:
        with self.assertRaises(ValueError):
            kt.fmt_ref(datetime(2026, 12, 21, 0, 52))
        with self.assertRaises(ValueError):
            kt.fmt_ref(datetime(2026, 12, 21, 0, 52, tzinfo=UTC), now=datetime(2026, 12, 21, 1, 0))


class Formatter(unittest.TestCase):
    def _record(self, created: float) -> logging.LogRecord:
        rec = logging.LogRecord("kitt", logging.INFO, __file__, 1, "hello", None, None)
        rec.created = created
        rec.msecs = (created - int(created)) * 1000
        return rec

    def test_default_time_is_utc_z(self) -> None:
        created = datetime(2026, 12, 21, 0, 52, 3, 125000, tzinfo=UTC).timestamp()
        fmt = kt.UTCFormatter("%(asctime)s %(message)s")
        self.assertEqual(fmt.format(self._record(created)), "2026-12-21T00:52:03.125Z hello")

    def test_datefmt_uses_utc(self) -> None:
        created = datetime(2026, 12, 21, 0, 52, 3, tzinfo=UTC).timestamp()
        fmt = kt.UTCFormatter("%(asctime)s %(message)s", datefmt="%Y-%m-%d %H:%M:%S UTC")
        self.assertEqual(fmt.format(self._record(created)), "2026-12-21 00:52:03 UTC hello")


class BootId(unittest.TestCase):
    def test_absent_file_gives_none(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            self.assertIsNone(kt.boot_id(Path(d) / "no_such_file"))

    def test_reads_and_strips(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "boot_id"
            p.write_text("0f1e2d3c-4b5a-6978-8796-a5b4c3d2e1f0\n", encoding="ascii")
            self.assertEqual(kt.boot_id(p), "0f1e2d3c-4b5a-6978-8796-a5b4c3d2e1f0")

    def test_empty_file_gives_none(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "boot_id"
            p.write_text("", encoding="ascii")
            self.assertIsNone(kt.boot_id(p))

    def test_default_path(self) -> None:
        self.assertEqual(str(kt.BOOT_ID_PATH).replace("\\", "/"), "/proc/sys/kernel/random/boot_id")
        result = kt.boot_id()
        self.assertTrue(result is None or isinstance(result, str))


if __name__ == "__main__":
    unittest.main()


class LogToStderrTests(unittest.TestCase):
    """UL2 (audit row 38): services log record times in UTC through kt.log_to_stderr."""

    def setUp(self) -> None:
        self.root = logging.getLogger()
        self.saved = (self.root.handlers[:], self.root.level)
        self.root.handlers.clear()

    def tearDown(self) -> None:
        self.root.handlers[:], level = self.saved
        self.root.setLevel(level)

    def test_the_root_handler_formats_in_utc(self) -> None:
        kt.log_to_stderr(logging.INFO, "%(asctime)s %(message)s")
        (handler,) = self.root.handlers
        self.assertIsInstance(handler.formatter, kt.UTCFormatter)
        self.assertEqual(self.root.level, logging.INFO)
        record = logging.LogRecord("t", logging.INFO, __file__, 1, "hello", None, None)
        record.created = 0.0
        self.assertTrue(handler.format(record).startswith("1970-01-01T00:00:00"))
        self.assertIn("Z hello", handler.format(record))

    def test_it_leaves_existing_handlers_alone(self) -> None:
        existing = logging.NullHandler()
        self.root.addHandler(existing)
        kt.log_to_stderr(logging.INFO)
        self.assertEqual(self.root.handlers, [existing])
