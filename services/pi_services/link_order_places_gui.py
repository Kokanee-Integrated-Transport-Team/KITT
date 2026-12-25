"""The top of KITT LINK's Orders tab (GTK 3): where an order goes, a clock for each order, and the switches of
the places.

Every text, colour role and refusal comes from link_order_places.py; nothing is decided here. The switches and
Cancel only call the functions they are given. Python 3.11 compatible. Needs PyGObject with GTK 3
(``places_box_class()`` imports it).
"""

from __future__ import annotations

import html
from typing import Callable, Dict, List, Optional, Sequence, Tuple

from services.pi_services import link_order_places as lop

COLOURS = {"bad": "#C62828", "warn": "#B45309", "good": "#1A7F37", "info": "#0B6E99", "dim": "#6B6B6B"}
LISTS_HEIGHT = 135               # the clocks and the switches scroll beyond this, so the queue keeps its room
LISTS_LEAST = 80                 # and never get smaller than this in a small window
SWITCH_TIP = ("Whether an order can go to (or beer can come from) this place. Changed in admin mode only, and "
              "logged. It moves nothing.")

_CLASS = None


def _span(text: str, role: str = "", bold: bool = False, size: str = "") -> str:
    attrs = []
    if role:
        attrs.append(f'foreground="{COLOURS.get(role, COLOURS["warn"])}"')
    if bold:
        attrs.append('weight="bold"')
    if size:
        attrs.append(f'size="{size}"')
    body = html.escape(text, quote=False)
    return f"<span {' '.join(attrs)}>{body}</span>" if attrs else body


def places_box_class():
    """The PlacesBox class (built once, after GTK 3 is loaded)."""
    global _CLASS
    if _CLASS is not None:
        return _CLASS
    import gi

    gi.require_version("Gtk", "3.0")
    from gi.repository import Gtk, Pango

    def wrapped(markup: str = ""):
        label = Gtk.Label(xalign=0)
        label.set_line_wrap(True)
        label.set_line_wrap_mode(Pango.WrapMode.WORD_CHAR)
        label.set_markup(markup)
        return label

    class PlacesBox(Gtk.Box):
        """The clocks and the switches side by side. The buttons for the place are ``choice_frame``, which the tab
        packs beside its Order beer box. ``on_pick(tag)``: a place was chosen. ``on_switch(tag, on)``: a switch was moved. ``on_cancel(order
        id)``: Cancel beside a clock. ``picked``: the tag an order goes to now, or "". ``demo``: the headings
        say that the clocks are made up."""

        def __init__(self, on_pick: Callable[[str], None], on_switch: Callable[[str, bool], None],
                     on_cancel: Callable[[int], None], demo: bool = False) -> None:
            super().__init__(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
            self._on_pick, self._on_switch, self._on_cancel = on_pick, on_switch, on_cancel
            self.picked = ""
            self._filling = False
            self._choices = self._switched = None        # what the buttons and the switches show now
            self._rows: Dict[int, tuple] = {}            # order id -> its labels
            self._row_keys: Optional[List[Tuple[int, bool]]] = []

            self.choice = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
            self.choice.set_border_width(8)
            self.choice_frame = self._frame(_span("WHERE TO", "", True) + "  "
                                            + _span("the next order goes to", "dim"), self.choice)
            self.clock_grid = Gtk.Grid(column_spacing=14, row_spacing=6)
            clocks = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
            clocks.set_border_width(6)
            clocks.pack_start(self._scroll(self.clock_grid), True, True, 0)
            self.pack_start(self._frame(_span((lop.DEMO_HEADING if demo else "") + "ORDER CLOCKS", "", True) + "  "
                                        + _span(lop.ALL_TIME_DISTANCE, "dim"), clocks), True, True, 0)
            self.switch_grid = Gtk.Grid(column_spacing=8, row_spacing=2)
            switches = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4)
            switches.set_border_width(6)
            switches.pack_start(self._scroll(self.switch_grid), True, True, 0)
            self.problem = wrapped()
            self.problem.set_no_show_all(True)
            switches.pack_start(self.problem, False, False, 0)
            self.pack_start(self._frame(_span("PLACES", "", True) + "  "
                                        + _span("ticked: switched on. Changed in admin mode only", "dim"), switches),
                            False, False, 0)

        @staticmethod
        def _frame(title: str, child):
            frame = Gtk.Frame()
            label = Gtk.Label()
            label.set_markup(title)
            frame.set_label_widget(label)
            frame.add(child)
            return frame

        @staticmethod
        def _scroll(child):
            scroll = Gtk.ScrolledWindow()
            scroll.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
            scroll.set_propagate_natural_height(True)
            scroll.set_max_content_height(LISTS_HEIGHT)
            scroll.set_min_content_height(LISTS_LEAST)
            scroll.add(child)
            return scroll

        def update(self, places: Sequence[lop.Place], problem: str, clocks: Optional[Sequence[lop.Clock]],
                   can_switch: bool) -> None:
            """Show the places, what is wrong with their list or switches (""), and the clocks (None: the queue
            cannot be read, so it is not known which orders are open).
            ``can_switch``: the switches can be moved (admin mode)."""
            self.picked = lop.still_picked(places, self.picked)
            self._draw_choice(places)
            self._draw_switches(places, can_switch)
            self.problem.set_markup(_span(problem, "warn", True))
            self.problem.set_visible(bool(problem))
            self._draw_clocks(clocks)

        def _draw_choice(self, places: Sequence[lop.Place]) -> None:
            buttons = lop.buttons(places)
            why = lop.place_refused(places, self.picked)
            wanted = (buttons, self.picked, why)
            if wanted == self._choices:
                return
            self._choices = wanted
            self._filling = True
            for child in self.choice.get_children():
                self.choice.remove(child)
            nothing = Gtk.RadioButton()                  # never shown: it is the choice while no place is picked
            for tag, text in buttons:
                button = Gtk.RadioButton.new_with_label_from_widget(nothing, text)
                button.set_mode(False)                   # drawn as a button that stays pressed
                button.set_tooltip_text(tag)
                button.set_active(tag == self.picked)
                button.connect("toggled", self._chosen, tag)
                self.choice.pack_start(button, False, False, 0)
            self.choice.pack_start(wrapped(_span(why, "warn", True)), True, True, 0)
            self.choice.show_all()
            self._filling = False

        def _chosen(self, button, tag: str) -> None:
            if self._filling or not button.get_active():
                return
            self.picked = tag
            self._on_pick(tag)

        def _draw_switches(self, places: Sequence[lop.Place], can_switch: bool) -> None:
            wanted = (tuple(places), can_switch)
            if wanted == self._switched:
                return
            self._switched = wanted
            for child in self.switch_grid.get_children():
                self.switch_grid.remove(child)
            for row, place in enumerate(places):
                box = Gtk.CheckButton()
                box.set_active(place.on)
                box.set_sensitive(can_switch)
                box.set_tooltip_text(SWITCH_TIP)
                box.connect("toggled", self._moved, place.tag)
                label = Gtk.Label(xalign=0)
                label.set_markup(_span(lop.switch_text(place), "" if place.on else "dim"))
                label.set_tooltip_text(place.tag)
                self.switch_grid.attach(box, 0, row, 1, 1)
                self.switch_grid.attach(label, 1, row, 1, 1)
            self.switch_grid.show_all()

        def _moved(self, box, tag: str) -> None:
            self._switched = None                        # drawn again from the file, whatever comes of it
            self._on_switch(tag, box.get_active())

        def _draw_clocks(self, clocks: Optional[Sequence[lop.Clock]]) -> None:
            # The rows stay in place while only the times change, so that a click on Cancel is never lost.
            keys = None if clocks is None else [(c.order_id, c.can_cancel) for c in clocks]
            if keys != self._row_keys or not self.clock_grid.get_children():
                self._row_keys, self._rows = keys, {}
                for child in self.clock_grid.get_children():
                    self.clock_grid.remove(child)
                if not clocks:
                    self.clock_grid.attach(wrapped(_span(*lop.no_clocks(clocks is not None))), 0, 0, 1, 1)
                for row, clock in enumerate(clocks or ()):
                    time_label, text_label = Gtk.Label(xalign=0), wrapped()
                    text_label.set_hexpand(True)
                    self.clock_grid.attach(time_label, 0, row, 1, 1)
                    self.clock_grid.attach(text_label, 1, row, 1, 1)
                    if clock.can_cancel:
                        cancel = Gtk.Button(label="Cancel…")
                        cancel.set_valign(Gtk.Align.CENTER)
                        cancel.set_tooltip_text("Asks first. Only before a can is loaded.")
                        cancel.connect("clicked", lambda _b, ident=clock.order_id: self._on_cancel(ident))
                        self.clock_grid.attach(cancel, 2, row, 1, 1)
                    self._rows[clock.order_id] = (time_label, text_label)
                self.clock_grid.show_all()
            for clock in clocks or ():
                time_label, text_label = self._rows[clock.order_id]
                beside, role = lop.clock_label(clock)
                time_label.set_markup(_span(clock.layout, role, True, "x-large")
                                      + (f" {_span(beside, 'dim', False, 'small')}" if beside else ""))
                text_label.set_markup(f"{_span(clock.who, '', True)}  {_span(f'order {clock.order_id}', 'dim')}  "
                                      f"{_span(clock.note)}\n{_span(clock.scale, 'dim', False, 'small')}")

    _CLASS = PlacesBox
    return _CLASS
