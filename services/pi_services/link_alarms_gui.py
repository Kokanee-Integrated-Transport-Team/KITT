"""The Alarms tab of KITT LINK (GTK 3): the table, the selected alarm's details and Acknowledge.

Every text, colour role and choice of rows comes from link_alarms.py; nothing is decided here. Acknowledge
only calls the function it is given, which writes the alarm log: nothing on the layout is reset. Python 3.11
compatible. Needs PyGObject with GTK 3 (``alarms_tab_class()`` imports it).
"""

from __future__ import annotations

import html
from typing import Callable, Dict, List, Sequence, Tuple

from services.pi_services import link_alarms as la

COLOURS = {"bad": "#C62828", "warn": "#B45309", "good": "#1A7F37", "info": "#0B6E99", "dim": "#6B6B6B"}
ALERT_BACKGROUND = "#C62828"
COLUMNS = (("Severity", 0), ("State", 0), ("Alarm", 40), ("Source", 0), ("First seen (UTC)", 0),
           ("Last seen (UTC)", 0), ("Count", 0))
TABLE_HEIGHT, DETAIL_HEIGHT = 120, 190     # the table never gets smaller; longer details scroll
PICK_ONE = "Select an alarm for its details and what to do."
KEY, COLOUR = len(COLUMNS), len(COLUMNS) + 1          # the hidden columns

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


def alarms_tab_class():
    """The AlarmsTab class (built once, after GTK 3 is loaded)."""
    global _CLASS
    if _CLASS is not None:
        return _CLASS
    import gi

    gi.require_version("Gtk", "3.0")
    from gi.repository import Gtk, Pango

    def wrapped(markup: str = ""):
        label = Gtk.Label(xalign=0, yalign=0)
        label.set_line_wrap(True)
        label.set_line_wrap_mode(Pango.WrapMode.WORD_CHAR)
        label.set_markup(markup)
        return label

    class AlarmsTab(Gtk.Box):
        """The whole tab. ``on_ack(shown, note)`` acknowledges and returns (done, message); ``shown`` is
        link_alarms.to_acknowledge. ``demo``: the heading says that the data is made up."""

        def __init__(self, on_ack: Callable[[Dict[str, int], str], Tuple[bool, str]], demo: bool = False) -> None:
            super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=6)
            self.set_border_width(8)
            self._on_ack = on_ack
            self._alarms: Sequence[la.Alarm] = ()
            self._history: Sequence[la.Alarm] = ()
            self._rows: List[la.Alarm] = []
            self._drawn = None
            self._filling = False

            bar = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
            title = Gtk.Label(xalign=0)
            title.set_markup(_span((la.DEMO_PREFIX if demo else "") + "ALARMS", "", True, "large"))
            bar.pack_start(title, False, False, 0)
            active = Gtk.RadioButton.new_with_label_from_widget(None, "Active")
            self.everything = Gtk.RadioButton.new_with_label_from_widget(active, "All history")
            for button in (active, self.everything):
                bar.pack_start(button, False, False, 0)
            self.everything.connect("toggled", lambda _b: self._draw())
            self.severities = {}
            for severity in la.SEVERITIES:
                box = Gtk.CheckButton(label=severity.capitalize())
                box.set_active(True)
                box.connect("toggled", lambda _b: self._draw())
                bar.pack_start(box, False, False, 0)
                self.severities[severity] = box
            self.ack_button = Gtk.Button(label="Acknowledge…")
            self.ack_button.set_tooltip_text("Marks the selected alarms, or all shown, as seen. Nothing on the "
                                             "layout is reset.")
            self.ack_button.connect("clicked", lambda _b: self._acknowledge())
            bar.pack_end(self.ack_button, False, False, 0)
            self.pack_start(bar, False, False, 0)

            self.store = Gtk.ListStore(*[str] * (len(COLUMNS) + 2))
            self.table = Gtk.TreeView(model=self.store)
            self.table.get_selection().set_mode(Gtk.SelectionMode.MULTIPLE)
            self.table.get_selection().connect("changed", lambda _s: self._show_detail())
            for number, (name, width) in enumerate(COLUMNS):
                cell = Gtk.CellRendererText()
                if width:
                    cell.set_property("ellipsize", Pango.EllipsizeMode.END)
                    cell.set_property("width-chars", width)
                column = Gtk.TreeViewColumn(name, cell, text=number, foreground=COLOUR)
                column.set_resizable(True)
                column.set_expand(bool(width))
                self.table.append_column(column)
            scroll = Gtk.ScrolledWindow()
            scroll.set_policy(Gtk.PolicyType.AUTOMATIC, Gtk.PolicyType.AUTOMATIC)
            scroll.set_min_content_height(TABLE_HEIGHT)
            scroll.add(self.table)
            self.pack_start(scroll, True, True, 0)

            self.pack_start(wrapped(_span(*la.SOURCE_NOT_BUILT)), False, False, 0)
            self.problem = wrapped()
            self.problem.set_no_show_all(True)
            self.pack_start(self.problem, False, False, 0)
            self.result = wrapped()
            self.pack_start(self.result, False, False, 0)
            self.detail = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
            detail_scroll = Gtk.ScrolledWindow()
            detail_scroll.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
            detail_scroll.set_propagate_natural_height(True)
            detail_scroll.set_max_content_height(DETAIL_HEIGHT)
            detail_scroll.add(self.detail)
            self.pack_start(detail_scroll, False, False, 0)

        def update(self, alarms: Sequence[la.Alarm], history: Sequence[la.Alarm]) -> None:
            """Show the newest lists (AlarmBook.alarms and history). Redrawn only when something changed."""
            self._alarms, self._history = alarms, history
            self._draw()

        def set_problem(self, text: str) -> None:
            """What is wrong with the alarm log or the list itself; "" hides the line."""
            self.problem.set_markup(_span(text, "bad", True))
            self.problem.set_visible(bool(text))

        def select(self, key: str) -> None:
            """Select the alarm with this key, if it is shown."""
            for row in self.store:
                if row[KEY] == key:
                    self.table.get_selection().select_iter(row.iter)

        def _picked(self) -> List[str]:
            model, paths = self.table.get_selection().get_selected_rows()
            return [model[path][KEY] for path in paths]

        def _draw(self) -> None:
            self._rows = la.shown(self._alarms, self._history, self.everything.get_active(),
                                  [s for s, box in self.severities.items() if box.get_active()])
            wanted = [(alarm.key, la.cells(alarm)) for alarm in self._rows]
            if self._drawn is not None and [k for k, _ in wanted] == [k for k, _ in self._drawn]:
                # The same rows (an active alarm's last time changes every second): the selection stays as it is.
                changed = wanted != self._drawn
                for row, (_key, (cells, role)) in zip(self.store, wanted):
                    for column, value in enumerate([*cells, _key, COLOURS.get(role, COLOURS["warn"])]):
                        if row[column] != value:
                            row[column] = value
                self._drawn = wanted
                if changed or not self.detail.get_children():
                    self._show_detail()
            else:
                picked = set(self._picked())
                selection = self.table.get_selection()
                self._filling = True
                self.store.clear()
                for key, (cells, role) in wanted:
                    row = self.store.append([*cells, key, COLOURS.get(role, COLOURS["warn"])])
                    if key in picked:
                        selection.select_iter(row)
                self._filling = False
                self._drawn = wanted
                self._show_detail()
            self.ack_button.set_sensitive(bool(la.to_acknowledge(self._rows, self._picked())))

        def _show_detail(self) -> None:
            if self._filling:
                return
            for child in self.detail.get_children():
                self.detail.remove(child)
            picked = self._picked()
            for alarm in [a for a in self._rows if a.key in picked][:1]:
                for text, role in la.detail(alarm):
                    self.detail.pack_start(wrapped(_span(text, role)), False, False, 0)
            if self._rows and not self.detail.get_children():
                self.detail.pack_start(wrapped(_span(PICK_ONE, "dim")), False, False, 0)
            self.detail.show_all()
            self.ack_button.set_sensitive(bool(la.to_acknowledge(self._rows, picked)))

        def _acknowledge(self) -> None:
            # Fixed before the dialog opens: what arrives while it is open has not been seen, and is left alone.
            shown = la.to_acknowledge(self._rows, self._picked())
            keys = list(shown)
            if not keys:
                return
            names = "\n".join(la.kind_of(key).title for key in keys[:10])
            more = f"\nand {len(keys) - 10} more" if len(keys) > 10 else ""
            dialog = Gtk.MessageDialog(transient_for=self.get_toplevel(), modal=True,
                                       message_type=Gtk.MessageType.QUESTION, buttons=Gtk.ButtonsType.CANCEL,
                                       text=f"Acknowledge {len(keys)} alarm{'s' if len(keys) != 1 else ''}")
            dialog.format_secondary_text(f"{names}{more}\n\nThis records that you have seen them. Nothing on the "
                                         "layout is reset.")
            dialog.add_button("Acknowledge", Gtk.ResponseType.OK)
            note = Gtk.Entry()
            note.set_placeholder_text("Note (optional)")
            note.set_max_length(la.MAX_NOTE)
            dialog.get_content_area().pack_start(note, False, False, 6)
            dialog.show_all()
            answer, text = dialog.run(), note.get_text()
            dialog.destroy()
            if answer == Gtk.ResponseType.OK:
                done, message = self._on_ack(shown, text)
                self.result.set_markup(_span(message, "info" if done else "bad"))

    _CLASS = AlarmsTab
    return _CLASS
