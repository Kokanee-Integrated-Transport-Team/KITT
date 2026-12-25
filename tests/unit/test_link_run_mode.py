"""Tests for KITT LINK's Run mode tab (services/pi_services/link_run_mode.py): normal mode always locked, the
acceptance list (kitt/acceptance.toml) and what counts as a pass, and the emergency stop buttons in every
state of their record; also link_records.py, which reads that record. Made-up files; no window, no device."""

import ast
import datetime as dt
import json
import pathlib
import tempfile
import unittest

from services.pi_services import link_records as rec
from services.pi_services import link_run_mode as lrm

REPO = pathlib.Path(__file__).resolve().parents[2]
PI = REPO / "services" / "pi_services"
TODAY = dt.date(2026, 12, 25)
NOW, BOOT = 1000.0, "boot-1"
ROLES = {"alert", "bad", "warn", "good", "info", "dim"}
PASS = 'state = "passed"\ndate = "2026-12-24"\nrecord = "bench log 1"\n'
ALL_CLOSED = {c: "closed" for c, _ in lrm.CIRCUITS}


def toml(tests=None, signature='state = "open"\n', status="decided", version="1"):
    """An acceptance file. ``tests``: {id: body}; the eight tests, all open, when None."""
    tests = {ident: 'state = "open"\n' for ident in lrm.TESTS} if tests is None else tests
    rows = "".join(f'[[test]]\nid = "{ident}"\n{body}' for ident, body in tests.items())
    return f'version = {version}\nstatus = "{status}"\n{rows}[signature]\n{signature}'


class Folder(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.dir = pathlib.Path(folder.name)

    def load(self, text, today=TODAY):
        path = self.dir / "acceptance.toml"
        path.write_bytes(text if isinstance(text, bytes) else text.encode("utf-8"))
        return lrm.load_acceptance(path, today)

    def one(self, body, today=TODAY):
        """The first test as loaded with ``body``; the seven others are open."""
        tests = {ident: 'state = "open"\n' for ident in lrm.TESTS}
        tests["hand-a"] = body
        return self.load(toml(tests), today).items[0]

    def record(self, limit=5.0, now=NOW, boot=BOOT, **changes):
        data = {"version": 1, "mono": NOW - 1, "boot": BOOT, "at": "2026-12-25T08:00:00Z", "writer": "test",
                "circuits": dict(ALL_CLOSED)}
        data.update(changes)
        (self.dir / lrm.ESTOP_FILE).write_text(json.dumps(data), encoding="utf-8")
        return lrm.read_estops(self.dir, now, boot)

    def buttons(self, **changes):
        return {b.tag: b for b in lrm.estop_states(self.record(**changes))}


class AcceptanceTests(Folder):
    def test_the_file_in_the_repository(self) -> None:
        # Holds before and after owners record passes: the eight tests are there and no entry is half filled in.
        acc = lrm.load_acceptance(lrm.ACCEPTANCE_FILE, dt.date.max)
        self.assertEqual({i.id: i.name for i in acc.items}, lrm.TESTS)
        self.assertEqual(acc.problem, "")
        self.assertIn(acc.status, (lrm.PROPOSED, lrm.DECIDED))
        self.assertEqual([i.why for i in (*acc.items, acc.signature)], [""] * 9)
        self.assertTrue(all(i.basis for i in acc.items))

    def test_the_first_lines_with_nothing_passed(self) -> None:
        self.assertEqual(lrm.mode_lines(self.load(toml())), [
            ("Commissioning: a person attends every run.", "info"),
            ("Normal: LOCKED. This version cannot unlock it. 8 tests open, not signed.", "bad")])

    def test_a_pass_needs_state_date_and_record(self) -> None:
        item = self.one(PASS)
        self.assertTrue(item.passed)
        self.assertEqual((item.date, item.record, item.why), ("2026-12-24", "bench log 1", ""))
        self.assertTrue(self.one(PASS.replace("2026-12-24", "2026-12-25")).passed)       # today counts
        self.assertTrue(self.one(PASS.replace('"2026-12-24"', "2026-12-24")).passed)     # a bare TOML date
        for body, why in (
                (PASS.replace("2026-12-24", "2026-12-26"), "after today"),
                (PASS.replace("2026-12-24", ""), "usable date"),
                (PASS.replace("2026-12-24", "2026-02-30"), "usable date"),
                (PASS.replace("2026-12-24", "20261224"), "usable date"),
                (PASS.replace("2026-12-24", "2026-W52-4"), "usable date"),
                (PASS.replace('"2026-12-24"', "2026-12-24T08:00:00Z"), "usable date"),
                (PASS.replace('"2026-12-24"', "20261224"), "usable date"),
                (PASS.replace("bench log 1", ""), "without a record"),
                (PASS.replace("bench log 1", "  \\n "), "without a record"),
                (PASS.replace('"bench log 1"', "1"), "without a record"),
                ('state = "passed"\n', "usable date"),
                (PASS.replace('"passed"', '"Passed"'), "no usable state"),
                (PASS.replace('"passed"', "true"), "no usable state"),
                (PASS.replace('"passed"', '["passed"]'), "no usable state"),
                ("", "no usable state")):
            with self.subTest(body=body):
                item = self.one(body)
                self.assertEqual((item.state, item.passed), (lrm.OPEN, False))
                self.assertIn(why, item.why)

    def test_a_clock_set_back_opens_the_tests_again(self) -> None:
        self.assertFalse(self.one(PASS, today=dt.date(1970, 1, 1)).passed)

    def test_the_signature_follows_the_same_rule(self) -> None:
        self.assertTrue(self.load(toml(signature=PASS)).signature.passed)
        self.assertFalse(self.load(toml(signature=PASS.replace("2026-12-24", "2027-01-01"))).signature.passed)
        self.assertFalse(self.load(toml(signature=PASS.replace("bench log 1", ""))).signature.passed)
        unsigned = self.load(toml().split("[signature]")[0])
        self.assertEqual(unsigned.signature.state, lrm.NOT_KNOWN)
        self.assertIn("signature not known", lrm.normal_locked(unsigned)[1])
        self.assertIn("signature not known", lrm.normal_locked(self.load("signature = 1\n" + toml().split(
            "[signature]")[0]))[1])

    def test_a_damaged_file_makes_everything_not_known(self) -> None:
        twice = toml({"hand-a": PASS}).replace("[signature]", f'[[test]]\nid = "hand-a"\n{PASS}[signature]')
        passed = toml({ident: PASS for ident in lrm.TESTS}, PASS)
        for text in ("", "not toml [", b"\xff\xfe\x00", b"\x00" * 50, passed[:-3], twice,
                     passed.replace("version = 1", "version = 2"), passed.replace("version = 1", "version = true"),
                     passed.replace("version = 1", "version = 1.0"), passed.replace("version = 1\n", ""),
                     passed.replace('id = "zones"\n', ""), passed.replace('id = "zones"', "id = 7"),
                     passed.replace('id = "zones"', 'id = "Zones "'), passed.replace('id = "zones"', 'id = "signature"'),
                     "version = 1\ntest = 3\n", "version = 1\ntest = [1, 2]\n", 'version = 1\n[test]\nid = "zones"\n',
                     "version = " + "9" * 5000, "a = " + "[" * 5000):
            with self.subTest(text=text[:40]):
                acc = self.load(text)
                self.assertEqual({i.state for i in (*acc.items, acc.signature)}, {lrm.NOT_KNOWN})
                self.assertEqual([i.id for i in acc.items], list(lrm.TESTS))
                self.assertTrue(acc.problem)
                self.assertEqual(lrm.normal_locked(acc),
                                 (True, "This version cannot unlock it. 8 tests not known, signature not known."))
                self.assertEqual({row[4] for row in lrm.acceptance_rows(acc)}, {"warn"})

    def test_a_missing_file_or_a_folder(self) -> None:
        for path, why in ((self.dir / "none.toml", "missing"), (self.dir, "cannot be read")):
            acc = lrm.load_acceptance(path, TODAY)
            self.assertIn(why, acc.problem)
            self.assertFalse(any(i.passed for i in acc.items))

    def test_a_test_taken_out_is_still_shown(self) -> None:
        acc = self.load(toml({ident: PASS for ident in lrm.TESTS if ident != "can"}, PASS))
        self.assertEqual(len(acc.items), 8)
        self.assertEqual(next(i for i in acc.items if i.id == "can").state, lrm.NOT_KNOWN)
        self.assertEqual(lrm.normal_locked(acc), (True, "This version cannot unlock it. 1 test not known, signed."))
        self.assertIn(("kitt/acceptance.toml: not in the file: can.", "warn"), lrm.mode_lines(acc))
        none = self.load(toml({}))
        self.assertEqual([i.state for i in none.items], [lrm.NOT_KNOWN] * 8)

    def test_more_tests_and_long_names(self) -> None:
        tests = {ident: PASS for ident in lrm.TESTS}
        tests.update({f"extra-{n}": 'state = "open"\nname = "' + "long\\n\\u202e<b>&" * 500 + '"\n' for n in range(24)})
        acc = self.load(toml(tests, PASS))
        self.assertEqual(len(acc.items), 32)
        self.assertEqual(lrm.normal_locked(acc)[1], "This version cannot unlock it. 24 tests open, signed.")
        for item in acc.items:
            self.assertLessEqual(len(item.name), lrm.TEXT_LIMIT)
            self.assertTrue(item.name.isprintable())

    def test_status_is_not_guessed(self) -> None:
        for status, text in (("proposed", "proposed, not decided"), ("done", "Not known whether"), ("", "Not known whether")):
            lines = lrm.mode_lines(self.load(toml(status=status)))
            self.assertIn(text, lines[2][0])
            self.assertEqual(lines[2][1], "warn")
        self.assertEqual(len(lrm.mode_lines(self.load(toml(status="decided")))), 2)

    def test_rows(self) -> None:
        tests = {ident: 'state = "open"\n' for ident in lrm.TESTS}
        tests["hand-a"], tests["hand-b"] = PASS, PASS.replace("2026-12-24", "2027-01-01")
        rows = lrm.acceptance_rows(self.load(toml(tests)))
        self.assertEqual(rows[0], ("Hand detection, track lift at A", "passed", "2026-12-24", "bench log 1", "good"))
        self.assertEqual(rows[1][1:3], ("open: marked passed, but the date is after today", "2027-01-01"))
        self.assertEqual(rows[1][4], "warn")
        self.assertEqual(rows[2][1:], ("open", "", "", "dim"))
        self.assertEqual((rows[-1][0], len(rows)), ("Owner's signature", 9))


class LockedTests(Folder):
    def test_locked_also_when_everything_is_passed_and_signed(self) -> None:
        acc = self.load(toml({ident: PASS for ident in lrm.TESTS}, PASS))
        self.assertTrue(all(i.passed for i in (*acc.items, acc.signature)))
        self.assertEqual(lrm.normal_locked(acc), (True, "This version cannot unlock it. 8 tests passed, signed."))
        self.assertIn(("Normal: LOCKED. This version cannot unlock it. 8 tests passed, signed.", "bad"),
                      lrm.mode_lines(acc))

    def test_no_other_answer_is_in_the_code(self) -> None:
        tree = ast.parse((PI / "link_run_mode.py").read_text(encoding="utf-8"))
        fn = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == "normal_locked")
        returns = [n.value for n in ast.walk(fn) if isinstance(n, ast.Return)]
        self.assertEqual(len(returns), 1)
        self.assertIs(ast.literal_eval(returns[0].elts[0]), True)

    def test_only_the_window_imports_it(self) -> None:
        allowed = {"link_run_mode.py", "link_run_mode_gui.py", "link_monitor_gui.py"}
        for path in (REPO / "services").rglob("*.py"):
            if path.name not in allowed:
                self.assertNotIn("link_run_mode", path.read_text(encoding="utf-8"), path.name)

    def test_the_page_has_nothing_to_press(self) -> None:
        source = (PI / "link_run_mode_gui.py").read_text(encoding="utf-8")
        for name in ("Button(", "Switch(", "Entry(", "Combo", "connect("):
            self.assertNotIn(name, source)


class ButtonTests(Folder):
    TAGS = ["ES1", "ES2a", "ES2b", "ES3", "ES4", "EST", "MS1", "ES5", "MS2", "ES6"]

    def assert_none_ready(self, buttons, role="warn", start="not known: "):
        self.assertEqual([b.tag for b in buttons], self.TAGS)
        for b in buttons:
            self.assertEqual(b.role, role, b)
            self.assertTrue(b.text.startswith(start), b)
            self.assertLessEqual(len(b.text), lrm.TEXT_LIMIT + 20)

    def test_fresh(self) -> None:
        buttons = self.buttons()
        self.assertEqual(list(buttons), self.TAGS)
        self.assertEqual({(b.text, b.role) for b in buttons.values()}, {("ready", "good")})

    def test_open(self) -> None:
        buttons = self.buttons(circuits={**ALL_CLOSED, "A": "open", "B": "open"})
        self.assertEqual((buttons["ES1"].text, buttons["ES1"].role), ("STOP: pressed, or a wire is open", "alert"))
        for tag in ("ES2a", "ES2b"):
            self.assertEqual((buttons[tag].text, buttons[tag].role),
                             ("STOP: one of ES2a, ES2b, or a wire is open", "alert"))
        self.assertEqual(buttons["ES3"].text, "ready")
        self.assertIn("one of MS1, ES5, MS2, ES6,", self.buttons(circuits={"M": "open"})["MS2"].text)

    def test_a_missing_circuit_or_strange_value_is_never_ready(self) -> None:
        for circuit, buttons in lrm.CIRCUITS:
            shown = self.buttons(circuits={c: v for c, v in ALL_CLOSED.items() if c != circuit})
            for tag, _ in buttons:
                self.assertEqual(shown[tag].role, "warn")
                self.assertIn("not in the record", shown[tag].text)
        for value in (None, True, 1, "", "CLOSED", "closed ", "ok", ["closed"], {"closed": 1}):
            with self.subTest(value=value):
                b = self.buttons(circuits={**ALL_CLOSED, "T": value})["EST"]
                self.assertEqual((b.text, b.role), ("not known: circuit T has an unknown value", "warn"))
        for circuits in (None, [], "closed", 1):
            self.assert_none_ready(lrm.estop_states(self.record(circuits=circuits)))
        self.assert_none_ready(lrm.estop_states(self.record(circuits={})))

    def test_missing_is_not_built(self) -> None:
        for data_dir in (self.dir, self.dir / "none", None):
            record = lrm.read_estops(data_dir, NOW, BOOT)
            self.assertEqual(record.state, rec.MISSING)
            self.assert_none_ready(lrm.estop_states(record), "dim", "source not built")

    def test_old_ahead_other_start_or_no_time(self) -> None:
        for changes in ({"now": NOW + 4.5}, {"now": NOW - 3}, {"boot": "boot-2"}, {"mono": None}, {"mono": True},
                        {"mono": "999"}, {"mono": float("nan")}, {"mono": float("-inf")}, {"mono": -1e308},
                        {"mono": 10 ** 400}):                      # too large for a float
            with self.subTest(changes=changes):
                record = self.record(**changes)
                self.assertEqual(record.state, rec.STALE)
                self.assert_none_ready(lrm.estop_states(record))
        self.assertEqual(self.record(now=NOW + 4).state, rec.FRESH)                      # 5 s old: the limit

    def test_damaged(self) -> None:
        path = self.dir / lrm.ESTOP_FILE
        good = json.dumps({"version": 1, "mono": NOW, "boot": BOOT, "circuits": ALL_CLOSED})
        for raw in (b"", b"{", b"\xff\xfe", b"null", b"[]", b'"closed"', b"[" * 100000, good[:-1].encode(),
                    good.replace('"version": 1', '"version": 2').encode(),
                    good.replace('"version": 1', '"version": true').encode(),
                    good.replace("1000.0", "9" * 5000).encode()):
            with self.subTest(raw=raw[:30]):
                path.write_bytes(raw)
                record = lrm.read_estops(self.dir, NOW, BOOT)
                self.assertEqual(record.state, rec.DAMAGED)
                self.assert_none_ready(lrm.estop_states(record))

    def test_a_record_of_no_known_state(self) -> None:
        for state in ("", "ok", None):
            self.assert_none_ready(lrm.estop_states(rec.Record(state, {"circuits": ALL_CLOSED})))
        self.assert_none_ready(lrm.estop_states(rec.Record(rec.FRESH, None)))

    def test_demo(self) -> None:
        roles = [b.role for b in lrm.estop_states(lrm.demo_record())]
        self.assertEqual(set(roles), {"good", "alert", "warn"})
        self.assertTrue(lrm.DEMO_HEADING.startswith("DEMO DATA, NOT REAL"))


class RecordTests(Folder):
    """link_records.read_record itself (the stop status record of the Alarms tab uses it too)."""

    def read(self, now=NOW, limit=10.0, boot=BOOT, **changes):
        data = {"version": 1, "mono": NOW, "boot": BOOT, "note": "kept"}
        data.update(changes)
        path = self.dir / "record.json"
        path.write_text(json.dumps(data), encoding="utf-8")
        return rec.read_record(path, now, limit, boot)

    def test_states(self) -> None:
        self.assertEqual((self.read().state, self.read().why, self.read().data["note"]), (rec.FRESH, "", "kept"))
        self.assertEqual(self.read(now=NOW + 10).state, rec.FRESH)
        self.assertEqual(self.read(now=NOW + 10.1).state, rec.STALE)
        self.assertEqual(self.read(now=NOW - 1).state, rec.FRESH)
        self.assertEqual(self.read(now=NOW - 1.1).why, "the record is dated ahead")
        self.assertIn("another start", self.read(boot="boot-2").why)
        self.assertEqual(self.read(version=2).state, rec.DAMAGED)
        self.assertEqual(rec.read_record(self.dir / "none.json", NOW, 10.0, BOOT).state, rec.MISSING)
        self.assertEqual(rec.read_record(self.dir, NOW, 10.0, BOOT).state, rec.DAMAGED)

    def test_a_file_is_never_read_without_a_limit(self) -> None:
        path = self.dir / "big.json"
        path.write_text('{"version": 1, "x": "' + "y" * rec.RECORD_LIMIT + '"}', encoding="utf-8")
        found = rec.read_record(path, NOW, 10.0, BOOT)
        self.assertEqual((found.state, found.why), (rec.DAMAGED, "the record is too large"))
        path.write_bytes(b"one\r\ntwo \xff\nthree\n")
        self.assertEqual(rec.read_tail(path), ("one\ntwo \ufffd\nthree\n", False))
        self.assertEqual(rec.read_tail(path, 9), ("three\n", True))       # whole lines only
        self.assertEqual(rec.read_tail(path, 3), ("", True))

    def test_a_record_without_its_circuits_is_damaged(self) -> None:
        for circuits, wanted in (({}, rec.FRESH), (None, rec.DAMAGED), ([], rec.DAMAGED)):
            self.assertEqual(lrm.checked(rec.Record(rec.FRESH, {"circuits": circuits})).state, wanted)
        self.assertEqual(lrm.checked(rec.Record(rec.MISSING, {})).state, rec.MISSING)

    def test_an_old_record_keeps_its_data_for_last_known(self) -> None:
        self.assertEqual(self.read(now=NOW + 60).data["note"], "kept")

    def test_the_wall_clock_does_not_matter(self) -> None:
        for at in ("1970-01-01T00:00:00Z", "2099-01-01T00:00:00Z", None, 7):
            self.assertEqual(self.read(at=at).state, rec.FRESH)


class TextTests(Folder):
    def test_words_and_roles(self) -> None:
        accs = [lrm.load_acceptance(lrm.ACCEPTANCE_FILE, TODAY), self.load(""), self.load(toml({}))]
        texts = [pair for acc in accs for pair in lrm.mode_lines(acc)]
        texts += [(row[1], row[4]) for acc in accs for row in lrm.acceptance_rows(acc)]
        for record in (self.record(), self.record(circuits={}), self.record(now=NOW + 60), lrm.demo_record(),
                       lrm.read_estops(None, NOW)):
            texts += [(b.text, b.role) for b in lrm.estop_states(record)]
        for text, role in texts + [(lrm.FOOTER, "dim"), (lrm.DEMO_HEADING, "dim")]:
            self.assertIn(role, ROLES)
            self.assertNotRegex(text, "[!\u2013\u2014]")
            self.assertNotRegex(text.lower(), r"\b(ok|clear|accepted|unlocked)\b")


if __name__ == "__main__":
    unittest.main()
