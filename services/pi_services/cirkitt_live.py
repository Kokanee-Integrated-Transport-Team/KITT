"""cirKITT Designer's LIVE panel (docs/cirkitt-designer.md 5.5): the wiring coloured by what KITT LINK
already hears. READ ONLY.

LIVE reads KITT LINK's own in-memory state (link_monitor.MonitorState: the CSB1 tap and usbmon, the
mega_feed lines such as OCC and READY), through link_system.live_health and its SensorBook. It opens
no device, sends nothing to a board, and adds no traffic: it only looks at what is already there.

- **Parts**: a placed system device gets that device's health (OK, stale, FAULT, no report yet, not
  watched), as on the System page; a wiring-only item (a gapped rail) is "not watched".
- **Wires**: a wire that details a system link takes that link's health and text (track A: power and
  the current the CSB1 last reported); a wire with no link is "not watched".
- **Not installed**: a wire or part that is planned or a placeholder never takes the OK green from its link: it is
  grey, and its text keeps what the link says. A link's fault or stale state still shows.
- **Compare**: the CSB1 reports each track's current once, after power-on. Where the DC solution of
  the wiring (cirkitt_circuit) predicts a current for the same output, the two are set side by side; a
  big difference is a WARN. A reading counts only while the track's power is ON, the CSB1 view is live,
  the track has no alert, and the reading came at or after this power-on (D-001): otherwise the row
  is STALE or NOT KNOWN, with the reading's age, never OK. Where nothing was reported, or nothing can
  be predicted, it says so: "not known" is never filled in with a guess.

LIVE is not a safety device (CLAUDE.md): it never decides that power is off.

Text only: no GUI toolkit, no device. Python 3.11 compatible. Standard library only.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Callable, Dict, List, Optional, Tuple

from services.pi_services import cirkitt_model as cm
from services.pi_services import link_system as ls

HEALTH_RGB = {ls.OK: (0.10, 0.50, 0.22), ls.STALE: (0.71, 0.33, 0.04), ls.FAULT: (0.78, 0.16, 0.16),
              ls.WAITING: (0.55, 0.55, 0.55), ls.UNWATCHED: (0.75, 0.75, 0.75), ls.PLACEHOLDER: (0.62, 0.62, 0.62),
              cm.PLANNED: (0.62, 0.62, 0.62)}
HEALTH_ORDER = (ls.FAULT, ls.STALE, ls.WAITING, ls.OK, ls.UNWATCHED, cm.PLANNED, ls.PLACEHOLDER)
_MA_RE = re.compile(r"(\d+(?:\.\d+)?)\s*mA")
_TRACK_PORT_RE = re.compile(r"^TRACK_([A-H])_")
DIFFER_SHARE = 0.5          # measured and predicted differ by more than half ...
DIFFER_MIN_A = 0.05         # ... and by more than 50 mA: WARN


@dataclass
class Mark:
    health: str
    text: str
    facts: List[str] = field(default_factory=list)

    @property
    def rgb(self) -> Tuple[float, float, float]:
        return HEALTH_RGB.get(self.health, HEALTH_RGB[ls.WAITING])


@dataclass
class LiveView:
    places: Dict[str, Mark]
    wires: Dict[str, Mark]
    compare: List[Tuple[str, str, str]]          # (verdict: OK/WARN/STALE/NOT KNOWN, subject, text)
    measured_amps: Dict[str, float]              # track letter -> amps the CSB1 last reported


def measured_track_amps(state) -> Dict[str, float]:
    """Track letter -> the current the CSB1 last reported for it (its "<* TRACK A NORMAL ... mA *>"
    line after power-on), from KITT LINK's SensorBook. Only reported values; nothing else."""
    out: Dict[str, float] = {}
    for letter in "ABCDEFGH":
        reading = state.sensors.reading(f"current:{letter}")
        if reading is None:
            continue
        match = _MA_RE.search(reading.value)
        if match:
            out[letter] = float(match.group(1)) / 1000.0
    return out


def current_status(state, letter: str, now: float, fmt_age: Callable[[float], str]) -> Tuple[str, str]:
    """Whether the track's last reported current belongs to the power-on that is running now:
    ("", age) when it does, else (verdict, why) with verdict STALE or NOT KNOWN. The CSB1 reports the
    current once after power-on, so a fixed age limit would always read stale; instead the reading
    must be at or after this power-on's stamp (D-001: unproven is unsafe)."""
    reading = state.sensors.reading(f"current:{letter}")
    if reading is None:
        return "NOT KNOWN", "no current reported"
    age = "time not known" if reading.mono is None else fmt_age(now - reading.mono)
    if reading.mono is not None and reading.mono > now:
        return "STALE", "clock mismatch: the reading is stamped after now"
    alerts = state.sensors.faults("csb1", letter)
    if alerts:
        return "NOT KNOWN", f"the CSB1 reports {alerts[0]}; reading {age}"
    power = state.last.power
    tracks = getattr(state.last, "power_tracks", {}) or {}
    track_power = tracks.get(letter, tracks.get(""))
    if power is not None and track_power is None and tracks:
        return "STALE", (f"power was reported only by track name ({power.value}), not for track {letter}; "
                         f"which output a name means is open (D-440); reading {age}")
    if power is None or track_power != "ON":
        why = "not seen" if power is None else power.value
        return "STALE", f"track power is {why}; reading {age}"
    view, reason = state.board_view("csb1", power)
    if view != "live":
        return "STALE", f"the CSB1 view is not live ({reason or view}); reading {age}"
    if reading.mono is None or power.mono is None or reading.mono < power.mono:
        return "STALE", f"the reading ({age}) is from before this power-on"
    return "", age


def _mark(what: str, status: str, health: ls.Health) -> Mark:
    """``health`` on a wire or part whose own status is ``status``. What is not recorded as installed says so, and
    never reads OK; a fault or a stale report is kept."""
    if status == ls.KNOWN:
        return Mark(health.health, health.text, list(health.facts))
    return Mark(status if health.health == ls.OK else health.health,
                f"the {what} is {status}, not recorded as installed; KITT LINK reports: {health.text}",
                list(health.facts))


def snapshot(wiring: cm.Wiring, state, now: float, fmt_age: Callable[[float], str], flows=None) -> LiveView:
    """``state``: KITT LINK's MonitorState (duck-typed). ``flows``: cirkitt_circuit.solve_dc(wiring), or
    None to skip the comparison."""
    live = ls.live_health(state, now, fmt_age)
    if "track:main" in live:
        live["track:main"] = _track_main(state, live["track:main"], now, fmt_age)
    devices = ls.device_health(wiring.system, live)
    places: Dict[str, Mark] = {}
    for place in wiring.places.values():
        if place.system and place.id in devices:
            places[place.id] = _mark("part", place.status, devices[place.id])
        else:
            places[place.id] = Mark(ls.UNWATCHED, "not watched by KITT LINK")
    links = {(l.src, l.dst): l for l in wiring.system.links}
    wires: Dict[str, Mark] = {}
    for wire in wiring.wires:
        link = links.get(wire.link) if wire.link else None
        if link is None:
            wires[wire.id] = Mark(ls.UNWATCHED, "not watched (no system link)")
        elif link.status == ls.PLACEHOLDER:
            wires[wire.id] = Mark(ls.PLACEHOLDER, "its link is a placeholder")
        elif link.live and link.live in live:
            wires[wire.id] = _mark("wire", wire.status, live[link.live])
        else:
            wires[wire.id] = Mark(ls.UNWATCHED, "not watched by KITT LINK")
    measured = measured_track_amps(state)
    status = {letter: current_status(state, letter, now, fmt_age) for letter in measured}
    compare = _compare(wiring, measured, flows, status)
    return LiveView(places, wires, compare, measured)


def _track_main(state, health: ls.Health, now: float, fmt_age: Callable[[float], str]) -> ls.Health:
    """track:main as live_health gives it, unless track A's last current is not from this power-on:
    then the mA is not shown as current and the mark is not OK (D-001). The wires and the box that
    take track:main all get this."""
    reading = state.sensors.reading("current:A")
    if reading is None:
        return health
    verdict, why = current_status(state, "A", now, fmt_age)
    if not verdict:
        return health
    power = state.last.power
    note = f"current not known (last {reading.value}: {why})"
    text = health.text if health.health == ls.FAULT else f"power {power.value if power else 'not seen'} · {note}"
    facts = [f"Current at last power-on: {note}" if f.startswith("Current at last power-on:") else f
             for f in health.facts]
    return ls.Health(ls.FAULT if health.health == ls.FAULT else ls.STALE, text, facts)


def _compare(wiring: cm.Wiring, measured: Dict[str, float], flows,
             status: Optional[Dict[str, Tuple[str, str]]] = None) -> List[Tuple[str, str, str]]:
    status = status or {}
    out: List[Tuple[str, str, str]] = []
    for place in wiring.places.values():
        for port in wiring.part_of(place.id).drives:
            match = _TRACK_PORT_RE.match(port.plus)
            if not match:
                continue
            letter = match.group(1)
            subject = f"{place.ref} track {letter} ({port.plus}/{port.minus})"
            seen = measured.get(letter)
            predicted = None
            if flows is not None and not flows.error:
                predicted = flows.drive_amps.get(f"{place.id} {port.plus}/{port.minus}")
            loads_known = predicted is not None and abs(predicted) > 1e-9
            if seen is None and not loads_known:
                out.append(("NOT KNOWN", subject, "No current reported by the CSB1 yet, and none predicted (no draw "
                                                  "recorded on what it feeds)."))
            elif seen is None:
                out.append(("NOT KNOWN", subject, f"Predicted {predicted:.2f} A; the CSB1 has not reported a current "
                                                  "yet (it reports one after power-on)."))
            elif status.get(letter, ("NOT KNOWN", "freshness not checked"))[0]:
                verdict, why = status.get(letter, ("NOT KNOWN", "freshness not checked"))
                out.append((verdict, subject, f"The CSB1 last reported {seen * 1000:.0f} mA, but {why}; "
                                              "it is not compared."))
            elif not loads_known:
                out.append(("NOT KNOWN", subject, f"The CSB1 last reported {seen * 1000:.0f} mA; nothing to compare "
                                                  "with (no draw recorded on what it feeds)."))
            else:
                diff = abs(seen - abs(predicted))
                verdict = "WARN" if diff > DIFFER_MIN_A and diff > DIFFER_SHARE * max(seen, abs(predicted)) else "OK"
                age = status.get(letter, ("", "time not known"))[1]
                text = (f"The CSB1 last reported {seen * 1000:.0f} mA ({age}, this power-on); the wiring's "
                        "DC solution predicts "
                        f"{abs(predicted) * 1000:.0f} mA.")
                if verdict == "WARN":
                    text += " They differ a lot: a load or a wire is not as recorded (or the reading is old)."
                out.append((verdict, subject, text))
    return out


def unreadable(wiring: cm.Wiring, why: str) -> LiveView:
    """The view after a failed refresh: every part and wire grey with the reason, no compare rows, so
    the last good colours are never left on screen as if current."""
    text = f"not known: LIVE could not read KITT LINK's state ({why})"
    return LiveView({p: Mark(ls.WAITING, text) for p in wiring.places},
                    {w.id: Mark(ls.WAITING, text) for w in wiring.wires}, [], {})


def refresh(wiring: Optional[cm.Wiring], wiring_error: str, live_source: Callable, solve: Callable):
    """One LIVE refresh without GTK: (view, table rows, label). ``live_source()`` gives (state, now,
    fmt_age); ``solve(wiring)`` the DC solution. A missing wiring, a failed state read or a failed
    snapshot never leaves the last good frame on screen; a failed DC solve only drops the compare."""
    if wiring is None:
        return (LiveView({}, {}, [], {}), [],
                f"LIVE cannot show: the wiring did not load ({wiring_error or 'no reason given'})")
    try:
        state, now, fmt_age = live_source()
    except Exception as exc:                     # a picture must never take KITT LINK down
        why = f"{type(exc).__name__}: {exc}"
        view = unreadable(wiring, why)
        return view, rows(wiring, view), f"LIVE cannot read the state: {why}"
    solve_error = ""
    try:
        flows = solve(wiring)
    except Exception as exc:
        flows, solve_error = None, f"{type(exc).__name__}: {exc}"
    try:
        view = snapshot(wiring, state, now, fmt_age, flows)
    except Exception as exc:
        why = f"{type(exc).__name__}: {exc}"
        view = unreadable(wiring, why)
        return view, rows(wiring, view), f"LIVE cannot read the state: {why}"
    if solve_error:
        view.compare = [("NOT KNOWN", "track current", f"The wiring's DC solution failed ({solve_error}); "
                                                         "nothing is compared. KITT LINK's readings are shown.")]
    label = ("Track current, reported vs the wiring's DC solution:\n" + "\n".join(
        f"{verdict}: {subject}: {text}" for verdict, subject, text in view.compare)) if view.compare else ""
    return view, rows(wiring, view), label


def rows(wiring: cm.Wiring, view: LiveView) -> List[Tuple[str, str, str, str]]:
    """(health, item, text, colour hex) for the LIVE table, worst first."""
    out = []
    for place in sorted(wiring.places.values(), key=lambda p: p.ref):
        m = view.places[place.id]
        out.append((m.health, f"{place.ref} {place.title}", m.text, _hex(m.rgb)))
    for wire in wiring.wires:
        m = view.wires[wire.id]
        out.append((m.health, f"wire {wire.id}", m.text, _hex(m.rgb)))
    order = {h: i for i, h in enumerate(HEALTH_ORDER)}
    return sorted(out, key=lambda r: order.get(r[0], 99))


def _hex(rgb: Tuple[float, float, float]) -> str:
    return "#" + "".join(f"{int(round(c * 255)):02X}" for c in rgb)
