"""The Run mode tab of KITT LINK: which mode KITT is in, the acceptance tests before any run without a
person (D-750), and the emergency stop buttons.

Everything here is for reading. Commissioning, with a person at every run, is the only mode. Normal mode is
shown as LOCKED, always: ``normal_locked`` has no other answer, also when every test is passed and signed.
Only KITT LINK's window may import this module, so that no other program can take the list for a permission.

The acceptance list is kitt/acceptance.toml. A pass is an owner's record, changed by a reviewed pull request
and never on the screen. A pass counts only with state "passed", a date that is not after today, and a
record; without one of them the test is shown as open, with the reason. A damaged file, or an id listed
twice, makes the whole list "not known". A test missing from the file is shown as "not known" too: taking a
test out never makes the list shorter.

The buttons come from services/data/estop_status.json, which a later program writes on the Pi (nothing
writes it today). It is replaced whole at least once a second and counts for 5 s::

    {"version": 1, "mono": 812.4, "boot": "...", "at": "2026-12-25T08:00:00Z", "writer": "...",
     "circuits": {"A": "closed", "B": "open", "H1": "closed", "H2": "closed", "T": "closed", "M": "closed"}}

``mono`` is time.monotonic() and ``boot`` the Linux boot id (kitt_time.boot_id). A circuit is the loop
through its own buttons, listed in CIRCUITS: "closed" when current flows through all of them, "open" when
not. A writer that cannot tell leaves the circuit out. It must not write a relay that also drops for another
reason: the button would then read "pressed" when it is not. Everything but a fresh "closed" is shown as a
stop, as not known or as not built, never as ready.

Nothing here writes a file, opens a device or sends anything. Python 3.11 compatible. Standard library only.
"""

from __future__ import annotations

import datetime as dt
import pathlib
import re
import tomllib
from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

from services.pi_services import link_records as rec

REPO = pathlib.Path(__file__).resolve().parents[2]
ACCEPTANCE_FILE = REPO / "kitt" / "acceptance.toml"
ESTOP_FILE = "estop_status.json"
ESTOP_LIMIT_S = 5.0

OPEN, PASSED, NOT_KNOWN = "open", "passed", "not known"
PROPOSED, DECIDED = "proposed", "decided"
# The tests a list must hold, by id, with the name shown when the file does not give one.
TESTS: Dict[str, str] = {
    "hand-a": "Hand detection, track lift at A",
    "hand-b": "Hand detection, wall lift at B",
    "zones": "Lift zone interlocks, A and B",
    "can": "Can on the track is detected (not designed yet)",
    "silent": "Stop when the computer goes silent",
    "estops": "Emergency stops, ST1 to ST10",
    "relays": "Welded relays and stuck switches, B28 to B34",
    "call": "Operator call, B35 and B36",
}
SIGNATURE_ID, SIGNATURE_NAME = "signature", "Owner's signature"

# (circuit, its buttons as (tag, place)), in the order shown.
CIRCUITS: Tuple[Tuple[str, Tuple[Tuple[str, str], ...]], ...] = (
    ("A", (("ES1", "fridge and track lift"),)),
    ("B", (("ES2a", "wall lift"), ("ES2b", "unloader"))),
    ("H1", (("ES3", "hatch 1"),)),
    ("H2", (("ES4", "hatch 2"),)),
    ("T", (("EST", "track power stop"),)),
    ("M", (("MS1", "master"), ("ES5", "wellness room"), ("MS2", "lounge"), ("ES6", "order station"))),
)
FOOTER = "Indication only. The buttons work by wire, without KITT LINK."
DEMO_HEADING = "DEMO DATA, NOT REAL · "

TEXT_LIMIT = 120
_ID = re.compile(r"[a-z0-9][a-z0-9-]{0,39}")
_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")


@dataclass(frozen=True)
class Item:
    """One acceptance test, or the signature. ``state`` is what counts, not only what the file says;
    ``why`` says why it is not passed when the file is not simply "open"."""

    id: str
    name: str
    basis: str = ""
    state: str = OPEN
    date: str = ""
    record: str = ""
    why: str = ""

    @property
    def passed(self) -> bool:
        return self.state == PASSED


@dataclass(frozen=True)
class Acceptance:
    items: Tuple[Item, ...]
    signature: Item
    status: str = NOT_KNOWN       # PROPOSED, DECIDED or NOT_KNOWN
    problem: str = ""


@dataclass(frozen=True)
class ButtonState:
    tag: str
    place: str
    text: str
    role: str


class _Damaged(ValueError):
    """The acceptance file cannot be trusted; the text says why."""


def _text(value: object, limit: int = TEXT_LIMIT) -> str:
    """``value`` as one line of at most ``limit`` characters; "" when it is not text."""
    if not isinstance(value, str):
        return ""
    line = " ".join("".join(c if c.isprintable() else " " for c in value).split())
    return line if len(line) <= limit else line[:limit - 1].rstrip() + "…"


# -- the acceptance list ----------------------------------------------------------------------------

def _date(value: object) -> Optional[dt.date]:
    """A day written as "YYYY-MM-DD", or as a bare TOML date; anything else is None."""
    if isinstance(value, dt.date) and not isinstance(value, dt.datetime):
        return value
    if isinstance(value, str) and _DATE.fullmatch(value.strip()):
        try:
            return dt.date.fromisoformat(value.strip())
        except ValueError:
            return None
    return None


def _item(row: dict, ident: str, name: str, today: dt.date) -> Item:
    said, day, record = row.get("state"), _date(row.get("date")), _text(row.get("record"))
    state, why = OPEN, ""
    if said == PASSED:
        if day is None:
            why = "marked passed, but without a usable date"
        elif day > today:
            why = "marked passed, but the date is after today"
        elif not record:
            why = "marked passed, but without a record"
        else:
            state = PASSED
    elif said != OPEN:
        why = "the file gives no usable state"
    return Item(ident, name, _text(row.get("basis")), state, day.isoformat() if day else "", record, why)


def _unknown(ident: str, name: str, why: str) -> Item:
    return Item(ident, name, state=NOT_KNOWN, why=why)


def _parse(data: dict, today: dt.date) -> Acceptance:
    if type(data.get("version")) is not int or data["version"] != 1:
        raise _Damaged("unknown format")
    rows = data.get("test", [])
    if not isinstance(rows, list) or not all(isinstance(r, dict) for r in rows):
        raise _Damaged("the tests are not a list of [[test]] tables")
    found: Dict[str, Item] = {}
    for number, row in enumerate(rows, 1):
        ident = row.get("id")
        if not isinstance(ident, str) or not _ID.fullmatch(ident) or ident == SIGNATURE_ID:
            raise _Damaged(f"test {number} has no usable id")
        if ident in found:
            raise _Damaged(f"the id {ident} is listed twice")
        found[ident] = _item(row, ident, _text(row.get("name")) or TESTS.get(ident, ident), today)
    missing = [ident for ident in TESTS if ident not in found]
    items = [found.get(ident) or _unknown(ident, name, "not in the file") for ident, name in TESTS.items()]
    items += [item for ident, item in found.items() if ident not in TESTS]
    signed = data.get("signature")
    signature = (_item(signed, SIGNATURE_ID, SIGNATURE_NAME, today) if isinstance(signed, dict)
                 else _unknown(SIGNATURE_ID, SIGNATURE_NAME, "not in the file"))
    status = data.get("status")
    return Acceptance(tuple(items), signature, status if status in (PROPOSED, DECIDED) else NOT_KNOWN,
                      f"not in the file: {', '.join(missing)}" if missing else "")


def load_acceptance(path: pathlib.Path, today: dt.date) -> Acceptance:
    """The list in ``path`` as it counts on ``today`` (the UTC date). Never raises: a missing or damaged
    file gives the eight tests and the signature as "not known", and ``problem`` says why."""
    path = pathlib.Path(path)
    try:
        return _parse(tomllib.loads(path.read_text(encoding="utf-8-sig")), today)
    except FileNotFoundError:
        problem = "the file is missing"
    except _Damaged as exc:
        problem = str(exc)
    except (OSError, ValueError, RecursionError) as exc:
        problem = f"the file cannot be read ({type(exc).__name__})"
    return Acceptance(tuple(_unknown(ident, name, problem) for ident, name in TESTS.items()),
                      _unknown(SIGNATURE_ID, SIGNATURE_NAME, problem), NOT_KNOWN, problem)


def _tests(number: int, state: str) -> str:
    return f"{number} test{'' if number == 1 else 's'} {state}"


def normal_locked(acc: Acceptance) -> Tuple[bool, str]:
    """(True, why). There is no other answer: this version has no way to unlock normal mode, and a full
    list does not change that."""
    unknown = sum(1 for i in acc.items if i.state == NOT_KNOWN)
    still_open = sum(1 for i in acc.items if not i.passed) - unknown
    parts = []
    if still_open:
        parts.append(_tests(still_open, OPEN))
    if unknown:
        parts.append(_tests(unknown, NOT_KNOWN))
    if not parts:
        parts.append(_tests(len(acc.items), PASSED))
    if acc.signature.state == NOT_KNOWN:
        parts.append("signature not known")
    else:
        parts.append("signed" if acc.signature.passed else "not signed")
    return True, f"This version cannot unlock it. {', '.join(parts)}."


def mode_lines(acc: Acceptance) -> List[Tuple[str, str]]:
    """The top of the page, as (text, role)."""
    lines = [("Commissioning: a person attends every run.", "info"),
             (f"Normal: LOCKED. {normal_locked(acc)[1]}", "bad")]
    if acc.status == PROPOSED:
        lines.append(("The list of tests is proposed, not decided.", "warn"))
    elif acc.status != DECIDED:
        lines.append(("Not known whether the list of tests is decided.", "warn"))
    if acc.problem:
        lines.append((f"kitt/acceptance.toml: {acc.problem}.", "warn"))
    return lines


def acceptance_rows(acc: Acceptance) -> List[Tuple[str, str, str, str, str]]:
    """(name, state, date, record, role) for each test, then for the signature."""
    roles = {PASSED: "good", OPEN: "dim"}
    rows = []
    for item in (*acc.items, acc.signature):
        role = "warn" if item.why else roles.get(item.state, "warn")
        rows.append((item.name, f"{item.state}: {item.why}" if item.why else item.state, item.date, item.record,
                     role))
    return rows


# -- the emergency stop buttons ---------------------------------------------------------------------

def read_estops(data_dir: Optional[pathlib.Path], now: float, boot: Optional[str] = None) -> rec.Record:
    """The buttons' record; ``now`` is time.monotonic(). ``data_dir`` None (replay): no source."""
    if data_dir is None:
        return rec.Record(rec.MISSING, {}, "source not built")
    return rec.read_record(pathlib.Path(data_dir) / ESTOP_FILE, now, ESTOP_LIMIT_S, boot)


def checked(record: rec.Record) -> rec.Record:
    """A record without its circuits says nothing about the buttons: DAMAGED."""
    if record.state in (rec.FRESH, rec.STALE) and not isinstance(record.data.get("circuits"), dict):
        return rec.Record(rec.DAMAGED, {}, "the record lists no circuits")
    return record


def _button_text(record: rec.Record, circuit: str, tags: Tuple[str, ...]) -> Tuple[str, str]:
    if record.state == rec.MISSING:
        return "source not built", "dim"
    if record.state != rec.FRESH:
        return f"not known: {_text(record.why) or 'the record cannot be used'}", "warn"
    circuits = record.data.get("circuits") if isinstance(record.data, dict) else None
    if not isinstance(circuits, dict):
        return "not known: the record lists no circuits", "warn"
    if circuit not in circuits:
        return f"not known: circuit {circuit} is not in the record", "warn"
    value = circuits[circuit]
    if value == "closed":
        return "ready", "good"
    if value == "open":
        pressed = "pressed" if len(tags) == 1 else f"one of {', '.join(tags)}"
        return f"STOP: {pressed}, or a wire is open", "alert"
    return f"not known: circuit {circuit} has an unknown value", "warn"


def estop_states(record: rec.Record) -> List[ButtonState]:
    """Every button with its state. Buttons on one circuit share it: KITT cannot tell which was pressed."""
    out = []
    for circuit, buttons in CIRCUITS:
        text, role = _button_text(record, circuit, tuple(tag for tag, _ in buttons))
        out.extend(ButtonState(tag, place, text, role) for tag, place in buttons)
    return out


def demo_record() -> rec.Record:
    """Made-up buttons for the demo: one shared circuit open, one missing, the others closed. Show it only
    under DEMO_HEADING."""
    return rec.Record(rec.FRESH, {"version": 1, "writer": "demo", "circuits": {
        "A": "closed", "B": "open", "H1": "closed", "T": "closed", "M": "closed"}})
