"""Tests for the GTK side of KITT LINK's panels (alarms, stops, places and clocks, run mode): what a click does,
and that nothing a person has chosen is lost when the panel is drawn again. Made-up data only.

Skipped without GTK 3 or a display (as on CI)."""

import dataclasses
import datetime as dt
import unittest
from unittest import mock

from services.pi_services import link_alarms as la
from services.pi_services import link_order_places as lop
from services.pi_services import link_run_mode as lrm
from services.pi_services import link_stops as ls

try:
    import gi

    gi.require_version("Gtk", "3.0")
    from gi.repository import Gtk

    READY = Gtk.init_check([])[0]
except (ImportError, ValueError):
    READY = False

B, C = "ELEV-UNLOAD-01", "ELEV-UNLOAD-03"


def widgets(parent, kind) -> list:
    """Every ``kind`` inside ``parent``, in order."""
    out = []
    for child in parent.get_children() if isinstance(parent, Gtk.Container) else []:
        out += ([child] if isinstance(child, kind) else []) + widgets(child, kind)
    return out


@unittest.skipUnless(READY, "needs GTK 3 and a display")
class HeaderTests(unittest.TestCase):
    def test_a_long_warning_wraps_and_is_never_cut(self) -> None:
        from gi.repository import Pango
        from services.pi_services import link_monitor_gui as gui

        label = Gtk.Label()
        label.show()                                      # a hidden label measures 0
        label.set_line_wrap(True)
        label.set_line_wrap_mode(Pango.WrapMode.WORD_CHAR)
        gui.fit_header_text(label, "skipped: 645", gui.WARNING_CHARS)
        one_line = label.get_preferred_height()[1]
        gui.fit_header_text(label, "not saved: no room left on the disk &amp; " * 8, gui.WARNING_CHARS)
        least = label.get_preferred_width()[0]
        self.assertLess(least, 500)                       # it leaves room for the alarm button
        self.assertGreater(label.get_preferred_height_for_width(least)[1], 3 * one_line)
        self.assertFalse(label.get_layout().is_ellipsized())


@unittest.skipUnless(READY, "needs GTK 3 and a display")
class PlacesTests(unittest.TestCase):
    def setUp(self) -> None:
        from services.pi_services import link_order_places_gui as gui

        self.picks, self.switches, self.cancels = [], [], []
        self.box = gui.places_box_class()(self.picks.append, lambda tag, on: self.switches.append((tag, on)),
                                          self.cancels.append)
        places, problem = lop.load_places()
        self.assertEqual(problem, "")
        self.one = places
        self.two = tuple(dataclasses.replace(p, on=True) if p.tag == C else p for p in places)

    def choices(self) -> list:
        return widgets(self.box.choice, Gtk.RadioButton)

    def test_the_only_place_is_picked(self) -> None:
        self.box.update(self.one, "", [], False)
        self.assertEqual((self.box.picked, [b.get_active() for b in self.choices()]), (B, [True]))

    def test_with_two_places_a_person_chooses(self) -> None:
        self.box.update(self.two, "", [], False)
        self.assertEqual((self.box.picked, [b.get_active() for b in self.choices()]), ("", [False, False]))
        self.assertIn(lop.CHOOSE_FIRST, [w.get_text() for w in widgets(self.box.choice, Gtk.Label)])
        last = self.choices()[-1]
        last.clicked()
        self.assertEqual((self.box.picked, self.picks), (C, [C]))
        self.box.update(self.two, "", [], False)
        self.assertEqual([b.get_active() for b in self.choices()], [False, True])      # still pressed
        self.assertNotIn(lop.CHOOSE_FIRST, [w.get_text() for w in widgets(self.box.choice, Gtk.Label)])
        self.choices()[0].clicked()
        self.assertEqual((self.box.picked, self.picks), (B, [C, B]))                   # one call per choice
        self.choices()[1].clicked()
        self.box.update(self.one, "", [], False)                                       # C was switched off
        self.assertEqual(self.box.picked, B)

    def test_a_refused_switch_goes_back(self) -> None:
        self.box.update(self.one, "", [], True)
        boxes = widgets(self.box.switch_grid, Gtk.CheckButton)
        self.assertTrue(all(b.get_sensitive() for b in boxes))
        moved = [p.tag for p in self.one].index(C)
        ordered = sorted(boxes, key=lambda b: self.box.switch_grid.child_get_property(b, "top-attach"))
        ordered[moved].clicked()
        self.assertEqual(self.switches, [(C, True)])
        self.box.update(self.one, "", [], True)                                        # the file did not change
        boxes = widgets(self.box.switch_grid, Gtk.CheckButton)
        self.assertEqual(sum(b.get_active() for b in boxes), 2)
        self.assertEqual(self.switches, [(C, True)])
        self.box.update(self.one, "", [], False)
        self.assertFalse(any(b.get_sensitive() for b in widgets(self.box.switch_grid, Gtk.CheckButton)))

    def test_the_cancel_button_stays_while_the_time_runs(self) -> None:
        clocks = [dataclasses.replace(c, can_cancel=True) for c in lop.demo_clocks(self.one)]
        self.box.update(self.one, "", clocks, False)
        before = widgets(self.box.clock_grid, Gtk.Button)
        self.box.update(self.one, "", [dataclasses.replace(c, layout="9:59") for c in clocks], False)
        after = widgets(self.box.clock_grid, Gtk.Button)
        self.assertEqual([id(b) for b in before], [id(b) for b in after])
        texts = " ".join(w.get_text() for w in widgets(self.box.clock_grid, Gtk.Label))
        self.assertIn("9:59", texts)
        after[0].clicked()
        self.assertEqual(len(self.cancels), 1)
        self.box.update(self.one, "", None, False)
        self.assertIn("Orders not known", widgets(self.box.clock_grid, Gtk.Label)[0].get_text())


@unittest.skipUnless(READY, "needs GTK 3 and a display")
class StopTests(unittest.TestCase):
    def test_the_panel(self) -> None:
        from services.pi_services import link_stops_gui as gui

        asked = []
        panel = gui.stops_panel_class()(lambda ids: asked.append(ids) or (False, "Refused <b>."))
        view = ls.demo_view()
        panel.update(view)
        self.assertIn("STOPPED: Wall lift", panel.text.get_text())
        panel.button.clicked()
        self.assertEqual(asked, [["demo-1", "demo-2"]])
        self.assertEqual(panel.result.get_text(), "Refused <b>.")            # shown as text, not as markup
        acked = dataclasses.replace(view, stops=tuple(dataclasses.replace(s, acked="by Pat") for s in view.stops))
        panel.update(acked)
        self.assertFalse(panel.button.get_sensitive())
        self.assertIn("STOPPED: Wall lift", panel.text.get_text())
        panel.update(dataclasses.replace(view, stops=()))
        self.assertFalse(panel.button.get_visible())

    def test_the_banner(self) -> None:
        from services.pi_services import link_stops_gui as gui

        banner = gui.stop_banner_class()()
        banner.update("STOPPED: A & B", "alert")
        context = banner.get_style_context()
        self.assertEqual((banner.get_visible(), banner.label.get_text(), context.has_class("kitt-stopped")),
                         (True, "STOPPED: A & B", True))
        banner.update("LAST KNOWN STOP", "warn")
        self.assertEqual((context.has_class("kitt-stopped"), context.has_class("kitt-stop-unsure")), (False, True))
        banner.update("", "")
        self.assertFalse(banner.get_visible())


@unittest.skipUnless(READY, "needs GTK 3 and a display")
class AlarmTests(unittest.TestCase):
    def setUp(self) -> None:
        from services.pi_services import link_alarms_gui as gui

        self.asked = []
        self.tab = gui.alarms_tab_class()(lambda keys, note: self.asked.append((keys, note)) or (True, la.ACK_DONE))
        window = Gtk.Window()                    # the question opens over the window the tab is in
        window.add(self.tab)
        self.addCleanup(window.destroy)
        self.alarms = la.demo_alarms()
        self.tab.update(self.alarms, self.alarms)

    def details(self) -> str:
        return "\n".join(w.get_text() for w in widgets(self.tab.detail, Gtk.Label))

    def test_a_selection_stays_while_the_times_change(self) -> None:
        self.assertIn("Select an alarm", self.details())
        self.tab.select("mega-silent")
        self.assertIn("Mega link silent or down", self.details())
        later = [dataclasses.replace(a, last_at=a.last_at + 60) for a in self.alarms]
        self.tab.update(later, later)
        self.assertEqual(self.tab._picked(), ["mega-silent"])
        self.assertEqual([row[5] for row in self.tab.store], [la.cells(a)[0][5] for a in later])
        self.tab.update(later[1:], later)                                    # another row goes
        self.assertEqual(self.tab._picked(), ["mega-silent"])
        self.assertIn("Mega link silent or down", self.details())
        self.tab.update([], later)
        self.assertEqual((len(self.tab.store), self.details()), (0, ""))
        self.assertFalse(self.tab.ack_button.get_sensitive())

    def test_the_filters(self) -> None:
        self.tab.severities[la.WARNING].set_active(False)
        self.assertEqual({row[0] for row in self.tab.store}, {"CRITICAL", "INFO"})

    def test_acknowledge_asks_first(self) -> None:
        self.tab.select("track-overload:A")
        with mock.patch.object(Gtk.MessageDialog, "run", return_value=Gtk.ResponseType.CANCEL):
            self.tab.ack_button.clicked()
        self.assertEqual(self.asked, [])
        with mock.patch.object(Gtk.MessageDialog, "run", return_value=Gtk.ResponseType.OK):
            self.tab.ack_button.clicked()
        self.assertEqual(self.asked, [({"track-overload:A": 1}, "")])
        self.assertEqual(self.tab.result.get_text(), la.ACK_DONE)

    def test_the_problem_line(self) -> None:
        self.tab.set_problem("The alarm log cannot be written.")
        self.assertTrue(self.tab.problem.get_visible())
        self.tab.set_problem("")
        self.assertFalse(self.tab.problem.get_visible())


@unittest.skipUnless(READY, "needs GTK 3 and a display")
class RunModeTests(unittest.TestCase):
    def test_the_page_shows_the_lock_and_has_no_control(self) -> None:
        from services.pi_services import link_run_mode_gui as gui

        page = gui.run_mode_page_class()(demo=True)
        acc = lrm.load_acceptance(lrm.ACCEPTANCE_FILE, dt.date(2026, 12, 25))
        page.update(acc, lrm.estop_states(lrm.demo_record()))
        page.update(acc, lrm.estop_states(lrm.read_estops(None, 0.0)))
        texts = [w.get_text() for w in widgets(page, Gtk.Label)]
        self.assertTrue(any("Normal: LOCKED" in t for t in texts))
        self.assertEqual(texts.count("source not built"), 10)
        self.assertEqual(widgets(page, (Gtk.Button, Gtk.Entry, Gtk.Switch)), [])


if __name__ == "__main__":
    unittest.main()
