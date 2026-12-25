"""Tests for planned values in cirKITT Designer: a design value is computed with and always says so, and it is
never taken for something fitted, measured or checked. Text only, no hardware."""

import csv
import io
import tomllib
import unittest

from services.pi_services import cirkitt_build as cb
from services.pi_services import cirkitt_checks as cc
from services.pi_services import cirkitt_circuit as ccir
from services.pi_services import cirkitt_edit as ed
from services.pi_services import cirkitt_erc as ce
from services.pi_services import cirkitt_gui as cgui
from services.pi_services import cirkitt_inventory as cinv
from services.pi_services import cirkitt_model as cm
from services.pi_services import cirkitt_scene as cs
from services.pi_services import cirkitt_test as ct
from services.pi_services import cirkitt_usb as cu
from services.pi_services import cirkitt_wire as cw
from services.pi_services import cirkitt_wirechecks as wc
from services.pi_services import kitt_inventory as ki
from services.pi_services import link_system as ls
from tests.unit import test_cirkitt_erc as bench
from tests.unit import test_cirkitt_wirechecks as wire_bench

FACTS = {"awg": 16, "length_m": 1.0, "link": "csb1 -> track", "status": "planned"}


def planned(**facts):
    return wire_bench.wiring(("W1", "csb1:OUT_1", "track:RAIL_1", {**FACTS, **facts}))


class ModelTests(unittest.TestCase):
    def test_planned_is_a_wire_and_place_status(self) -> None:
        self.assertEqual(cm.STATUSES, ("known", "planned", "placeholder"))
        self.assertEqual(planned().wires[0].status, cm.PLANNED)
        w = bench.wiring([], [{"id": "blk", "title": "Block rail", "part": "rail", "ref": "TR2", "status": "planned"}])
        self.assertEqual(w.places["blk"].status, cm.PLANNED)

    def test_records_of_what_is_there_are_never_planned(self) -> None:
        for table in ({"turnout": [{"id": "T1", "status": "planned"}]},
                      {"turnout": [{"id": "T1"}], "short": [{"blocks": ["B1"], "turnouts": {"T1": "closed"},
                                                              "source": "a test", "status": "planned"}]}):
            with self.assertRaisesRegex(cm.ModelError, "status must be one of known, placeholder"):
                cm.parse_wiring(bench.system(), bench.PARTS, [("t.toml", {"schema_version": 1, **table})])

    def test_an_estimated_length_needs_a_length_and_a_yes_or_no(self) -> None:
        self.assertTrue(planned(length_estimated=True).wires[0].length_estimated)
        with self.assertRaisesRegex(cm.ModelError, "true or false"):
            planned(length_estimated="yes")
        with self.assertRaisesRegex(cm.ModelError, "length_m"):
            wire_bench.wiring(("W1", "csb1:OUT_1", "track:RAIL_1", {"length_estimated": True}))


class CheckTests(unittest.TestCase):
    def test_a_planned_pass_is_never_a_bare_ok(self) -> None:
        rows = wc.run(planned())
        self.assertNotIn(cc.OK, {r.verdict for r in rows})
        current = wire_bench.by_check(rows, "W1")["wire current"]
        self.assertEqual((current.verdict, current.shown()), (cc.PLANNED_OK, "OK if built as planned"))
        self.assertIn("not installed, not measured", current.text)

    def test_the_same_wire_known_reads_the_same_numbers(self) -> None:
        plan, known = (wire_bench.by_check(wc.run(planned(status=s)), "W1") for s in ("planned", "known"))
        self.assertEqual(list(plan), list(known))
        for check, row in known.items():
            self.assertFalse(row.planned)
            self.assertEqual(plan[check].verdict, cc.PLANNED_OK if row.verdict == cc.OK else row.verdict)
            if row.verdict in cc.AS_PLANNED:
                self.assertEqual(plan[check].text, row.text.rstrip(".") + "." + wc.PLANNED_TEXT)
        self.assertTrue([r for r in known.values() if r.verdict in cc.AS_PLANNED])

    def test_the_figures_come_from_the_planned_values(self) -> None:
        """16 AWG is 13.17 mOhm/m: 1.15 m at the bench's 5 A trip drops 5 x 1.15 x 0.01317 = 0.076 V one way."""
        drop = wire_bench.by_check(wc.run(planned(awg=16, length_m=1.15)), "W1")["wire voltage drop"]
        self.assertIn("0.08 V", drop.text)
        twice = wire_bench.by_check(wc.run(planned(awg=16, length_m=2.3)), "W1")["wire voltage drop"]
        self.assertIn("0.15 V", twice.text)

    def test_the_circuit_uses_the_planned_resistance(self) -> None:
        built = ccir.build(cm.load_wiring())
        for ident, awg, length in (("W001", 16, 1.15), ("W003", 20, 0.3), ("W005", 20, 1.0)):
            found = [e for e in built.circuit.elements if e.name == built.wire_element[ident]]
            self.assertEqual([round(e.value, 9) for e in found], [round(cw.ohm_per_m(awg) * length, 9)], ident)
        self.assertAlmostEqual(cw.ohm_per_m(16), 0.01317, places=4)
        self.assertEqual({"W004", "W007", "W008"} - set(built.ideal_wires), set())      # no length: not computed

    def test_a_planned_fail_and_warn_keep_their_verdict_and_say_so(self) -> None:
        fail = wire_bench.by_check(wc.run(planned(awg=28)), "W1")["wire at trip current"]
        self.assertEqual((fail.verdict, fail.shown()), (cc.FAIL, "FAIL as planned"))
        warn = wire_bench.by_check(wc.run(planned(awg=20)), "W1")["wire at trip current"]      # D-566
        self.assertEqual((warn.verdict, warn.shown()), (cc.WARN, "WARN as planned"))

    def test_what_is_missing_stays_cannot_check_and_is_named(self) -> None:
        w = wire_bench.wiring(("W1", "csb1:OUT_1", "track:RAIL_1",
                               {"awg": 16, "link": "csb1 -> track", "status": "planned"}))
        rows = wc.run(w)
        drop = wire_bench.by_check(rows, "W1")["wire voltage drop"]
        self.assertEqual((drop.verdict, drop.shown()), (cc.CANNOT, "CANNOT CHECK"))
        self.assertIn("W1: one-way length (length_m)", drop.missing)
        self.assertEqual(wc.worst_by_wire(rows)["W1"], cc.CANNOT)          # a missing fact outranks a planned OK
        self.assertEqual(wc.shown_by_wire(rows)["W1"], "CANNOT CHECK drop; current, trip OK if built as planned")

    def test_the_schedule_says_as_planned(self) -> None:
        self.assertEqual(wc.shown_by_wire(wc.run(planned()))["W1"], "OK if built as planned")
        self.assertIn("FAIL as planned", wc.shown_by_wire(wc.run(planned(awg=28)))["W1"])

    def test_simulate_shows_and_sorts_the_planned_words(self) -> None:
        rows = cgui.simulate_rows(None, planned(awg=28))
        self.assertIn("FAIL as planned", {r[0] for r in rows})
        for verdict in list(cc.AS_PLANNED.values()):
            self.assertIn(verdict, cgui.VERDICT_ORDER)
            self.assertIn(verdict, cgui.VERDICT_COLOURS)
        self.assertNotEqual(cgui.VERDICT_COLOURS[cc.PLANNED_OK], cgui.VERDICT_COLOURS[cc.OK])


class StrictTests(unittest.TestCase):
    """Where something must be fitted, planned is as strict as placeholder or stricter."""

    def isolated(self, place="known", wire="known"):
        parts = dict(cm.load_parts(), **{"adafruit-usb-isolator-2107": bench.part(
            "adafruit-usb-isolator-2107", [("USB_UP", "passive"), ("USB_DS", "passive")])})
        data = {"schema_version": 1, "place": [
            {"id": "pi", "part": "raspberry-pi-5", "ref": "U1", "title": "pi"},
            {"id": "iso", "part": "adafruit-usb-isolator-2107", "ref": "U4", "title": "iso", "status": place},
            {"id": "c", "part": "ex-csb1", "ref": "U5", "title": "c"}],
            "wires": [{"id": "W3", "from": "pi:USB_2", "to": "iso:USB_UP", "status": wire},
                      {"id": "W4", "from": "iso:USB_DS", "to": "c:USB", "status": "known"}]}
        found = cu.check_isolators(cm.parse_wiring(bench.system(), parts, [("t.toml", data)]))
        return [f.level for f in found if f.subject == "c"]

    def by_hub(self, chain, wires=("known",) * 3, hub="known", extra=()):
        """The Pi, an isolator and a hub in the order of ``chain``, then the board; ``wires``: each step's status."""
        parts = dict(cm.load_parts(), **{"adafruit-usb-isolator-2107": bench.part(
            "adafruit-usb-isolator-2107", [("USB_UP", "passive"), ("USB_DS", "passive")])})
        out = {"pi": "USB_2", "iso": "USB_DS", "hub": "USB_DS_1"}
        path = ["pi", *chain, "c"]
        data = {"schema_version": 1, "place": [
            {"id": "pi", "part": "raspberry-pi-5", "ref": "U1", "title": "pi"},
            {"id": "iso", "part": "adafruit-usb-isolator-2107", "ref": "U4", "title": "iso", "status": "known"},
            {"id": "hub", "part": "usb-hub-genesys-0610", "ref": "U6", "title": "hub", "status": hub},
            {"id": "tr", "part": "track-section", "ref": "TR1", "title": "tr"},
            {"id": "c", "part": "ex-csb1", "ref": "U5", "title": "c", "status": "known"}],
            "wires": [{"id": f"W{i}", "from": f"{a}:{out[a]}", "to": f"{b}:{'USB' if b == 'c' else 'USB_UP'}", "status": s}
                      for i, (a, b, s) in enumerate(zip(path, path[1:], wires), 1)] + list(extra)}
        found = cu.check_isolators(cm.parse_wiring(bench.system(), parts, [("t.toml", data)]))
        return [f.level for f in found if f.subject == "c"]

    def test_a_planned_wire_or_hub_anywhere_on_the_usb_path_is_not_fitted(self) -> None:
        for chain in (("iso", "hub"), ("hub", "iso")):
            self.assertEqual(self.by_hub(chain), [ce.OK], chain)
            for i in range(3):
                wires = ["planned" if n == i else "known" for n in range(3)]
                self.assertEqual(self.by_hub(chain, wires), [ce.CANNOT], (chain, i))
            self.assertEqual(self.by_hub(chain, hub="planned"), [ce.CANNOT], chain)

    def test_a_planned_wire_off_the_usb_path_does_not_hide_a_fitted_isolator(self) -> None:
        track = {"id": "W9", "from": "c:TRACK_A_1", "to": "tr:RAIL_1", "status": "planned"}
        self.assertEqual(self.by_hub(("iso", "hub"), extra=[track]), [ce.OK])

    def test_a_link_or_pull_up_on_planned_wires_is_not_a_bare_ok(self) -> None:
        found = ce.run_erc(cm.load_wiring())
        rows = [f for f in found if f.rule in ("link detail", "pull-up") and "as planned" in f.text]
        self.assertEqual({f.level for f in rows}, {ce.INFO})
        for ids in ("W001, W002", "W003, W004", "W005, W006", "W007, W008"):
            self.assertTrue([f for f in rows if f"as planned: {ids} not installed" in f.text], ids)
        self.assertTrue([f for f in rows if f.rule == "pull-up" and "W007" in f.text])
        self.assertFalse([f for f in found if f.level == ce.OK and f.rule in ("link detail", "pull-up")])
        for status, level in (("known", ce.OK), ("planned", ce.INFO)):          # a pull-up resistor's own wires
            w = bench.wiring([("W1", "det:LOGIC", "mega:D2", {"status": "known"}), ("W2", "r1:1", "mega:D2", {"status": "known"}),
                              ("W3", "psu:V_POS", "r1:2", {"net": "5V", "status": status}),
                              ("W4", "psu:V_NEG", "det:GND", {"status": "known"}),
                              ("W5", "psu:V_NEG", "mega:GND", {"status": "known"})])
            self.assertEqual(bench.levels(ce.run_erc(w), "pull-up"), [level], status)

    def test_a_planned_isolator_is_not_a_fitted_one(self) -> None:
        self.assertEqual(self.isolated(), [ce.OK])
        self.assertEqual(self.isolated(place="planned"), [ce.CANNOT])
        self.assertEqual(self.isolated(wire="planned"), [ce.CANNOT])

    def item(self, stage):
        return ki.parse({"schema_version": 1, "items": [{
            "id": "x", "title": "X", "kind": "sensor", "stage": stage, "board": "mega", "place": "det",
            "evidence": "on the bench", "stage_date": "2026-12-11",
            "pins": [{"board": "mega", "pin": "D2", "role": "digital-in", "item_pin": "LOGIC", "assigned": "proposed"}]}]})

    def test_no_reading_passes_against_a_planned_wire(self) -> None:
        facts = {"awg": 24, "length_m": 1.0}
        for status, refused in (("known", False), ("planned", True)):
            w = bench.wiring([("W1", "det:LOGIC", "mega:D2", {**facts, "status": status})])
            step = next(s for s in ct.steps_for(self.item("installed"), w, {}) if s.kind == "typed")
            self.assertEqual(bool(step.refusal), refused, status)
            self.assertEqual(ct.check_reading(step, 0.05)[0], ct.FAIL if refused else ct.PASS)
        self.assertIn("planned, not installed", step.refusal)
        self.assertTrue(ct._not_passed([step], {step.id: ct.Outcome(ct.PASS, "now", "0.05 ohm")}, None))

    def test_an_installed_item_on_a_planned_wire_is_a_warning(self) -> None:
        w = bench.wiring([("W1", "det:LOGIC", "mega:D2", {"status": "planned"})])
        for stage, level in (("acquired", ce.INFO), ("installed", ce.WARN)):
            found = [f for f in cinv.check_items(w, self.item(stage)) if f.rule == "wired as assigned"]
            self.assertEqual([f.level for f in found], [level], stage)
            self.assertIn("W1", found[0].text)

    def test_the_build_lists_stay_a_draft(self) -> None:
        w = bench.wiring([("W1", "psu:V_POS", "mega:VIN", {"net": "12V", "colour": "red", "awg": 18, "length_m": 1.0,
                                                           "length_estimated": True, "status": "planned"})])
        text = " ".join(cb.summary(w))
        self.assertIn("DRAFT: 1 of 1 wires are planned (not installed, not measured). Do not wire from these lists.", text)
        self.assertIn("1 lengths are estimated: measure before cutting.", text)
        for note in (cb.cut_list(w)[1][-1], next(r for r in cb.bom(w) if r[0].startswith("wire 18"))[-1]):
            self.assertIn("1 planned, not measured", note)
            self.assertIn("1 estimated: measure before cutting", note)
        row = dict(zip(*list(csv.reader(io.StringIO(cb.outputs(w)["wire-list.csv"])))[:2]))
        self.assertEqual((row["status"], row["length_estimated"]), ("planned", "yes"))

    def test_the_bom_and_the_erc_count_what_is_planned(self) -> None:
        w = bench.wiring([("W1", "psu:V_POS", "mega:VIN", {"status": "planned"})],
                         [{"id": "psu", "part": "psu", "ref": "PS1", "status": "planned"}, {"id": "mega", "part": "board", "ref": "U1"}])
        self.assertEqual(next(r for r in cb.bom(w) if r[0] == "psu")[-1], "1 planned")
        self.assertIn("1 wires (1 planned, 0 placeholder)", ce.render(w, []))

    def test_the_planned_note_comes_first(self) -> None:
        """The panels show three notes: supplies with no recorded voltage must not push it out."""
        raw = [("test-track.toml", tomllib.loads((ls.DEFAULT_SYSTEM.parent / "test-track.toml").read_text(encoding="utf-8")))]
        raw.append(("more.toml", {"schema_version": 1, "place": [
            {"id": f"b{i}", "part": "ex-csb1", "ref": f"U9{i}", "title": f"b{i}"} for i in range(2)]}))
        w = cm.parse_wiring(cm.load_wiring().system, cm.load_parts(), raw)
        notes = ccir.solve_dc(w).notes
        self.assertGreater(sum("voltage is not recorded" in n for n in notes), 2)
        self.assertIn("planned gauges and lengths", notes[0])

    def test_the_circuit_names_its_planned_wires(self) -> None:
        self.assertTrue(any("planned gauges and lengths" in n and "W001" in n
                            for n in ccir.solve_dc(cm.load_wiring()).notes))


class ScreenTests(unittest.TestCase):
    def test_gauge_and_length_in_both_units(self) -> None:
        self.assertEqual(cw.gauge_text(16), "16 AWG (1.3 mm\u00b2)")
        self.assertEqual(cw.gauge_text(24), "24 AWG (0.20 mm\u00b2)")
        row = cs.schedule_rows(planned(length_m=1.15, length_estimated=True, colour="red"))[0]
        self.assertEqual(row[4:], ("red", "16 AWG (1.3 mm\u00b2)", "1.15 m (3 ft 9 in) est.", "PLANNED"))
        self.assertEqual(cs.schedule_rows(planned(length_m=1.15))[0][6], "1.15 m (3 ft 9 in)")

    def test_details_say_planned_and_name_the_source(self) -> None:
        w = planned(colour="red", length_estimated=True, current_a=1.5, notes=["Gauge, planned: 16 AWG. Source: the plan."])
        text = "\n".join(cs.wire_details(w, "W1", [("OK if built as planned", "wire current", "1.5 A")]))
        for part in ("Colour: red, planned", "Gauge: 16 AWG (1.3 mm\u00b2), planned", "Current: 1.5 A, planned",
                     "Length: 1.00 m (3 ft 3 in), planned, estimated: measure before cutting",
                     "Status: PLANNED (a design value: not installed, not measured)", "Source: the plan.",
                     "- wire current: OK if built as planned."):
            self.assertIn(part, text)
        self.assertIn("Source of the planned values: not recorded", cs.wire_details(planned(), "W1"))

    def test_a_planned_wire_is_drawn_dashed_in_its_colour(self) -> None:
        trace = cs.build_scene(planned(colour="red")).traces[0]
        self.assertTrue(trace.dashed)
        self.assertEqual(trace.rgb, cs.COLOURS["red"])

    def test_the_label_and_the_box_say_planned(self) -> None:
        for status, word in (("planned", "W1 16 AWG PLANNED"), ("known", "W1 16 AWG"), ("placeholder", "W1 16 AWG")):
            trace = cs.build_scene(planned(status=status)).traces[0]
            self.assertEqual(trace.label_lines[0], word)
            self.assertEqual("PLANNED" in trace.label, status == "planned")
            self.assertGreaterEqual(trace.label_rect[2], cs.text_width(word, cs.TEXT_PX))
        w = bench.wiring([], [{"id": "blk", "title": "Block rail", "part": "rail", "ref": "TR2", "status": "planned"}])
        box = cs.build_scene(w).boxes["blk"]
        self.assertEqual((box.placeholder, box.mark), (True, "PLANNED"))

    def test_the_details_beside_the_drawing_show_the_planned_verdict(self) -> None:
        model = cgui.Model(ls.DEFAULT_SYSTEM)
        model.reload()
        self.assertIn("- wire current: OK if built as planned.", "\n".join(model.wire_details("W001")))
        for verdict in (cc.FAIL, cc.WARN):
            model.wire_rows = [cc.Result("W001 a -> b", "wire current", verdict, "Too much.", planned=True)]
            self.assertIn(f"- wire current: {verdict} as planned.", "\n".join(model.wire_details("W001")))

    def test_a_planned_ok_sorts_before_an_ok(self) -> None:
        order = cgui.VERDICT_ORDER
        self.assertLess(order[cc.CANNOT], order[cc.PLANNED_OK])
        self.assertLess(order[cc.PLANNED_OK], order[cc.OK])

    def test_the_editor_keeps_the_mark(self) -> None:
        self.assertIn("length_estimated", ed.WIRE_FIELDS)
        draft = ed.start()
        self.assertTrue(next(w for w in draft.wiring().wires if w.id == "W001").length_estimated)
        draft.update_wire("W001", length_m=1.2, length_estimated=None, status="known")
        wire = next(w for w in draft.wiring().wires if w.id == "W001")
        self.assertEqual((wire.length_estimated, wire.status), (False, ls.KNOWN))


class TestTrackFileTests(unittest.TestCase):
    """hardware/wiring/test-track.toml: every number says it is planned and where it comes from."""

    def setUp(self) -> None:
        with open(ls.DEFAULT_SYSTEM.parent / "test-track.toml", "rb") as f:
            self.raw = tomllib.load(f)["wires"]
        self.wires = {w.id: w for w in cm.load_wiring().wires}

    def test_every_number_has_its_source(self) -> None:
        for raw in self.raw:
            for key, word in (("awg", "Gauge"), ("length_m", "Length"), ("current_a", "Current"), ("colour", "Colour")):
                notes = [n for n in raw.get("notes", []) if n.startswith(word + ",")]
                if key in raw:
                    self.assertEqual(raw["status"], "planned", raw["id"])
                    self.assertTrue(any(("planned" in n or "estimated" in n) and ("ource" in n or "docs/" in n or "D-" in n)
                                        for n in notes), f"{raw['id']} {key}")
                else:
                    self.assertFalse([n for n in notes if ", planned" in n[:len(word) + 10]], f"{raw['id']} {key}")

    def test_a_missing_value_is_explained(self) -> None:
        for raw in self.raw:
            for key, word in (("awg", "gauge"), ("length_m", "length"), ("colour", "colour")):
                if key not in raw:
                    self.assertTrue(any(word in n.lower() and any(t in n for t in ("not recorded", "no record", "left out"))
                                        for n in raw["notes"]), f"{raw['id']} {key}")

    def test_the_recorded_design(self) -> None:
        got = {i: (w.colour, w.awg, w.length_m) for i, w in self.wires.items()}
        self.assertEqual(got["W001"], ("black", 16, 1.15))
        self.assertEqual(got["W002"], ("red", 16, 1.15))
        self.assertEqual(got["W003"], ("red", 20, 0.3))
        self.assertEqual(got["W004"], ("red", 20, None))
        self.assertEqual(got["W005"], ("", 20, 1.0))
        self.assertEqual(got["W007"], ("", 24, None))
        self.assertEqual(got["W008"], ("", 24, None))
        self.assertEqual({i: w.current_a for i, w in self.wires.items() if w.current_a is not None},
                         {"W001": 1.5, "W002": 1.5, "W003": 1.5, "W004": 1.5, "W005": 0.25, "W006": 0.25})
        for i in range(9, 18):
            self.assertEqual(got[f"W{i:03d}"], ("", None, None))
            self.assertEqual(self.wires[f"W{i:03d}"].status, ls.PLACEHOLDER)
        self.assertTrue(all(w.length_estimated for w in self.wires.values() if w.length_m))

    def test_no_wire_reads_a_bare_ok(self) -> None:
        rows = wc.run(cm.load_wiring())
        self.assertNotIn(cc.OK, {r.verdict for r in rows})
        self.assertIn(cc.PLANNED_OK, {r.verdict for r in rows})
        self.assertFalse([r for r in rows if r.verdict == cc.FAIL])


if __name__ == "__main__":
    unittest.main()
