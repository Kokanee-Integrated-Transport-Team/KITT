"""Keys typed before a question is shown never answer it (AUD-B2-07, AUD-B7-06): the lap's questions
(lap_scheduler.ask_with_default: name, mute, checklist, "main loop is clear", ON, GO), the run-now confirmation, and
the helper they share (typed_ahead). The supervised drive's questions are in test_supervised_drive.py.

No hardware and no real terminal: a keyboard fake that holds what was typed ahead, and a stand-in for the CSB1.
The one test on a real pseudo-terminal is skipped where there is none (Windows); CI runs it.
"""

import contextlib
import functools
import io
import logging
import os
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

from services.pi_services import lap_scheduler as ls
from services.pi_services import supervised_lap as sl
from services.pi_services import typed_ahead as ta

REPO = pathlib.Path(__file__).resolve().parents[2]
EXAMPLE_MAP = REPO / "services" / "dispatch" / "map.example.toml"
LAP_MS = 45000
CLEAR = list(sl.CLEAR_SEQUENCE)
STOP = [c for c in sl.STOP_SEQUENCE if c is not None]
NOT_ASKED = "could not throw away keys typed before this question"


class Keyboard:
    """A terminal's input side, with a person at it.

    ``answers``: what the person types once a question is on the screen, in order. ``ahead``: question number
    (from 0) -> the lines typed before that question was shown; they wait in ``waiting``, as a terminal keeps
    them, and answer the question unless they are thrown away first. ``stolen`` lists every question that was
    answered by a line typed ahead. ``fails``: why the discard fails, from question ``fails_from`` on."""

    def __init__(self, answers=(), ahead=None, fails=None, fails_from=0, readline=None) -> None:
        self.answers = iter(answers)
        self.ahead = {k: list(v) for k, v in (ahead or {}).items()}
        self.waiting = self.ahead.pop(0, [])
        self.fails, self.fails_from = fails, fails_from
        self.readline = readline
        self.events, self.prompts, self.stolen = [], [], []

    def discard(self, *args, **kwargs):
        self.events.append("discard")
        if isinstance(self.fails, BaseException) and len(self.prompts) >= self.fails_from:
            raise self.fails
        if self.fails and len(self.prompts) >= self.fails_from:
            return self.fails
        self.waiting.clear()
        return None

    def input(self, prompt=""):
        self.events.append("ask")
        if self.readline is not None and self.readline.hook is not None:
            self.readline.hook()                 # readline shows the pre-typed answer
        if self.waiting:
            typed = self.waiting.pop(0)
            self.stolen.append((prompt, typed))
        else:
            try:
                typed = next(self.answers)
            except StopIteration:
                raise EOFError from None         # nobody is there to type
        self.prompts.append(prompt)
        self.waiting.extend(self.ahead.pop(len(self.prompts), []))
        if self.readline is not None:
            line, self.readline.line = self.readline.line, ""
            return line if typed == "" else typed     # Enter takes the pre-typed answer; typing replaces it
        return typed

    def patches(self):
        stack = contextlib.ExitStack()
        stack.enter_context(mock.patch.object(ta, "discard_typed_ahead", self.discard))
        stack.enter_context(mock.patch("builtins.input", self.input))
        # None: "import readline" fails, as on a system without it, so the answer shows in brackets instead.
        stack.enter_context(mock.patch.dict(sys.modules, {"readline": self.readline}))
        return stack


class FakeReadline:
    def __init__(self) -> None:
        self.hook = None
        self.line = ""

    def set_pre_input_hook(self, hook=None) -> None:
        self.hook = hook

    def insert_text(self, text) -> None:
        self.line += text

    def redisplay(self) -> None:
        pass


class DiscardTests(unittest.TestCase):
    """typed_ahead.discard_typed_ahead: tcflush(TCIFLUSH) on the terminal's input, and never None when it failed."""

    class FakeTermios:
        TCIFLUSH, TCOFLUSH, TCIOFLUSH = 0, 1, 2

        def __init__(self) -> None:
            self.calls = []

        def tcflush(self, fd, which):
            self.calls.append((fd, which))
            if fd == 99:
                raise OSError(25, "Inappropriate ioctl for device")

    class Stream:
        def __init__(self, fd) -> None:
            self.fd = fd

        def fileno(self):
            return self.fd

    def test_it_flushes_the_input_side_of_the_terminal(self) -> None:
        t = self.FakeTermios()
        self.assertIsNone(ta.discard_typed_ahead(self.Stream(7), t))
        self.assertEqual(t.calls, [(7, t.TCIFLUSH)])              # input only: output still waiting is not lost
        with mock.patch.object(ta.sys, "stdin", self.Stream(5)):
            self.assertIsNone(ta.discard_typed_ahead(termios_mod=t))
        self.assertEqual(t.calls[-1], (5, t.TCIFLUSH))            # the default is the program's own input

    def test_a_failure_is_never_none(self) -> None:
        t = self.FakeTermios()
        self.assertIn("Inappropriate ioctl", ta.discard_typed_ahead(self.Stream(99), t))
        self.assertEqual(ta.discard_typed_ahead(object(), t), "AttributeError: 'object' object has no attribute "
                                                                "'fileno'")
        for not_a_terminal in (io.StringIO("ON\n"), io.BytesIO(b"ON\n")):      # a test fake, a pipe's stand-in
            self.assertIsNotNone(ta.discard_typed_ahead(not_a_terminal, t))
            self.assertIsNotNone(ta.discard_typed_ahead(not_a_terminal))        # with the real termios, or none

    def test_a_stop_signal_inside_the_call_is_not_taken_for_a_failure(self) -> None:
        class Interrupted:
            TCIFLUSH = 0

            def tcflush(self, fd, which):
                raise KeyboardInterrupt

        with self.assertRaises(KeyboardInterrupt):                # it goes on up, to the stop sequence
            ta.discard_typed_ahead(self.Stream(7), Interrupted())

    def test_the_words_for_a_question_that_was_not_asked(self) -> None:
        self.assertEqual(ta.not_asked("OSError: gone"), "could not throw away keys typed before this question "
                                                        "(OSError: gone): not asked, so the answer is no")

    @unittest.skipUnless(hasattr(os, "openpty") and sys.platform.startswith("linux"),
                         "needs a pseudo-terminal (Linux)")
    def test_on_a_real_pseudo_terminal_typed_lines_are_gone(self) -> None:
        import select

        master, slave = os.openpty()
        try:
            def waiting():
                return bool(select.select([slave], [], [], 0.3)[0])

            os.write(master, b"\nON\nGO\n")                       # an Enter and two whole lines typed ahead
            self.assertTrue(waiting())
            with os.fdopen(os.dup(slave), "rb", buffering=0) as stdin:
                self.assertIsNone(ta.discard_typed_ahead(stdin))
                self.assertFalse(waiting())
                os.write(master, b"GO")                           # typed ahead, Enter not pressed yet
                self.assertIsNone(ta.discard_typed_ahead(stdin))
                os.write(master, b"\n")                           # Enter after the question: an empty line
                self.assertTrue(waiting())
                self.assertEqual(os.read(slave, 100), b"\n")
            with open(os.devnull, "rb") as not_a_terminal:
                self.assertIn("Inappropriate ioctl", ta.discard_typed_ahead(not_a_terminal))
            reader, writer = os.pipe()
            try:
                with os.fdopen(reader, "rb", buffering=0) as piped:
                    self.assertIsNotNone(ta.discard_typed_ahead(piped))         # a pipe: the answer is no
            finally:
                os.close(writer)
        finally:
            os.close(master)
            os.close(slave)


class AskWithDefaultTests(unittest.TestCase):
    """lap_scheduler.ask_with_default: every lap question goes through it."""

    ON = sl.on_prompt(6313)

    def keyboards(self, **kw):
        """The same keyboard twice: without readline (the answer in brackets) and with it (the answer typed in)."""
        yield "brackets", Keyboard(**kw)
        yield "readline", Keyboard(readline=FakeReadline(), **kw)

    def test_an_enter_typed_ahead_does_not_take_the_pre_typed_answer(self) -> None:
        for how, kb in self.keyboards(answers=["no"], ahead={0: [""]}):
            with self.subTest(how=how), kb.patches():
                self.assertEqual(ls.ask_with_default(self.ON, "ON"), "no")       # the person's answer, not the Enter
                self.assertEqual(kb.stolen, [])
                self.assertEqual(kb.events, ["discard", "ask"])                  # thrown away before it is shown

    def test_a_word_typed_ahead_does_not_answer(self) -> None:
        for how, kb in self.keyboards(answers=["no"], ahead={0: ["ON", "GO"]}):
            with self.subTest(how=how), kb.patches():
                self.assertEqual(ls.ask_with_default(self.ON, ""), "no")
                self.assertEqual((kb.stolen, kb.waiting), ([], []))

    def test_enter_on_a_question_that_is_shown_still_takes_the_pre_typed_answer(self) -> None:
        for how, kb in self.keyboards(answers=[""]):                             # D-374
            with self.subTest(how=how), kb.patches():
                self.assertEqual(ls.ask_with_default(self.ON, "ON"), "ON")

    def test_keys_that_cannot_be_thrown_away_mean_no_and_nothing_is_asked(self) -> None:
        for default in ("ON", ""):
            for how, kb in self.keyboards(answers=["ON"], fails="error: (25, 'Inappropriate ioctl for device')"):
                with self.subTest(how=how, default=default), kb.patches():
                    with self.assertRaisesRegex(sl.Aborted, NOT_ASKED + r" \(error: \(25, 'Inappropriate ioctl "
                                                            r"for device'\)\): not asked, so the answer is no"):
                        ls.ask_with_default(self.ON, default)
                    self.assertEqual(kb.events, ["discard"])                     # the question was never put

    def test_the_real_discard_is_what_it_uses(self) -> None:
        asked = []
        with mock.patch("builtins.input", lambda prompt="": asked.append(prompt) or "ON"), \
                mock.patch.object(ta.sys, "stdin", io.StringIO("ON\n")):         # not a terminal: never a yes
            with self.assertRaisesRegex(sl.Aborted, NOT_ASKED):
                ls.ask_with_default(self.ON, "ON")
        self.assertEqual(asked, [])

    def test_every_question_is_asked_again_from_a_clean_terminal(self) -> None:
        # Several lines pasted at the first question: the first answers it (it was on the screen), the rest
        # wait for the next questions and are thrown away before each of them is shown.
        kb = Keyboard(answers=["Sam", "n"], ahead={1: ["Y", sl.MAIN_LOOP_CLEAR, "ON", "GO"]})
        with kb.patches():
            self.assertEqual(ls.ask_with_default("Your name: ", ""), "Sam")
            self.assertEqual(ls.ask_with_default("All true? Open the port now (Y/N): ", "Y"), "n")
        self.assertEqual((kb.stolen, kb.waiting), ([], []))
        self.assertEqual(kb.events, ["discard", "ask", "discard", "ask"])


class Port:
    """A stand-in for the CSB1 on the lap's transport. Never opens anything."""

    def __init__(self, clock) -> None:
        self.clock = clock
        self.lines, self.sent = [], []
        self.opened = self.closed = False

    def open(self) -> None:
        self.opened = True

    def close(self) -> None:
        self.closed = True

    def send_command(self, command: str) -> None:
        self.sent.append(command)
        if command == sl.ESTOP_ALL:
            self.lines.extend(f"<l {cab} 0 {sl.ESTOP_FORWARD_BYTE} 0>" for cab in sl.SPEED_ZERO_LOCOS)
        elif command == sl.POWER_ON:
            self.lines.append("<p1 MAIN>")
        elif command == sl.START:
            self.lines.append("<l 6313 0 128 1>")
        elif command == sl.POWER_OFF:
            self.lines.append("<p0>")

    def read_line(self, timeout: float):
        if self.lines:
            return self.lines.pop(0)
        self.clock.now += timeout
        return None


class Clock:
    def __init__(self) -> None:
        self.now = 0.0

    def __call__(self) -> float:
        return self.now


class FakeTty(io.StringIO):
    def isatty(self) -> bool:
        return True


class CommandLineCase(unittest.TestCase):
    def setUp(self) -> None:
        patcher = mock.patch.dict(os.environ)
        patcher.start()
        self.addCleanup(patcher.stop)
        os.environ.pop("DISPATCH_MAP_FILE", None)
        os.environ["KITT_OPERATOR"] = "Sam"
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.log = pathlib.Path(self.tmp.name) / "laps.log"
        self.clock = Clock()
        self.port = Port(self.clock)
        for target, name, value in ((ls, "LIVE_LAP_REFUSED", False),             # D-302, D-323: tested elsewhere
                                    (ls.rs, "remote_reason", lambda *a, **k: None)):
            patch = mock.patch.object(target, name, value)
            patch.start()
            self.addCleanup(patch.stop)
        control = mock.patch.object(ls.km, "ControlListener")                    # no MUTE socket in these tests
        control.start().return_value.poll.return_value = None
        self.addCleanup(control.stop)
        root = logging.getLogger()
        before = list(root.handlers)
        self.addCleanup(lambda: root.__setattr__("handlers", before))

    def run_main(self, argv, kb, port=True):
        out, err = FakeTty(), io.StringIO()
        with contextlib.ExitStack() as stack:
            stack.enter_context(kb.patches())
            stack.enter_context(contextlib.redirect_stdout(out))
            stack.enter_context(contextlib.redirect_stderr(err))
            stack.enter_context(mock.patch.object(sys, "stdin", FakeTty()))
            if port:
                stack.enter_context(mock.patch.object(ls.dcc, "SupervisedSerialTransport",
                                                      lambda *a, **k: self.port))
            stack.enter_context(mock.patch.object(
                ls.sl, "SupervisedLap", functools.partial(sl.SupervisedLap, clock=self.clock, sleep=lambda s: None)))
            code = ls.main(argv)
        return code, out.getvalue(), err.getvalue()

    def lap(self, kb, extra=()):
        return self.run_main(["supervised", "--map", str(EXAMPLE_MAP), "--port", "/dev/ttyKITT-test", "--log",
                              str(self.log), "--mute-state", str(pathlib.Path(self.tmp.name) / "mute.json"),
                              *extra], kb)


class LapQuestionTests(CommandLineCase):
    """The supervised lap from the command line: mute, checklist, "main loop is clear", ON, GO (and the name)."""

    GOOD = ["N", "y", sl.MAIN_LOOP_CLEAR, "ON", "GO"]
    QUESTIONS = ("Mute loco 6313", "All true? Open the port now", "Type \"main loop is clear\"", "Type ON",
                 "Type GO")

    def test_every_question_is_shown_only_after_the_keys_before_it_are_thrown_away(self) -> None:
        kb = Keyboard(self.GOOD)
        code, _, _ = self.lap(kb)
        self.assertEqual(code, 0)
        self.assertEqual(kb.events, ["discard", "ask"] * 5)
        for prompt, part in zip(kb.prompts, self.QUESTIONS):
            self.assertIn(part, prompt)
        self.assertEqual(self.port.sent, CLEAR + [sl.POWER_ON, sl.MUTE_OFF, sl.START] + STOP)

    def test_the_name_question_too(self) -> None:
        os.environ["KITT_OPERATOR"] = ""
        kb = Keyboard(["Sam"] + self.GOOD, ahead={0: ["Someone Else"]})
        with mock.patch.object(ls, "_login_name", lambda: None):
            code, _, _ = self.lap(kb)
        self.assertEqual(code, 0)
        self.assertIn("Your name", kb.prompts[0])
        self.assertEqual(kb.events, ["discard", "ask"] * 6)
        self.assertEqual(kb.stolen, [])
        self.assertIn("operators=Sam ", self.log.read_text())

    def test_an_enter_typed_ahead_answers_no_question(self) -> None:
        # One Enter pressed before each question in turn. The person then answers no at that question, so
        # anything sent past that point was the Enter's doing.
        expect = {0: None, 1: None, 2: None,                  # cancelled before the port opens: nothing sent
                  3: CLEAR + STOP,                            # ON refused: no <1 MAIN>
                  4: CLEAR + [sl.POWER_ON, sl.MUTE_OFF] + STOP}     # GO refused: no START
        for number, sent in expect.items():
            for readline in (None, FakeReadline()):
                with self.subTest(question=self.QUESTIONS[number], readline=readline is not None):
                    self.setUp()
                    answers = self.GOOD[:number] + ["no"]
                    kb = Keyboard(answers, ahead={number: [""]}, readline=readline)
                    code, _, _ = self.lap(kb)
                    self.assertEqual(code, 1)
                    self.assertEqual(kb.stolen, [])
                    self.assertEqual(self.port.sent, sent or [])
                    self.assertEqual(self.port.opened, sent is not None)

    def test_two_enters_during_the_clear_step_do_not_power_the_track_and_start_the_train(self) -> None:
        # The audit's case (AUD-B2-07): after "main loop is clear" the person presses Enter twice more.
        kb = Keyboard(self.GOOD[:3], ahead={3: ["", ""]})      # then nobody types: the end of input
        code, _, _ = self.lap(kb)
        self.assertEqual(code, 1)
        self.assertEqual(self.port.sent, CLEAR + STOP)
        self.assertNotIn(sl.POWER_ON, self.port.sent)
        self.assertNotIn(sl.START, self.port.sent)

    def test_lines_pasted_at_one_question_do_not_answer_the_next_ones(self) -> None:
        kb = Keyboard(["N", "n"], ahead={1: ["y", sl.MAIN_LOOP_CLEAR, "ON", "GO"]})   # pasted with the N
        code, out, _ = self.lap(kb)
        self.assertEqual(code, 1)
        self.assertEqual(kb.stolen, [])
        self.assertFalse(self.port.opened)
        self.assertIn("Cancelled before the port was opened: checklist item not confirmed", out)

    def test_keys_that_cannot_be_thrown_away_before_the_port_opens(self) -> None:
        kb = Keyboard(self.GOOD, fails="error: (5, 'Input/output error')")
        code, out, _ = self.lap(kb)
        self.assertEqual(code, 1)
        self.assertEqual(kb.events, ["discard"])               # nothing was asked
        self.assertFalse(self.port.opened)
        self.assertIn(f"Cancelled before the port was opened: {NOT_ASKED} (error: (5, 'Input/output error')): "
                      "not asked, so the answer is no. Nothing was sent.", " ".join(out.split()))
        self.assertFalse(self.log.exists())

    def test_keys_that_cannot_be_thrown_away_before_on_and_before_go(self) -> None:
        for number, sent in ((3, CLEAR + STOP), (4, CLEAR + [sl.POWER_ON, sl.MUTE_OFF] + STOP)):
            with self.subTest(question=self.QUESTIONS[number]):
                self.setUp()
                kb = Keyboard(self.GOOD, fails="error: (5, 'Input/output error')", fails_from=number)
                code, out, _ = self.lap(kb)
                self.assertEqual(code, 1)
                self.assertEqual(len(kb.prompts), number)      # that question was not asked
                self.assertEqual(self.port.sent, sent)         # and the stop sequence ran
                self.assertIn(f"Lap cancelled: {NOT_ASKED}", " ".join(out.split()))
                self.assertIn(f"result=cancelled: {NOT_ASKED}", self.log.read_text())
                self.assertIn("The CSB1 confirmed track power is off.", out)

    def test_a_stop_signal_during_the_discard_runs_the_stop_sequence(self) -> None:
        kb = Keyboard(self.GOOD, fails=KeyboardInterrupt(), fails_from=4)        # Ctrl-C lands there, before GO
        code, out, _ = self.lap(kb)
        self.assertEqual(code, 1)
        self.assertEqual(self.port.sent, CLEAR + [sl.POWER_ON, sl.MUTE_OFF] + STOP)
        self.assertIn("result=stopped by operator (KeyboardInterrupt) ", self.log.read_text())
        self.assertIn("Stopped by the operator.", out)

    def test_the_lines_before_a_question_are_shown_before_the_keys_are_thrown_away(self) -> None:
        # Keys typed while the text before ON was still being written are typed ahead too.
        kb = Keyboard(self.GOOD)
        order = []
        real_discard = kb.discard
        kb.discard = lambda *a, **k: (order.append("discard"), real_discard(*a, **k))[1]
        real_wait = sl.LapOutput.wait_written

        def wait_written(out, timeout_s):
            order.append("shown")
            return real_wait(out, timeout_s)

        with mock.patch.object(sl.LapOutput, "wait_written", wait_written):
            code, _, _ = self.lap(kb)
        self.assertEqual(code, 0)
        self.assertEqual(order[:7], ["discard", "discard", "discard", "shown", "discard", "shown", "discard"])


class RunNowQuestionTests(CommandLineCase):
    """run-now's "type your name to confirm": asked again after a refused name, from a clean terminal each time."""

    ARGV = ["run-now", "--by", "unit-test", "--map", str(EXAMPLE_MAP)]

    def test_a_name_typed_ahead_does_not_confirm(self) -> None:
        kb = Keyboard([""], ahead={0: ["Sam"]})                # the person then leaves it unconfirmed
        code, out, _ = self.run_main(self.ARGV, kb, port=False)
        self.assertEqual(code, 0)
        self.assertEqual(kb.stolen, [])
        self.assertEqual(kb.events, ["discard", "ask"])
        self.assertIn("left unconfirmed", out)
        self.assertNotIn("confirmed by", out)

    def test_the_question_asked_again_after_a_refused_name_is_clean_again(self) -> None:
        kb = Keyboard(["Sam", "Pat"], ahead={1: ["Sam", "Sam"]})       # Enter leaned on after the refused name
        refused = []
        real_ack = ls.dp.Dispatcher.ack

        def ack(dispatcher, rid, name):
            if not refused:
                refused.append(name)
                raise ls.dp.DispatchError("not this name")
            return real_ack(dispatcher, rid, name)

        with mock.patch.object(ls.dp.Dispatcher, "ack", ack):
            code, out, _ = self.run_main(self.ARGV, kb, port=False)
        self.assertEqual(code, 0)
        self.assertEqual(refused, ["Sam"])
        self.assertEqual(kb.stolen, [])
        self.assertEqual(kb.events, ["discard", "ask", "discard", "ask"])
        self.assertIn("confirmed by Pat.", out)

    def test_keys_that_cannot_be_thrown_away_leave_it_unconfirmed(self) -> None:
        kb = Keyboard(["Sam"], fails="error: (5, 'Input/output error')")
        code, out, _ = self.run_main(self.ARGV, kb, port=False)
        self.assertEqual(code, 0)
        self.assertEqual(kb.events, ["discard"])
        self.assertIn(NOT_ASKED, " ".join(out.split()))
        self.assertIn("left unconfirmed", out)
        self.assertNotIn("confirmed by", out)


if __name__ == "__main__":
    unittest.main()
