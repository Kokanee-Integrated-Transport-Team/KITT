"""The stop panel and the stop banner of KITT LINK (GTK 3): labels and one Acknowledge button.

Every text and its colour role come from link_stops.py; nothing is decided here. The button only calls the
function it is given, which writes the acknowledgement: nothing is stopped, reset or started. Python 3.11
compatible. Needs PyGObject with GTK 3 (the two ``*_class()`` functions import it).
"""

from __future__ import annotations

import html
from typing import Callable, List, Tuple

from services.pi_services import link_stops as ls

COLOURS = {"alert": "#C62828", "bad": "#C62828", "warn": "#B45309", "good": "#1A7F37", "info": "#0B6E99",
           "dim": "#6B6B6B"}
# The banner's background by colour role. The window's style sheet gives these classes their colour.
BANNER_CLASSES = {"alert": "kitt-stopped", "warn": "kitt-stop-unsure"}
PANEL_HEIGHT = 230               # the panel scrolls beyond this, so the alarm table keeps its room

_PANEL = _BANNER = None


def _span(text: str, role: str = "") -> str:
    body = html.escape(text, quote=False)
    return f'<span foreground="{COLOURS.get(role, COLOURS["warn"])}">{body}</span>' if role else body


def _gtk():
    import gi

    gi.require_version("Gtk", "3.0")
    from gi.repository import Gtk, Pango
    return Gtk, Pango


def _wrapped(Gtk, Pango):
    label = Gtk.Label(xalign=0, yalign=0)
    label.set_line_wrap(True)
    label.set_line_wrap_mode(Pango.WrapMode.WORD_CHAR)
    return label


def stops_panel_class():
    """The StopsPanel class (built once, after GTK 3 is loaded)."""
    global _PANEL
    if _PANEL is not None:
        return _PANEL
    Gtk, Pango = _gtk()

    class StopsPanel(Gtk.Frame):
        """The top of the Alarms tab. ``on_ack(ids)`` acknowledges and returns (done, message)."""

        def __init__(self, on_ack: Callable[[List[str]], Tuple[bool, str]]) -> None:
            super().__init__()
            self._on_ack = on_ack
            self._ids: List[str] = []
            self._shown = None
            title = Gtk.Label()
            title.set_markup("<b>STOPS</b>")
            self.set_label_widget(title)
            row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
            row.set_border_width(6)
            self.text = _wrapped(Gtk, Pango)
            scroll = Gtk.ScrolledWindow()
            scroll.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
            scroll.set_propagate_natural_height(True)
            scroll.set_max_content_height(PANEL_HEIGHT)
            scroll.add(self.text)
            row.pack_start(scroll, True, True, 0)
            side = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4)
            self.button = Gtk.Button(label="Acknowledge stops")
            self.button.set_tooltip_text("Ends the reminders only. Reset only at the machine.")
            self.button.connect("clicked", lambda _b: self._acknowledge())
            side.pack_start(self.button, False, False, 0)
            self.result = _wrapped(Gtk, Pango)
            self.result.set_max_width_chars(32)
            side.pack_start(self.result, False, False, 0)
            row.pack_start(side, False, False, 0)
            self.add(row)

        def update(self, view: ls.StopView) -> None:
            """Show ``view``. Redrawn only when something changed."""
            self._ids = [s.id for s in view.stops if not s.acked]
            self.button.set_visible(bool(view.stops))
            self.button.set_sensitive(bool(self._ids))
            lines = ls.lines(view)
            if lines != self._shown:
                self._shown = lines
                self.text.set_markup("\n".join(_span(text, role) for text, role in lines))

        def _acknowledge(self) -> None:
            done, message = self._on_ack(list(self._ids))
            self.result.set_markup(_span(message, "info" if done else "bad"))

    _PANEL = StopsPanel
    return _PANEL


def stop_banner_class():
    """The StopBanner class (built once, after GTK 3 is loaded)."""
    global _BANNER
    if _BANNER is not None:
        return _BANNER
    Gtk, Pango = _gtk()

    class StopBanner(Gtk.Box):
        """The banner on every tab, under the HALT banner. Hidden while there is nothing to say."""

        def __init__(self) -> None:
            super().__init__(orientation=Gtk.Orientation.HORIZONTAL)
            self._shown = None
            self.label = _wrapped(Gtk, Pango)
            for side in ("start", "end"):
                getattr(self.label, f"set_margin_{side}")(10)
            self.label.set_margin_top(4)
            self.label.set_margin_bottom(4)
            self.pack_start(self.label, True, True, 0)
            self.label.show()
            self.set_no_show_all(True)

        def update(self, text: str, role: str) -> None:
            """``text`` and ``role`` from link_stops.banner; "" hides the banner."""
            if (text, role) == self._shown:
                return
            self._shown = (text, role)
            context = self.get_style_context()
            for name in BANNER_CLASSES.values():
                context.remove_class(name)
            context.add_class(BANNER_CLASSES.get(role, BANNER_CLASSES["warn"]))
            self.label.set_markup(f'<span foreground="#FFFFFF" weight="bold">{html.escape(text, quote=False)}</span>')
            self.set_visible(bool(text))

    _BANNER = StopBanner
    return _BANNER
