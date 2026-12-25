"""The cirKITT Designer tab's Test panel: PASSIVE commissioning (cirkitt_test.py).

A person does each step at the layout; the panel watches what KITT LINK already hears, or takes a
typed meter reading or a yes/no answer. It sends nothing to any board, opens no port and starts no
process (cirKITT is advice only, D-229). Watch steps use KITT LINK's MONOTONIC clock and pass only on
a report from this power-on, after Start (cirkitt_test.watch). Stage changes go into a test draft
with a strict line in the admin audit and are exported as a patch outside every git working tree;
the repository's inventory.toml and occupancy.toml are never written. "Confirmed working" needs the
owner's name and the owner's own evidence. Times are shown in UTC (D-358).

A developer-mode feature (docs/permission-modes.md, X12: record commissioning results, strict audit),
inside the developer-mode cirKITT tab. Mark tested, Confirm, Save and Export each ask the session's
guard first (developer mode, then may_output: a remote view-only session is refused, D-497), and
again after any dialog.

GTK 3 through the caller's gi modules.
"""

from __future__ import annotations

import pathlib
import time
from typing import Callable, Dict, List, Optional, Tuple

from services.pi_services import cirkitt_edit as ed
from services.pi_services import cirkitt_test as ct

RESULT_COLOURS = {ct.PASS: "#1A7F37", ct.FAIL: "#C62828", ct.WAITING: "#B45309", ct.NOT_RUN: "#5F5F5F"}


class TestPanel:
    def __init__(self, Gtk, model, live_source: Optional[Callable], draft_dir: Optional[pathlib.Path],
                 parent: Callable[[], object], recorder: Optional[ct.Recorder] = None) -> None:
        from gi.repository import GLib
        self.Gtk, self.GLib = Gtk, GLib
        self.model, self.live_source, self.parent = model, live_source, parent
        self.recorder = recorder                 # KITT LINK's session: guard, strict audit, user
        self.folder = pathlib.Path(draft_dir) / "test" if draft_dir else None
        self.draft: Optional[ct.TestDraft] = None
        self.steps: List[ct.Step] = []
        self.results: Dict[str, ct.Outcome] = {}
        self.running: Optional[Tuple[ct.Step, float, int]] = None     # step, Start (monotonic), timer token
        self.token = 0
        self.box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4)
        head = Gtk.Label(xalign=0)
        head.set_line_wrap(True)
        head.set_markup('<span foreground="#1565C0" weight="bold">TEST · PASSIVE COMMISSIONING</span>  '
                        '<span foreground="#5F5F5F">You do each step at the layout; KITT only watches what KITT LINK '
                        'already hears, or takes your reading. Nothing is sent to any board. Stage changes go to a '
                        'test draft with a line in the admin audit and are exported as a patch; the repository files are never '
                        'written. Live-test rules apply to you (test track: one person; full layout: two people and '
                        'the e-stop).</span>')
        self.box.pack_start(head, False, False, 0)
        self.store = Gtk.ListStore(str, str, str, str, str, str)       # step id, item, step, kind, result, evidence
        self.view = Gtk.TreeView(model=self.store)
        for i, heading in enumerate(("Item", "Step", "Kind", "Result", "Evidence"), start=1):
            renderer = Gtk.CellRendererText()
            column = Gtk.TreeViewColumn(heading, renderer, text=i)
            if heading == "Result":
                column.set_cell_data_func(renderer, self._colour_result)
            column.set_resizable(True)
            self.view.append_column(column)
        self.view.get_selection().connect("changed", lambda *_a: self._show_step())
        scroll = Gtk.ScrolledWindow()
        scroll.add(self.view)
        self.box.pack_start(scroll, True, True, 0)
        self.instructions = Gtk.Label(xalign=0)
        self.instructions.set_line_wrap(True)
        self.instructions.set_selectable(True)
        self.box.pack_start(self.instructions, False, False, 0)
        row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        self.start_button = Gtk.Button(label="Start watching")
        self.reading = Gtk.Entry()
        self.reading.set_placeholder_text("ohms, or 'open'")
        self.reading.set_width_chars(12)
        self.record_button = Gtk.Button(label="Record reading")
        self.note = Gtk.Entry()
        self.note.set_placeholder_text("what you saw")
        self.yes_button, self.no_button = Gtk.Button(label="Yes, it works"), Gtk.Button(label="No")
        for widget in (self.start_button, self.reading, self.record_button, self.note, self.yes_button, self.no_button):
            row.pack_start(widget, False, False, 0)
        self.box.pack_start(row, False, False, 0)
        actions = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        self.tested_button = Gtk.Button(label="Mark item tested")
        self.confirm_button = Gtk.Button(label="Owner confirms working…")
        self.save_button = Gtk.Button(label="Save test draft")
        self.export_button = Gtk.Button(label="Export patch…")
        self.discard_button = Gtk.Button(label="Discard test draft")
        for widget in (self.tested_button, self.confirm_button, self.save_button, self.export_button, self.discard_button):
            actions.pack_start(widget, False, False, 0)
        self.box.pack_start(actions, False, False, 0)
        self.status = Gtk.Label(xalign=0)
        self.status.set_line_wrap(True)
        self.status.set_selectable(True)
        self.box.pack_start(self.status, False, False, 0)
        self.start_button.connect("clicked", self._start)
        self.record_button.connect("clicked", self._record)
        self.yes_button.connect("clicked", lambda *_a: self._answer(True))
        self.no_button.connect("clicked", lambda *_a: self._answer(False))
        self.tested_button.connect("clicked", self._mark_tested)
        self.confirm_button.connect("clicked", self._confirm)
        self.save_button.connect("clicked", self._save)
        self.export_button.connect("clicked", self._export)
        self.discard_button.connect("clicked", self._discard)
        self.refresh()

    # -- state -----------------------------------------------------------------------------------

    def refresh(self, reset: bool = True) -> None:
        """Steps again from the inventory (the test draft's, once a stage has changed) and the wiring.
        ``reset`` (a wiring or inventory reload): every step result and any running watch are cleared,
        so a result taken against the old gauge, length or stage never feeds Mark tested or Confirm.
        After a stage change in this panel the results are kept (reset=False)."""
        if reset:
            self.results.clear()
            self.running = None
        try:
            if self.draft is None:
                self.draft = ct.start_draft()
            inv = self.draft.inventory()
        except Exception as exc:
            self.store.clear()
            self.status.set_text(f"Test cannot start: {type(exc).__name__}: {exc}")
            return
        self.steps = ct.steps_for(inv, self.model.wiring, ct.detector_blocks(), ct.detector_districts(),
                                  ct.duplicate_detectors())
        self.store.clear()
        for step in self.steps:
            outcome = self.results.get(step.id)
            self.store.append([step.id, step.item, step.title, step.kind,
                               outcome.result if outcome else ct.NOT_RUN, outcome.evidence if outcome else ""])
        self._status()
        self._show_step()

    def _status(self, message: str = "", error: bool = False) -> None:
        changes = len(self.draft.changes) if self.draft else 0
        text = (f"{len(self.steps)} steps for {len({s.item for s in self.steps})} installed or tested items. "
                f"Test draft: {changes} stage change(s)" + (", not in the repository until the patch is applied."
                                                           if changes else "."))
        if self.recorder is None:
            text += " No KITT LINK admin session: stage changes, Save and Export are refused here."
        if message:
            text += ("  REFUSED: " if error else "  ") + message
        self.status.set_text(text)

    def _colour_result(self, column, cell, store, it, _data=None) -> None:
        cell.set_property("foreground", RESULT_COLOURS.get(store[it][4], "#202020"))

    def _selected(self) -> Optional[ct.Step]:
        store, it = self.view.get_selection().get_selected()
        if it is None:
            return None
        return next((s for s in self.steps if s.id == store[it][0]), None)

    def _show_step(self) -> None:
        step = self._selected()
        for widget in (self.start_button, self.reading, self.record_button, self.note, self.yes_button, self.no_button):
            widget.set_sensitive(False)
        self.tested_button.set_sensitive(step is not None)
        self.confirm_button.set_sensitive(step is not None)
        if step is None:
            self.instructions.set_text("Pick a step. Do: what you do at the layout. Expect: what KITT must see.")
            return
        self.instructions.set_text(f"Do: {step.do}\nExpect: {step.expect}")
        if step.kind == "watch":
            self.start_button.set_sensitive(self.live_source is not None)
        elif step.kind == "typed":
            self.reading.set_sensitive(True)
            self.record_button.set_sensitive(True)
        else:
            self.note.set_sensitive(True)
            self.yes_button.set_sensitive(True)
            self.no_button.set_sensitive(True)

    def _set(self, step: ct.Step, result: str, evidence: str, power_mono: Optional[float] = None) -> None:
        self.results[step.id] = ct.Outcome(result, ct.utc_text(), evidence, power_mono)
        for row in self.store:
            if row[0] == step.id:
                row[4], row[5] = result, evidence
        self._status()

    # -- steps -----------------------------------------------------------------------------------

    def _start(self, *_args) -> None:
        step = self._selected()
        if step is None or self.live_source is None:
            return
        _state, now, _fmt = self.live_source()         # now: KITT LINK's monotonic clock
        self.token += 1                                 # a running watch's timer stops at its next tick
        self.running = (step, now, self.token)
        self._set(step, ct.WAITING, f"watching since {ct.utc_clock(time.time())}")
        self.GLib.timeout_add(500, self._tick, self.token)

    def _tick(self, token: int = 0) -> bool:
        if self.running is None or self.running[2] != token:
            return False                                 # discarded, or another step was started
        step, started, _token = self.running
        try:
            state, now, _fmt = self.live_source()
            result, evidence = ct.watch(step, state, started, now)
        except Exception as exc:
            self.running = None
            self._set(step, ct.FAIL, f"could not read KITT LINK's state: {exc}")
            return False
        if result == ct.WAITING:
            return True
        self.running = None
        self._set(step, result, evidence, ct.power_on(state)[0])   # the power-on it was taken under
        return False

    def _current_power(self) -> Optional[float]:
        try:
            return ct.power_on(self.live_source()[0])[0] if self.live_source else None
        except Exception:
            return None

    def _record(self, *_args) -> None:
        step = self._selected()
        if step is None or step.kind != "typed" or self._refused(ct.ANSWER):     # F9-M4: a reading only
            return
        text = self.reading.get_text().strip().lower()
        try:
            ohm = None if text in ("open", "ol", "inf") else float(text)
        except ValueError:
            self._status("type a reading in ohms, or 'open'", error=True)
            return
        if ohm is not None and not (ohm >= 0 and ohm < 1e12):
            self._status("type a reading in ohms, or 'open'", error=True)
            return
        self._set(step, *ct.check_reading(step, ohm))

    def _answer(self, yes: bool) -> None:
        step = self._selected()
        if step is None or step.kind != "manual" or self._refused(ct.ANSWER):    # F9-M4: a by-eye step only
            return
        if step.refusal:                               # V6-N1: a refused step takes no answer
            self._status(step.refusal, error=True)
            return
        note = self.note.get_text().strip()
        if not note:
            self._status("say what you saw in the note first", error=True)
            return
        who = self.recorder.user() if self.recorder else "no session"
        self._set(step, ct.PASS if yes else ct.FAIL, f"by eye ({who}): {note}")

    # -- stage changes ---------------------------------------------------------------------------

    def _refused(self, what: str) -> bool:
        """Ask the guard (developer mode, D-497); show the refusal and return True when refused."""
        why = ct.refused(self.recorder, what)
        if why:
            self._status(why, error=True)
        return bool(why)

    def _mark_tested(self, *_args) -> None:
        step = self._selected()
        if step is None or self._refused(ct.MARK_TESTED):
            return
        try:
            self.draft.change_stage(step.item, "tested", "", self.recorder, step_results=self.results, steps=self.steps,
                                    power_mono=self._current_power())
        except ct.TestError as exc:
            self._status(str(exc), error=True)
            return
        self.refresh(reset=False)
        self._status(f"{step.item} marked tested in the test draft (admin audit line written).")

    def _confirm(self, *_args) -> None:
        Gtk = self.Gtk
        step = self._selected()
        if step is None or self._refused(ct.CONFIRM):
            return
        dialog = Gtk.Dialog(title=f"Owner confirms {step.item} working", transient_for=self.parent(), modal=True)
        dialog.add_buttons("Cancel", Gtk.ResponseType.CANCEL, "Confirm", Gtk.ResponseType.OK)
        grid = Gtk.Grid(row_spacing=6, column_spacing=10)
        grid.set_border_width(10)
        owner, evidence = Gtk.Entry(), Gtk.Entry()
        owner.set_placeholder_text("the owner's name")
        evidence.set_placeholder_text("what the owner saw, in the owner's words")
        evidence.set_width_chars(48)
        grid.attach(Gtk.Label(label="Confirmed working only on the owner's word and evidence, never from a reading alone.",
                              xalign=0), 0, 0, 2, 1)
        for i, (label, widget) in enumerate((("Owner", owner), ("Evidence", evidence)), start=1):
            grid.attach(Gtk.Label(label=label, xalign=1), 0, i, 1, 1)
            grid.attach(widget, 1, i, 1, 1)
        dialog.get_content_area().add(grid)
        dialog.show_all()
        try:
            if dialog.run() != Gtk.ResponseType.OK:
                return
            owner_text, evidence_text = owner.get_text(), evidence.get_text()
        finally:
            dialog.destroy()
        sensor = ""
        item = self.draft.inventory().item(step.item)
        channel = ct.detector_channel(item) if item else None
        if channel:
            sensor = f"mega:{channel}"
        try:
            # change_stage asks the guard again: developer mode may have ended during the dialog
            self.draft.change_stage(step.item, "confirmed", evidence_text, self.recorder, owner=owner_text, sensor=sensor,
                                    step_results=self.results, steps=self.steps, power_mono=self._current_power())
        except ct.TestError as exc:
            self._status(str(exc), error=True)
            return
        self.refresh(reset=False)
        self._status(f"{step.item} confirmed working in the test draft" + (f", and {sensor} commissioned" if sensor else "")
                     + " (admin audit line written).")

    def _save(self, *_args) -> None:
        if self.folder is None or self.draft is None:
            self._status("no folder to save the test draft in", error=True)
            return
        try:
            self._status(f"Test draft saved in {self.draft.save(self.folder, self.recorder)}.")
        except ct.TestError as exc:
            self._status(str(exc), error=True)
        except (OSError, ValueError) as exc:
            self._status(f"save failed: {exc}", error=True)

    def _export(self, *_args) -> None:
        Gtk = self.Gtk
        if self.draft is None or not self.draft.diff():
            self._status("nothing to export: no stage has changed", error=True)
            return
        if self._refused(ct.EXPORT):
            return
        dialog = Gtk.FileChooserDialog(title="Export the test results as a patch", transient_for=self.parent(),
                                       action=Gtk.FileChooserAction.SAVE)
        dialog.add_buttons("Cancel", Gtk.ResponseType.CANCEL, "Export", Gtk.ResponseType.OK)
        dialog.set_current_name("cirkitt-test.patch")
        dialog.set_do_overwrite_confirmation(True)
        try:
            ed.PATCH_DIR.mkdir(parents=True, exist_ok=True)
            dialog.set_current_folder(str(ed.PATCH_DIR))
        except OSError:
            pass
        try:
            if dialog.run() != Gtk.ResponseType.OK or not dialog.get_filename():
                return
            path = pathlib.Path(dialog.get_filename())
        finally:
            dialog.destroy()
        try:
            written = self.draft.export_patch(path, self.recorder)     # the guard again, after the dialog
        except (ct.TestError, ed.EditError) as exc:
            self._status(str(exc), error=True)
            return
        except (OSError, ValueError) as exc:
            self._status(f"export failed: {exc}", error=True)
            return
        self._status(f"Patch written to {written}. Apply it in a worktree (git apply) and open a pull request.")

    def _discard(self, *_args) -> None:
        self.draft = None
        self.results.clear()
        self.running = None
        self.refresh()
        self._status("Test draft discarded (the admin audit keeps what was recorded).")
