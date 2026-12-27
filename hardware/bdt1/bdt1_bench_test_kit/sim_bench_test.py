"""Desktop mock for unloader_bench_test.py: fake pins, a fake clock and a simple plant. NOT hardware.
It checks the logic only (order of the phases, STOP, time limits, fault paths, counts).
Run:  py -B sim_bench_test.py        writes sim_result.txt beside this file
"""
import sys, os, re, types, io
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
SRC = io.open(HERE + "/unloader_bench_test.py", encoding="utf-8").read()
SPM = 200 * 16 / (3.14159265 * 1.5 * 14)
OUT = []


def say(*a, **kw):
    line = " ".join(str(x) for x in a)
    OUT.append(line)
    print(line)


class World:
    def __init__(self, board, start_mm=0.0, **kw):
        self.board = board
        self.steps = start_mm * SPM          # true plate travel, in steps
        self.t_us = 0
        self.en, self.dir = 1, 0
        self.forward = 1                     # DIR level that really closes the plates
        self.loose = False                   # pinion loose: nothing moves
        self.stall_at = None                 # closing blocked past this travel (steps are lost)
        self.can = None                      # None, "car", "ramp"
        self.stop_open = False               # STOP loop open
        self.keys = []                       # (time ms, text)
        self.en_log = []
        self.max_mm = start_mm
        self.closing_ms = 0.0                # time with the driver on and the last step toward the track
        self.end_when_idle = False
        self.__dict__.update(kw)

    def mm(self):
        return self.steps / SPM

    def step(self):
        if self.en != 0 or self.loose:
            return
        d = 1 if self.dir == self.forward else -1
        new = self.steps + d
        if new / SPM > 31.0 or new / SPM < -2.0:
            return                           # hard stops: the motor stalls
        if self.stall_at is not None and d > 0 and new / SPM > self.stall_at:
            return
        self.steps = new
        self.max_mm = max(self.max_mm, self.mm())
        if self.can == "car" and self.mm() >= 27.2:
            self.can = "ramp"


def build(board, flags, world, consts=None):
    """Load the script with a fake machine and time module. Returns the module."""
    W = world
    P = {"REVH": dict(STEP=6, DIR=5, EN=4, HOME_R=13, HOME_W=12, IN_R=11, IN_W=9, BEAM1=10, BEAM2=8, STOP=44, OK=3),
         "BREADBOARD": dict(STEP=23, DIR=22, EN=21, HOME_R=19, HOME_W=18, IN_R=17, IN_W=16, BEAM1=4, BEAM2=15, STOP=5, OK=2)}[board]
    N = {v: k for k, v in P.items()}

    class Pin:
        OUT, IN, PULL_UP, PULL_DOWN = 1, 2, 3, 4

        def __init__(self, n, mode=None, pull=None, value=None):
            self.name = N[n]
            self.v = value or 0
            if value is not None:
                self.value(value)

        def value(self, v=None):
            n = self.name
            if v is None:
                t = W.mm()
                if n in ("HOME_R", "HOME_W"): return 0 if t <= 1.0 else 1
                if n in ("IN_R", "IN_W"): return 0 if t >= 8.5 else 1
                if n == "BEAM1": return 0 if W.can == "car" else 1
                if n == "BEAM2": return 0 if W.can == "ramp" else 1
                if n == "STOP": return 0 if W.stop_open else 1
                return self.v
            self.v = v
            if n == "EN":
                W.en = v
                W.en_log.append((W.t_us // 1000, v))
            elif n == "DIR":
                W.dir = v
            elif n == "STEP" and v == 1:
                W.step()

    class UART:
        def __init__(self, *a, **k): pass
        def write(self, d): pass

    machine = types.ModuleType("machine")
    machine.Pin, machine.UART = Pin, UART
    ftime = types.ModuleType("time")

    def adv(us): W.t_us += us
    ftime.ticks_us = lambda: (adv(4), W.t_us)[1]
    ftime.ticks_ms = lambda: (adv(4), W.t_us // 1000)[1]
    ftime.ticks_diff = lambda a, b: a - b
    ftime.ticks_add = lambda a, b: a + b
    ftime.sleep_us = adv
    ftime.sleep_ms = lambda ms: adv(ms * 1000)
    src = re.sub(r'^BOARD = .*$', 'BOARD = "%s"' % board, SRC, count=1, flags=re.M)
    for k, v in dict(flags, **(consts or {})).items():
        src, n = re.subn(r'^%s = [^#\n]*' % k, '%s = %r   ' % (k, v), src, count=1, flags=re.M)
        assert n == 1, k
    real = {m: sys.modules.get(m) for m in ("machine", "time")}
    sys.modules["machine"], sys.modules["time"] = machine, ftime
    try:
        mod = types.ModuleType("ubt")
        mod.__dict__["print"] = say
        exec(compile(src, "unloader_bench_test.py", "exec"), mod.__dict__)
    finally:
        for m, r in real.items():
            if r is None: sys.modules.pop(m, None)
            else: sys.modules[m] = r

    def poll_key():
        now = W.t_us // 1000
        if W.keys and W.keys[0][0] <= now:
            t, txt = W.keys[0]
            c, rest = txt[0], txt[1:]
            if rest: W.keys[0] = (t, rest)
            else: W.keys.pop(0)
            return c
        if W.end_when_idle and not W.keys and now > W.end_after:
            raise KeyboardInterrupt
        return None
    mod.poll_key = poll_key
    return mod


RESULTS = []


def case(name, ok, detail):
    RESULTS.append(ok)
    say(("PASS  " if ok else "FAIL  ") + name + ": " + detail)
    say("")


def home_like(W):
    return -2.0 <= W.mm() <= 1.0


# 1 dry cycle on Rev H, start in mid travel
W = World("REVH", 5.0)
m = build("REVH", {}, W)
m.guarded(m.home_open)
h = (W.mm(), W.en)
t0 = W.t_us
ok = m.guarded(m.cycle)
case("1 Rev H, HOME switches, no can sensors: home from travel 5, one dry cycle",
     ok is True and home_like(W) and W.en == 1 and 29.0 <= W.max_mm <= 30.5 and m.fault_count == 0,
     "home ended at %.2f mm driver %s; cycle reached %.2f mm, ended at %.2f mm, driver %s, cycle time %.2f s, faults %d"
     % (h[0], "off" if h[1] else "ON", W.max_mm, W.mm(), "off" if W.en else "ON", (W.t_us - t0) / 1e6, m.fault_count))

# 2 STOP key in the lift
W = World("REVH", 0.0)
m = build("REVH", {}, W)
m.guarded(m.home_open)
W.keys = [(W.t_us // 1000 + 900, "x")]
t0 = W.t_us
ok = m.guarded(m.cycle)
t_off = [t for t, v in W.en_log if v == 1 and t > t0 // 1000][0] - t0 // 1000
case("2 STOP key during the lift", ok is None and m.state == "STOPPED" and W.en == 1 and 8.5 < W.mm() < 29.0,
     "driver off %d ms after the start of the cycle (key sent at about 900 ms), plates left at %.1f mm, state %s, not reopened" % (t_off, W.mm(), m.state))
m.do_key("1")
r1 = m.state
m.recover()
case("2b after STOP: cycle refused, then g recovers", r1 == "STOPPED" and m.state == "IDLE" and home_like(W) and W.en == 1,
     "state after the refused key %s; after g: state %s, plates at %.2f mm, driver %s" % (r1, m.state, W.mm(), "off" if W.en else "ON"))

# 3 STOP button (input) in the approach
W = World("REVH", 0.0)
m = build("REVH", {}, W)
m.guarded(m.home_open)
orig = W.step
def step3():
    orig()
    if W.mm() > 4.0: W.stop_open = True
W.step = step3
ok = m.guarded(m.cycle)
case("3 STOP button opens during the approach", ok is None and m.state == "STOPPED" and W.en == 1 and 4.0 < W.mm() < 5.0,
     "plates stopped at %.2f mm, driver off, state %s" % (W.mm(), m.state))
m.recover()
case("3b g refused while STOP is still open", m.state == "STOPPED" and W.mm() > 4.0, "state %s, plates still at %.1f mm" % (m.state, W.mm()))

# 4 time limit in the lift (limit made short on purpose)
W = World("REVH", 0.0)
m = build("REVH", {}, W, dict(T_LIFT_MS=500))
m.guarded(m.home_open)
t0 = W.t_us
ok = m.guarded(m.cycle)
case("4 watchdog: lift limit set to 500 ms on purpose", ok is None and m.state == "FAULT" and home_like(W) and W.en == 1 and W.max_mm < 20.0 and "TIME LIMIT" in m.fault_log[-1][3],
     "lift cut at %.1f mm, plates reopened to %.2f mm, driver off, state %s, log: %s" % (W.max_mm, W.mm(), m.state, m.fault_log[-1][3]))

# 5 hold limit: sensors fitted, the can never arrives (stalled at 15), hold cannot run past T_HOLD_MS
W = World("REVH", 0.0, can="car", stall_at=15.0)
m = build("REVH", dict(USE_BEAM1=True, USE_BEAM2=True), W)
m.guarded(m.home_open)
t0 = W.t_us
ok = m.guarded(m.cycle)
case("5 beams fitted, plates stalled at travel 15 (steps lost), can stays on the car", ok is False and m.state == "IDLE" and home_like(W) and W.en == 1 and "CAN STUCK" in m.fault_log[-1][3],
     "cycle time %.2f s, plates HOME at %.2f mm, log: %s" % ((W.t_us - t0) / 1e6, W.mm(), m.fault_log[-1][3]))

# 6 beams fitted, normal can
W = World("REVH", 0.0, can="car")
m = build("REVH", dict(USE_BEAM1=True, USE_BEAM2=True), W)
m.guarded(m.home_open)
t0 = W.t_us
ok = m.guarded(m.cycle)
again = m.guarded(m.cycle)
case("6 beams fitted, can rolls off at 27.2; second cycle with the can still on the ramp is refused", ok is True and again is False and m.cycles_run == 1 and W.can == "ramp",
     "first cycle %.2f s clean; second refused, cycles run %d" % ((W.t_us - t0) / 1e6, m.cycles_run))

# 7 pinion loose
W = World("REVH", 0.0, loose=True)
m = build("REVH", {}, W)
m.guarded(m.home_open)
ok = m.guarded(m.cycle)
case("7 pinion loose (nothing moves)", ok is None and m.state == "FAULT" and W.en == 1 and "HOME still made" in m.fault_log[-1][3], "log: " + m.fault_log[-1][3][:60])

# 8 wrong direction from mid travel
W = World("REVH", 10.0, forward=0)
m = build("REVH", {}, W)
ok = m.guarded(m.home_open)
case("8 wrong motor direction, start at travel 10: home open drives the plates CLOSED to the hard stop at the low current, then faults",
     ok is None and m.state == "FAULT" and W.en == 1 and "HOME not found" in m.fault_log[-1][3], "plates ended at %.1f mm, driver off. This is why key q comes first, with the plates pushed open by hand" % W.mm())

# 9 breadboard, A4988, no switches at all: hard stop homing, 3 cycles from the menu
W = World("BREADBOARD", 12.0)
m = build("BREADBOARD", dict(USE_HOME_R=False, USE_HOME_W=False, USE_STOP_INPUT=False), W)
W.keys = [(100, "0\n"), (6000, "n\n"), (6500, "3\n"), (40000, "s\n")]
W.end_when_idle, W.end_after = True, 42000
try:
    m.menu()
except KeyboardInterrupt:
    pass
case("9 breadboard (A4988), no switches, no STOP input: keys 0, n, 3 through the menu", m.cycles_run == 3 and m.cycles_ok == 3 and W.en == 1 and abs(W.mm()) < 0.5,
     "cycles run %d, clean %d, plates at %.2f mm, driver off after Ctrl-C" % (m.cycles_run, m.cycles_ok, W.mm()))

# 10 single phase keys, then no key: plates reopen by themselves
W = World("REVH", 0.0)
m = build("REVH", {}, W)
W.keys = [(100, "0\n"), (1000, "a\n"), (2000, "l\n")]
W.end_when_idle, W.end_after = True, 12000
try:
    m.menu()
except KeyboardInterrupt:
    pass
on = [t for t, v in W.en_log if v == 0 and t >= 2000]
offs = [t for t, v in W.en_log if v == 1 and t > 2000]
case("10 keys a and l, then no key", home_like(W) and W.en == 1 and m.stage == "HOME" and 29.0 < W.max_mm <= 30.5,
     "closed to %.1f mm, opened by itself, driver off %.1f s after the lift key" % (W.max_mm, (offs[0] - 2000) / 1000))

# 11 STOP open at the start: nothing moves
W = World("REVH", 6.0, stop_open=True)
m = build("REVH", {}, W)
m.do_key("0")
m.do_key("1")
case("11 STOP loop open at the start (no button or link on J6)", W.mm() == 6.0 and W.en == 1, "home and cycle refused, plates did not move")

# 12 IN switches fitted
W = World("REVH", 3.0)
m = build("REVH", dict(USE_IN_SWITCHES=True), W)
m.guarded(m.home_open)
ok = m.guarded(m.cycle)
case("12 IN switches fitted: dry cycle", ok is True and home_like(W) and 29.0 <= W.max_mm <= 30.5, "reached %.2f mm, ended at %.2f mm" % (W.max_mm, W.mm()))

# 13 key t: hold at travel 5 at the approach current, then reopen
W = World("REVH", 0.0)
m = build("REVH", {}, W)
m.guarded(m.home_open)
t0 = W.t_us
m.guarded(m.test_hold, 5.0, False)
case("13 key t: travel 5, hold, reopen", home_like(W) and W.en == 1 and 4.8 < W.max_mm < 5.2, "held at %.2f mm, whole test %.1f s, plates HOME, driver off" % (W.max_mm, (W.t_us - t0) / 1e6))

say("%d of %d mock cases pass. This is a desktop mock: MicroPython on a board is NOT tested." % (sum(RESULTS), len(RESULTS)))
io.open(HERE + "/sim_result.txt", "w", encoding="utf-8", newline="\n").write("\n".join(OUT) + "\n")
