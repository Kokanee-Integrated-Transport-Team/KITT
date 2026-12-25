"""The Run mode page of KITT LINK (GTK 3): the mode, the acceptance tests and the emergency stop buttons.

Labels only: nothing on the page can be pressed, changed or unlocked. Every text and its colour role come
from link_run_mode.py; nothing is decided here. Python 3.11 compatible. Needs PyGObject with GTK 3
(``run_mode_page_class()`` imports it).
"""

from __future__ import annotations

import html
from typing import List

from services.pi_services import link_run_mode as lrm

COLOURS = {"bad": "#C62828", "warn": "#B45309", "good": "#1A7F37", "info": "#0B6E99", "dim": "#6B6B6B"}
ALERT_BACKGROUND = "#C62828"
RECORD_CHARS = 40

_CLASS = None


def _span(text: str, role: str = "", bold: bool = False, size: str = "") -> str:
    attrs = []
    if role == "alert":
        attrs.append(f'background="{ALERT_BACKGROUND}" foreground="#FFFFFF" weight="bold"')
    elif role:
        attrs.append(f'foreground="{COLOURS.get(role, COLOURS["warn"])}"')
    if bold and role != "alert":
        attrs.append('weight="bold"')
    if size:
        attrs.append(f'size="{size}"')
    body = html.escape(text, quote=False)
    return f"<span {' '.join(attrs)}>{body}</span>" if attrs else body


def run_mode_page_class():
    """The RunModePage class (built once, after GTK 3 is loaded)."""
    global _CLASS
    if _CLASS is not None:
        return _CLASS
    import gi

    gi.require_version("Gtk", "3.0")
    from gi.repository import Gtk, Pango

    def wrapped(markup: str = "", width: int = 0):
        label = Gtk.Label(xalign=0, yalign=0)
        label.set_line_wrap(True)
        label.set_line_wrap_mode(Pango.WrapMode.WORD_CHAR)
        if width:
            label.set_max_width_chars(width)
        label.set_markup(markup)
        return label

    class RunModePage(Gtk.ScrolledWindow):
        """The whole tab. ``demo``: the buttons are made up, and their heading says so. The mode and the tests are
        real in a demo too: they come from the repository."""

        def __init__(self, demo: bool = False) -> None:
            super().__init__()
            self.set_policy(Gtk.PolicyType.AUTOMATIC, Gtk.PolicyType.AUTOMATIC)
            self._shown = None
            mark = lrm.DEMO_HEADING if demo else ""       # the buttons only
            page = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
            page.set_border_width(10)
            self.mode = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4)
            self.tests = Gtk.Grid(column_spacing=18, row_spacing=4)
            self.buttons = Gtk.Grid(column_spacing=18, row_spacing=4)
            for heading, note, body in (
                    ("RUN MODE", "", self.mode),
                    ("ACCEPTANCE TESTS", "kitt/acceptance.toml · changed by a reviewed pull request, not here",
                     self.tests),
                    (mark + "EMERGENCY STOP BUTTONS", "", self.buttons)):
                title = wrapped(_span(heading, "", True, "large")
                                + (("   " + _span(note, "dim")) if note else ""))
                page.pack_start(title, False, False, 0)
                page.pack_start(body, False, False, 0)
            page.pack_start(wrapped(_span(lrm.FOOTER, "dim")), False, False, 0)
            self.add(page)

        def update(self, acc: lrm.Acceptance, buttons: List[lrm.ButtonState]) -> None:
            """Show ``acc`` and ``buttons``. Rebuilt only when something changed."""
            wanted = (lrm.mode_lines(acc), lrm.acceptance_rows(acc), list(buttons))
            if wanted == self._shown:
                return
            lines, rows, states = wanted
            self._clear(self.mode, self.tests, self.buttons)
            for text, role in lines:
                self.mode.pack_start(wrapped(_span(text, role, True)), False, False, 0)
            self._row(self.tests, 0, [_span(h, "dim", True) for h in ("Test", "State", "Date", "Record")])
            for number, (name, state, date, record, role) in enumerate(rows, 1):
                self._row(self.tests, number, [_span(name), _span(state, role, True), _span(date), _span(record)])
            self._row(self.buttons, 0, [_span(h, "dim", True) for h in ("Button", "Place", "State")])
            for number, b in enumerate(states, 1):
                self._row(self.buttons, number, [_span(b.tag, "", True), _span(b.place), _span(b.text, b.role, True)])
            for box in (self.mode, self.tests, self.buttons):
                box.show_all()
            self._shown = wanted

        @staticmethod
        def _clear(*boxes) -> None:
            for box in boxes:
                for child in box.get_children():
                    box.remove(child)

        @staticmethod
        def _row(grid, number: int, cells: List[str]) -> None:
            for column, markup in enumerate(cells):
                grid.attach(wrapped(markup, RECORD_CHARS), column, number, 1, 1)

    _CLASS = RunModePage
    return _CLASS
