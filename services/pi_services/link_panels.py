"""KITT LINK's Alarms tab, stop panel, stop banner and alarm count, worked out together once a second.

VIEW ONLY. The window (link_monitor_gui.py) calls ``Panels.update`` and draws the ``PanelView`` it returns;
nothing is decided there. The alarms come from link_alarms.py, the stops from link_stops.py. The only things
written are an acknowledgement (the alarm log and ``stop_ack.json``) and the alarm log itself, both in
services/data. Nothing on the layout is stopped, reset or started from here.

Modes:

- Live: ``data_dir`` is services/data. A demo, a replay and a test picture have ``data_dir`` None: the list is
  kept in memory only and nothing can be acknowledged.
- In a demo or a replay the Pi's own temperature is left out, so that nothing real stands under a heading that
  says the data is not real.
- ``made_up`` (--demo-panels): the made-up alarms and stops of the two modules, nothing else.

If working it out ever fails, the view says so ("alarms: NOT KNOWN") and the window goes on: a fault here must
not hide the rest of KITT LINK, and must not look like "no alarms" or "no stop". The last known alarms and stops
stay on the screen, marked as not known now.

Python 3.11 compatible. Standard library only. No GTK.
"""

from __future__ import annotations

import pathlib
import time
from dataclasses import dataclass, replace
from typing import Callable, List, Mapping, Optional, Sequence, Tuple

from services.pi_services import kitt_admin as ka
from services.pi_services import link_alarms as la
from services.pi_services import link_records as lrec
from services.pi_services import link_stops as ls
from services.pi_services import pi_temp_bar as ptb

EVERY_S = 1.0                    # the window calls update this often
LOGS_EVERY_S = 5.0               # the lap and drive logs are read again this often
CONSOLE_ALARMS = 20              # the most alarms the Console lists
DEMO_SHORT = "DEMO · "           # before the count along the top
NOT_KNOWN = "alarms: NOT KNOWN"
NOT_SAFE = "> KITT LINK is not a safety device: look at the layout."


@dataclass(frozen=True)
class PanelView:
    """What the window shows now. ``problem``: what is wrong with the alarm log, or ``failed``'s reason; "" when
    nothing is."""
    alarms: Tuple[la.Alarm, ...]
    history: Tuple[la.Alarm, ...]
    checking: bool               # some sources have not reported since the start
    stops: ls.StopView
    problem: str = ""
    demo: bool = False
    failed: bool = False         # the list could not be worked out: it is not known


def header(view: PanelView) -> Tuple[str, str]:
    """(text, colour role) of the alarm button along the top."""
    if view.failed:
        return NOT_KNOWN, "warn"
    text, role = la.header(view.alarms, view.checking)
    return (DEMO_SHORT if view.demo else "") + text, role


def alarm_lines(view: PanelView) -> List[str]:
    """The Console's ``alarms`` command."""
    lines = [f"# {la.DEMO_PREFIX if view.demo else ''}Alarms"]
    if view.failed:
        lines.append("- **Not known**, KITT LINK could not work out the list.")
    elif not view.alarms:
        lines.append("- No alarms seen." + (" Some sources have not reported yet." if view.checking else ""))
    for alarm in view.alarms[:CONSOLE_ALARMS]:
        lines.append(f"- **{alarm.severity.upper()}** {ka.md_escape(la.state_text(alarm))} · "
                     f"{ka.md_escape(la.kind_of(alarm.key).title)}: "
                     f"{ka.md_escape(alarm.text.removeprefix(la.DEMO_PREFIX))}")
    if len(view.alarms) > CONSOLE_ALARMS:
        lines.append(f"- and {len(view.alarms) - CONSOLE_ALARMS} more on the Alarms tab")
    if view.problem:
        lines.append(f"- {ka.md_escape(view.problem)}")
    return lines + ["> Acknowledge on the Alarms tab. It resets nothing on the layout.", NOT_SAFE]


def stop_lines(view: PanelView) -> List[str]:
    """The Console's ``stops`` command: the lines of the stop panel."""
    texts = [text for text, _role in ls.lines(view.stops)]
    if view.stops.demo and texts:
        texts = texts[1:]                                # its heading is in the title here
    return ([f"# {ls.DEMO_HEAD if view.stops.demo else ''}Stops"] + [f"- {ka.md_escape(text)}" for text in texts]
            + [NOT_SAFE])


def status_line(view: PanelView) -> str:
    """The alarm line of the Console's ``status`` command."""
    return f"- Alarms: {ka.md_escape(header(view)[0].replace('alarms: ', ''))} (type `alarms`)"


class Panels:
    """The alarm book, the event reader, the temperature bar and the stop record, kept between updates."""

    def __init__(self, data_dir: Optional[pathlib.Path], demo: bool = False, replay: bool = False,
                 made_up: bool = False, wall: Callable[[], float] = time.time,
                 mono: Callable[[], float] = time.monotonic,
                 read_temp: Callable[[], Optional[float]] = ptb.read_temp_c,
                 temp_config: pathlib.Path = ptb.CONFIG_PATH) -> None:
        self._data_dir = pathlib.Path(data_dir) if data_dir is not None and not (demo or replay or made_up) else None
        self._demo, self._recorded, self._made_up = demo or made_up, demo or replay, made_up
        self._wall, self._mono, self._read_temp = wall, mono, read_temp
        self.book = la.AlarmBook(self._data_dir, wall, mono)
        self._reader = la.EventReader()
        self._started = mono()
        self._logs_due = self._started
        self._log_lost = 0                               # MonitorState.log_lost at the last good update
        self._temp_config: Optional[ptb.BarConfig] = None
        self._temp_bar: Optional[ptb.TempBar] = None     # None: "Pi temperature not known", an alarm of its own
        try:
            self._temp_config = ptb.load_config(temp_config)
            self._temp_bar = ptb.TempBar(self._temp_config)
        except (ptb.ConfigError, OSError):
            pass
        self.view: PanelView = PanelView((), (), True, ls.view([], self._missing(), None, {}), "", self._demo)

    @staticmethod
    def _missing() -> lrec.Record:
        return ls.read_status(None, 0.0)

    def update(self, state, report=None, occ_problem: str = "", occ_error: str = "",
               lap_running: Optional[bool] = None, estops: Optional[lrec.Record] = None) -> PanelView:
        """Work out the view from what KITT LINK holds now: call it about once a second. ``state``: the
        MonitorState. ``report``, ``occ_error``: the occupancy Tracker's; ``occ_problem``: why there is none.
        ``lap_running``: None when it cannot be known. ``estops``: the emergency stop buttons' record, None when
        there is no source. Never raises."""
        try:
            self.view = self._update(state, report, occ_problem, occ_error, lap_running, estops)
        except Exception as exc:         # a fault here must not stop the window's clock: say that it is not known
            why = f"KITT LINK could not work out the alarms ({type(exc).__name__})"
            alarms, history = (tuple(replace(a, unsure=True) if a.state == la.ACTIVE else a for a in found)
                               for found in (self.view.alarms, self.view.history))
            self.view = PanelView(alarms, history, False, ls.lost(self.view.stops, why, lap_running), why + ".",
                                  self._demo, True)
        return self.view

    def close(self) -> None:
        """The window closes: let another KITT LINK keep the alarm log."""
        self.book.close()

    def _update(self, state, report, occ_problem: str, occ_error: str,
                lap_running: Optional[bool], estops: Optional[lrec.Record]) -> PanelView:
        if self._made_up:
            made = tuple(la.demo_alarms())
            return PanelView(made, made, False, ls.demo_view(), "", True)
        now = self._mono()
        level = self._temp_bar.update(self._read_temp()) if self._temp_bar is not None else None
        lost = getattr(state, "log_lost", 0)
        seen = la.Seen(state, report, occ_problem, occ_error, la.temp_state(level, self._temp_config), lap_running,
                       max(0, lost - self._log_lost))
        found = la.conditions(seen, now, self._started)
        if self._recorded:
            found = [c for c in found if not c.key.startswith("pi-")]
        record, acks = ls.read_status(self._data_dir, now), ls.read_acks(self._data_dir)
        before = self.book.alarms()
        active = [a.key for a in before if a.state == la.ACTIVE]
        found += [la.Condition(**fields)
                  for fields in ls.record_conditions(ls.view(before, record, lap_running, acks), active)]
        found += [la.record_condition("stop-record", "Stop buttons, hatches and lifts", record),
                  la.record_condition("estop-record", "Emergency stop buttons",
                                      estops if estops is not None else self._missing())]
        happened: List[la.Happening] = []
        if now >= self._logs_due:
            self._logs_due = now + LOGS_EVERY_S
            happened = la.log_happenings(self._data_dir, self._wall)
        happened += self._reader.read(state, lap_running)    # last: a line is read once, so nothing may fail after it
        self.book.update(found, happened)
        self._log_lost = lost                            # only now: after a fault here the lines count again
        return self._shown(record, lap_running, now)

    def _shown(self, record: lrec.Record, lap_running: Optional[bool], now: float) -> PanelView:
        alarms = tuple(self.book.alarms())
        stops = ls.view(alarms, record, lap_running, ls.read_acks(self._data_dir))
        return PanelView(alarms, tuple(self.book.history()), now < self._started + la.GRACE_S,
                         replace(stops, demo=self._demo), self.book.problem, self._demo)

    # -- acknowledging: the alarm log first, then stop_ack.json for the stops of the record --

    def _refresh(self) -> None:
        """Show an acknowledgement at once, not at the next update."""
        if not self.view.failed:
            self.view = self._shown(self.view.stops.record, self.view.stops.running, self._mono())

    def _told(self, ids: Sequence[str]) -> List[str]:
        """The stops of the record among ``ids`` whose alarm nobody still has to look at."""
        waiting = {a.key for a in self.book.alarms() if not a.acked}
        return [i for i in ids if ls.CONDITION + i not in waiting]

    def acknowledge_alarms(self, shown: Mapping[str, int], by: str, note: str,
                           refused: Callable[[str], str]) -> Tuple[bool, str]:
        """The Alarms tab's Acknowledge: (done, what to say). ``shown``: link_alarms.to_acknowledge of the rows the
        person saw. ``refused`` is session.may_output, asked right before each write: a remote session is view
        only (D-497)."""
        if self._data_dir is None:
            return False, la.ACK_DEMO
        done, message = self.book.acknowledge(shown, by, note, refused)
        if done:
            ids = self._told([k[len(ls.CONDITION):] for k in shown if k.startswith(ls.CONDITION)])
            if ids:
                done, told = self._end_reminders(ids, by, refused)
                message = told + message.removeprefix(la.ACK_DONE)       # and what was left alone
        self._refresh()
        return done, message

    def acknowledge_stops(self, ids: Sequence[str], by: str, refused: Callable[[str], str]) -> Tuple[bool, str]:
        """The stop panel's Acknowledge, for the ``Stop.id`` values that it shows."""
        if self._data_dir is None:
            return False, la.ACK_DEMO
        wanted = set(ids)
        stops = [s for s in self.view.stops.stops if s.id in wanted]
        keys = {s.id if s.own else ls.CONDITION + s.id for s in stops}
        waiting = la.to_acknowledge([a for a in self.view.alarms if a.key in keys], ())
        told = [s.id for s in stops if not s.own]
        if not waiting and not told:
            return False, la.ACK_NOTHING
        done, message = True, la.ACK_DONE
        if waiting:
            done, message = self.book.acknowledge(waiting, by, "", refused)
        told = self._told(told) if done else []
        if told:
            done, ended = self._end_reminders(told, by, refused, bool(waiting))
            message = ended + message.removeprefix(la.ACK_DONE)
        self._refresh()
        return done, message

    def _end_reminders(self, ids: Sequence[str], by: str, refused: Callable[[str], str],
                       in_list: bool = True) -> Tuple[bool, str]:
        done, message = ls.acknowledge(self._data_dir, ids, by, refused, self._wall)
        if done or not in_list:
            return done, message
        return False, f"Acknowledged in the alarm list only, so reminders may go on. {message}"
