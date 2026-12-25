"""Desktop mock for gondola_lift_test.py: fake pins, fake PWM, a fake clock and a simple plant. NOT hardware.
It checks the logic only (homing, the delivery cycle, can-taken hold time, STOP, time limits, fault paths, counts).
Run:  py -B sim_lift_test.py        writes sim_result.txt beside this file
"""
import sys, os, re, types, io
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
SRC = io.open(HERE + "/gondola_lift_test.py", encoding="utf-8").read()
SPM = 200 * 16 / 8.0                 # steps per mm of the real screw
OUT = []
TOP_TRIP, TOP_PAD = -3.0, -6.0       # true positions, mm below the top position
BOT_TRIP, BOT_PAD = 1353.0, 1356.0


def say(*a, **kw):
    line = " ".join(str(x) for x in a)
    OUT.append(line)
    print(line)


class World:
    """True state of the lift. x is mm below the top position."""

    def __init__(self, x=0.0, **kw):
        self.x = x
        self.t_us = 0
        self.en, self.dir, self.hz, self.duty = 1, 0, 0, 0
        self.down_dir = 1                    # DIR level that really moves the gondola down
        self.stalled = False
        self.pull_in = 12.0                  # a jump in speed larger than this stalls the motor (mm/s)
        self.stall_up_over = None            # the motor stalls going up faster than this (mm/s)
        self.loose = False                   # coupling loose: nothing moves
        self.creep = 0.0                     # mm/s down with the driver off
        self.top_sw_dead = False
        self.top_sw_stuck = False
        self.can = None                      # None, "top" (in the gondola), "gone", "blocked_pick" (object in the pick-up beam)
        self.can_in = False                  # a can is in the gondola
        self.stop_open = False
        self.keys = []
        self.en_log = []
        self.lamp_log = []
        self.max_x = x
        self.max_v = 0.0
        self.end_when_idle = False
        self.events = []                     # (time ms, function)
        self.__dict__.update(kw)

    def ms(self):
        return self.t_us // 1000

    def speed(self):
        return self.hz / SPM if (self.duty and self.en == 0) else 0.0

    def advance(self, us):
        dt = us / 1e6
        v = self.speed()
        if v and not self.stalled and not self.loose:
            d = 1 if self.dir == self.down_dir else -1
            if not (self.stall_up_over is not None and d < 0 and v > self.stall_up_over):
                self.x = min(max(self.x + d * v * dt, TOP_PAD), BOT_PAD)
                self.max_v = max(self.max_v, v)
        if self.en == 1 and self.creep:
            self.x = min(self.x + self.creep * dt, BOT_PAD)
        self.max_x = max(self.max_x, self.x)
        self.t_us += us
        while self.events and self.events[0][0] <= self.ms():
            self.events.pop(0)[1]()

    def set_rate(self, hz, duty):
        old = self.speed()
        self.hz, self.duty = hz, duty
        new = self.speed()
        if new == 0:
            self.stalled = False
        elif new - old > self.pull_in:
            self.stalled = True              # asked to jump: a real stepper would stall

    def beam_top(self):
        return self.can_in and abs(self.x) < 2.0

    def beam_pick(self):
        return self.can == "blocked_pick" or (self.can_in and abs(self.x - 1350.0) < 2.0)


def build(board, flags, world, consts=None):
    """Load the script with a fake machine, neopixel and time module. Returns the module."""
    W = world
    P = {"REVH": dict(STEP=6, DIR=5, EN=4, TOP_SW=13, BOT_SW=12, BEAM_TOP=10, BEAM_PICK=8, STOP=44, LAMP=7),
         "BREADBOARD": dict(STEP=23, DIR=22, EN=21, TOP_SW=19, BOT_SW=18, BEAM_TOP=4, BEAM_PICK=15, STOP=5, LAMP=17)}[board]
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
                if n == "TOP_SW":
                    return 0 if (W.top_sw_stuck or (W.x <= TOP_TRIP and not W.top_sw_dead)) else 1
                if n == "BOT_SW": return 0 if W.x >= BOT_TRIP else 1
                if n == "BEAM_TOP": return 0 if W.beam_top() else 1
                if n == "BEAM_PICK": return 0 if W.beam_pick() else 1
                if n == "STOP": return 0 if W.stop_open else 1
                return self.v
            self.v = v
            if n == "EN":
                W.en = v
                W.en_log.append((W.ms(), v))
                W.set_rate(W.hz, W.duty)
            elif n == "DIR":
                W.dir = v

    class PWM:
        def __init__(self, pin, freq=1000, duty_u16=0):
            W.set_rate(freq, duty_u16)

        def freq(self, hz=None):
            W.set_rate(hz, W.duty)

        def duty_u16(self, d=None):
            W.set_rate(W.hz, d)

    class UART:
        def __init__(self, *a, **k): pass
        def write(self, d): pass

    class NeoPixel:
        def __init__(self, pin, n):
            self.px = [(0, 0, 0)] * n

        def __setitem__(self, i, v):
            self.px[i] = v

        def write(self):
            r, g, b = self.px[0]
            name = "off" if (r, g, b) == (0, 0, 0) else "blue" if b and not r and not g else "white" if r and g and b else "green" if g and not r else "red"
            if not W.lamp_log or W.lamp_log[-1] != name:
                W.lamp_log.append(name)

    machine = types.ModuleType("machine")
    machine.Pin, machine.PWM, machine.UART = Pin, PWM, UART
    neo = types.ModuleType("neopixel")
    neo.NeoPixel = NeoPixel
    ftime = types.ModuleType("time")
    ftime.ticks_us = lambda: (W.advance(4), W.t_us)[1]
    ftime.ticks_ms = lambda: (W.advance(4), W.t_us // 1000)[1]
    ftime.ticks_diff = lambda a, b: a - b
    ftime.ticks_add = lambda a, b: a + b
    ftime.sleep_us = W.advance
    ftime.sleep_ms = lambda ms: W.advance(ms * 1000)
    src = re.sub(r'^BOARD = .*$', 'BOARD = "%s"' % board, SRC, count=1, flags=re.M)
    for k, v in dict(flags, **(consts or {})).items():
        src, n = re.subn(r'^%s = [^#\n]*' % k, '%s = %r   ' % (k, v), src, count=1, flags=re.M)
        assert n == 1, k
    real = {m: sys.modules.get(m) for m in ("machine", "time", "neopixel")}
    sys.modules["machine"], sys.modules["time"], sys.modules["neopixel"] = machine, ftime, neo
    try:
        mod = types.ModuleType("glt")
        mod.__dict__["print"] = say
        exec(compile(src, "gondola_lift_test.py", "exec"), mod.__dict__)
    finally:
        for m, r in real.items():
            if r is None: sys.modules.pop(m, None)
            else: sys.modules[m] = r

    def poll_key():
        now = W.ms()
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
BEAMS = dict(USE_BEAM_TOP=True, USE_BEAM_PICK=True, USE_LAMPS=True)


def case(name, ok, detail):
    RESULTS.append(ok)
    say(("PASS  " if ok else "FAIL  ") + name + ": " + detail)
    say("")


def at_top(W):
    return abs(W.x) < 0.5


def after(W, ms, fn):
    W.events.append((W.ms() + ms, fn))
    W.events.sort(key=lambda e: e[0])


# 1 home from mid travel, one dry cycle, Rev H, no beams
W = World(600.0)
m = build("REVH", {}, W)
t0 = W.t_us
m.guarded(m.home)
h = (W.x, W.en, (W.t_us - t0) / 1e6)
t0 = W.t_us
ok = m.guarded(m.cycle)
case("1 Rev H, switches only: home from 600 mm down, one dry cycle",
     ok is True and at_top(W) and abs(h[0]) < 0.5 and 1349.0 <= W.max_x <= 1351.0 and m.fault_count == 0 and W.max_v <= 30.1 and not W.stalled,
     "home took %.1f s and ended at %+.2f mm true; cycle reached %.2f mm true (commanded 1350), ended at %+.2f mm, top speed %.1f mm/s, "
     "cycle time %.1f s, top switch offset %+.2f mm, faults %d, driver %s at rest"
     % (h[2], h[0], W.max_x, W.x, W.max_v, (W.t_us - t0) / 1e6, m.last_slip_mm, m.fault_count, "ON" if W.en == 0 else "off"))

# 2 STOP key on the way down
W = World(0.0)
m = build("REVH", {}, W)
m.guarded(m.home)
W.keys = [(W.ms() + 10000, "x")]
t0 = W.ms()
ok = m.guarded(m.cycle)
t_off = [t for t, v in W.en_log if v == 1 and t > t0][0] - t0
x_stop = W.x
case("2 STOP key 10 s into the descent", ok is None and m.state == "STOPPED" and W.en == 1 and W.speed() == 0 and 200 < W.x < 400,
     "driver off %d ms after the start of the cycle (key sent at 10000 ms), gondola left at %.1f mm, state %s" % (t_off, x_stop, m.state))
m.do_key("1")
r1 = m.state
m.recover()
case("2b after STOP: cycle refused, then g homes to the top", r1 == "STOPPED" and m.state == "IDLE" and at_top(W) and m.stage == "TOP",
     "state after the refused key %s; after g: state %s, gondola at %+.2f mm, stage %s" % (r1, m.state, W.x, m.stage))

# 3 STOP button during homing; g refused while it is open
W = World(500.0)
m = build("REVH", {}, W)
after(W, 8000, lambda: setattr(W, "stop_open", True))
ok = m.guarded(m.home)
x3 = W.x
m.recover()
case("3 STOP button opens 8 s into homing; g refused while STOP is open", ok is None and m.state == "STOPPED" and W.en == 1 and 400 < x3 < 450 and W.x == x3,
     "gondola stopped at %.1f mm, driver off, state %s, did not move on g" % (x3, m.state))

# 4 time limit on the way down (limit made short on purpose)
W = World(0.0)
m = build("REVH", {}, W, dict(T_DOWN_MS=5000))
m.guarded(m.home)
ok = m.guarded(m.cycle)
case("4 time limit: T_DOWN_MS set to 5000 on purpose", ok is None and m.state == "FAULT" and W.speed() == 0 and 100 < W.x < 160 and "TIME LIMIT" in m.fault_log[-1][3],
     "motion cut at %.1f mm, state %s, driver %s, log: %s" % (W.x, m.state, "ON, holding" if W.en == 0 else "off", m.fault_log[-1][3]))

# 5 beams and lamps: normal delivery, can taken 4 s after arrival
W = World(0.0)
m = build("REVH", BEAMS, W)
m.guarded(m.home)
W.can_in = True
mark = {}
orig_taken = m.wait_taken
def wt():
    mark["arrive"] = W.ms()
    after(W, 4000, lambda: setattr(W, "can_in", False))
    r = orig_taken()
    mark["left"] = W.ms()
    return r
m.wait_taken = wt
ok = m.guarded(m.cycle, False)
hold = (mark["left"] - mark["arrive"] - 4000) / 1000
case("5 beams and lamps fitted: can in at the top, down, taken 4 s after arrival, return",
     ok is True and at_top(W) and 4.9 <= hold <= 5.2 and W.lamp_log == ["white", "blue", "white", "green", "blue"] and m.top_ok,
     "gondola left the pick-up %.2f s after the beam cleared (hold time 5.0 s); lamps in order: %s; top beam clear at the end %s"
     % (hold, " > ".join(W.lamp_log), m.top_ok))

# 6 can put back 3 s into the hold: the count restarts
W = World(0.0)
m = build("REVH", BEAMS, W)
m.guarded(m.home)
W.can_in = True
mark = {}
orig_taken = m.wait_taken
def wt6():
    mark["arrive"] = W.ms()
    after(W, 3000, lambda: setattr(W, "can_in", False))      # taken
    after(W, 6000, lambda: setattr(W, "can_in", True))       # put back 3 s later
    after(W, 9000, lambda: setattr(W, "can_in", False))      # taken again
    r = orig_taken()
    mark["left"] = W.ms()
    return r
m.wait_taken = wt6
ok = m.guarded(m.cycle, False)
stay = (mark["left"] - mark["arrive"]) / 1000
case("6 can taken at 3 s, put back at 6 s, taken again at 9 s", ok is True and 13.9 <= stay <= 14.3 and at_top(W),
     "gondola stayed %.2f s at the pick-up (9 s + 5 s hold = 14 s): the first 3 s of clear beam did not count" % stay)

# 7 can not taken: stays down, lamps green, g refused until the can is gone
W = World(0.0)
m = build("REVH", BEAMS, W, dict(T_TAKE_MS=20000))
m.guarded(m.home)
W.can_in = True
ok = m.guarded(m.cycle, False)
s7 = (m.state, W.x, W.lamp_log[-1], m.fault_log[-1][3])
m.recover()
x7 = W.x
W.can_in = False
m.recover()
case("7 can not taken (T_TAKE_MS set to 20 s): stays down, lamps green; g refused with the can in, works after it is taken",
     ok is None and s7[0] == "FAULT" and abs(s7[1] - 1350) < 1 and s7[2] == "green" and "NOT TAKEN" in s7[3] and abs(x7 - 1350) < 1 and at_top(W) and m.state == "IDLE",
     "state %s at %.1f mm, lamps %s, log: %s; first g: gondola still at %.1f mm; after the can is taken, g: gondola at %+.2f mm, state %s"
     % (s7[0], s7[1], s7[2], s7[3], x7, W.x, m.state))

# 8 can put back just as the gondola leaves: top beam blocked at the top, new can refused until clear
W = World(0.0)
m = build("REVH", BEAMS, W)
m.guarded(m.home)
W.can_in = True
orig_top = m.go_top
def gt8(*a, **k):
    W.can_in = True                                          # put back as it starts up
    return orig_top(*a, **k)
orig_taken = m.wait_taken
def wt8():
    after(W, 2000, lambda: setattr(W, "can_in", False))
    return orig_taken()
m.wait_taken, m.go_top = wt8, gt8
ok = m.guarded(m.cycle, False)
log8 = m.fault_log[-1][3]
n_before = m.cycles_run
again = m.guarded(m.cycle, False)
W.can_in = False
for _ in range(80):
    m.idle_service(); W.advance(20000)
ok_after = m.top_ok
case("8 can put back as the gondola leaves the pick-up", ok is False and "TOP NOT CLEAR" in log8 and again is False and m.cycles_run == n_before and ok_after and m.state == "IDLE",
     "log: %s; next cycle refused (cycles run stays %d); after the can is taken out the top beam is accepted clear: %s" % (log8[:60], m.cycles_run, ok_after))

# 9 wrong direction: homing drives down, bottom switch stops it
W = World(1340.0, down_dir=0)
m = build("REVH", {}, W)
ok = m.guarded(m.home)
case("9 wrong motor direction, start 10 mm above the pick-up: homing drives DOWN, the bottom switch stops it",
     ok is None and m.state == "FAULT" and W.speed() == 0 and W.x < BOT_PAD and "bottom switch" in m.fault_log[-1][3],
     "stopped at %.1f mm true (switch trips at 1353, pad at 1356). log: %s" % (W.x, m.fault_log[-1][3][:70]))

# 10 travel wrong: real travel 1 % longer than commanded, bottom switch trips before the pick-up
W = World(0.0)
m = build("REVH", {}, W, dict(MM_CAL=0.99))
m.guarded(m.home)
ok = m.guarded(m.cycle)
case("10 limit switch hit unexpectedly: MM_CAL set wrong so the gondola overruns, bottom switch trips on the way down",
     ok is None and m.state == "FAULT" and W.speed() == 0 and BOT_TRIP <= W.x < BOT_PAD and "BOTTOM SWITCH" in m.fault_log[-1][3] and m.stage is None,
     "stopped at %.2f mm true, %.2f mm past the trip point; log: %s" % (W.x, W.x - BOT_TRIP, m.fault_log[-1][3][:60]))

# 11 stall going up at the run speed: steps lost, top switch not where the count says
W = World(0.0, stall_up_over=25.0)
m = build("REVH", {}, W)
m.guarded(m.home)
ok = m.guarded(m.cycle)
case("11 motor stalls going up above 25 mm/s (run speed 30)", ok is None and m.state == "FAULT" and "top switch not found" in m.fault_log[-1][3],
     "gondola left at %.0f mm true; log: %s" % (W.x, m.fault_log[-1][3][:75]))
W = World(0.0, stall_up_over=25.0)
m = build("REVH", {}, W)
m.guarded(m.home)
ok30 = m.guarded(m.speed_test, 30)
m.recover() if m.state != "IDLE" else None
ok20 = m.guarded(m.speed_test, 20)
case("11b key v on the same plant: speed test at 30 fails, at 20 is clean", ok30 is not True and ok20 is True,
     "30 mm/s: %s; 20 mm/s: %s" % ("clean" if ok30 else "not clean", "clean" if ok20 else "not clean"))

# 12 top switch lead broken: homing ends on the pad, fault by distance
W = World(100.0, top_sw_dead=True)
m = build("REVH", {}, W)
t0 = W.t_us
ok = m.guarded(m.home)
case("12 top switch never makes (broken lead), start at 100 mm", ok is None and m.state == "FAULT" and W.x == TOP_PAD and "top switch not found" in m.fault_log[-1][3],
     "gondola on the top pad, motor stalled there for about %.0f s at the homing current before the fault. log: %s"
     % ((W.t_us - t0) / 1e6 - 10.6, m.fault_log[-1][3][:50]))

# 13 top switch stuck made
W = World(300.0, top_sw_stuck=True)
m = build("REVH", {}, W)
ok = m.guarded(m.home)
case("13 top switch stuck made (or lead shorted), start at 300 mm", ok is None and m.state == "FAULT" and 300 < W.x < 312 and "still made" in m.fault_log[-1][3],
     "moved %.1f mm down and stopped. log: %s" % (W.x - 300, m.fault_log[-1][3][:60]))

# 14 something in the pick-up beam with the gondola at the top: cycle refused
W = World(0.0, can="blocked_pick")
m = build("REVH", BEAMS, W)
m.guarded(m.home)
ok = m.guarded(m.cycle, False)
case("14 pick-up beam blocked while the gondola is at the top", ok is False and at_top(W) and m.cycles_run == 0, "cycle refused, nothing moved")

# 15 no can at the top: cycle refused
W = World(0.0)
m = build("REVH", BEAMS, W)
m.guarded(m.home)
ok = m.guarded(m.cycle, False)
case("15 beams fitted, no can put in", ok is False and at_top(W) and m.cycles_run == 0, "cycle refused, nothing moved")

# 16 can falls out on the way down: not seen at the pick-up
W = World(0.0)
m = build("REVH", BEAMS, W)
m.guarded(m.home)
W.can_in = True
after(W, 15000, lambda: setattr(W, "can_in", False))
ok = m.guarded(m.cycle, False)
case("16 can gone before the gondola reaches the pick-up", ok is None and m.state == "FAULT" and "CAN NOT SEEN" in m.fault_log[-1][3] and abs(W.x - 1350) < 1,
     "gondola stays at %.1f mm, log: %s" % (W.x, m.fault_log[-1][3][:60]))

# 17 breadboard, A4988, no beams, no STOP input: keys through the menu
W = World(40.0)
m = build("BREADBOARD", dict(USE_STOP_INPUT=False), W, dict(PAUSE_BETWEEN_MS=500))
W.keys = [(100, "0\n"), (20000, "n\n"), (20500, "3\n"), (340000, "s\n")]
W.end_when_idle, W.end_after = True, 342000
try:
    m.menu()
except KeyboardInterrupt:
    pass
case("17 breadboard (A4988), switches only, no STOP input: keys 0, n, 3 through the menu", m.cycles_run == 3 and m.cycles_ok == 3 and W.en == 1 and at_top(W),
     "cycles run %d, clean %d, gondola at %+.2f mm, driver off after Ctrl-C" % (m.cycles_run, m.cycles_ok, W.x))

# 18 jog and typed position, soft limits
W = World(0.0)
m = build("REVH", {}, W)
m.guarded(m.home)
m.guarded(m.jog, False, 20.0)
x_a = W.x
m.guarded(m.goto, 5000.0)
x_b = W.x
m.guarded(m.jog, True, 20.0)
case("18 soft limits: jog up at the top is refused, a typed 5000 mm goes to 1351, jog down there is refused",
     abs(x_a) < 0.5 and abs(x_b - 1351) < 0.6 and abs(W.x - x_b) < 0.01, "after the jog up: %+.2f mm; after the typed move: %.2f mm; after the jog down: %.2f mm" % (x_a, x_b, W.x))

# 19 jog before homing stops on the switch
W = World(4.0)
m = build("REVH", {}, W)
m.guarded(m.jog, False, 20.0)
case("19 jog 20 mm up before homing, 4 mm below the top", TOP_PAD < W.x <= TOP_TRIP and W.speed() == 0, "stopped by the top switch at %.2f mm true (trip -3, pad -6)" % W.x)

# 20 drop test: holds, then creeps
W = World(0.0)
m = build("REVH", {}, W)
m.guarded(m.home)
m.guarded(m.goto, 300.0)
held = m.guarded(m.drop_test)
W.creep = 0.5
m.guarded(m.goto, 300.0)
crept = m.guarded(m.drop_test)
moved = m.last_slip_mm
case("20 key z drop test: plant that holds, then a plant that creeps 0.5 mm/s with the driver off", held is True and crept is False and 28 < moved < 32,
     "first: held. Second: reported %+.1f mm in 60 s (plant moved 30)" % moved)

# 21 both switches made: nothing moves
W = World(200.0, top_sw_stuck=True)
m = build("REVH", {}, W, dict(MADE=0))
W.x = BOT_TRIP + 1
ok = m.guarded(m.home)
case("21 both limit switches read made", ok is None and W.x == BOT_TRIP + 1 and "both limit switches" in m.fault_log[-1][3], "home refused, nothing moved")

# 22 STOP loop open at the start
W = World(50.0, stop_open=True)
m = build("REVH", {}, W)
m.do_key("0"); m.do_key("j"); m.do_key("1")
case("22 STOP loop open at the start (no button or link on J6)", W.x == 50.0 and W.en == 1, "home, jog and cycle refused, gondola did not move")

# 23 coupling loose
W = World(500.0, loose=True)
m = build("REVH", {}, W, dict(T_HOME_MS=30000))
ok = m.guarded(m.home)
case("23 coupling loose (motor turns, nothing moves), T_HOME_MS set to 30 s to keep the mock short", ok is None and m.state == "FAULT" and "TIME LIMIT" in m.fault_log[-1][3],
     "log: %s" % m.fault_log[-1][3])

# 24 ramp: a move asked to jump to speed would stall the mock motor; the ramp keeps it under the pull-in jump
W = World(0.0)
m = build("REVH", {}, W, dict(ACCEL_MM_S2=40.0))
m.guarded(m.home)
m.guarded(m.goto, 100.0)
good = abs(W.x - 100) < 0.5
W2 = World(0.0)
m2 = build("REVH", {}, W2, dict(START_MM_S=30.0))
m2.guarded(m2.home)
W2.pull_in = 12.0
m2.guarded(m2.goto, 100.0)
case("24 ramp: 100 mm move with the ramp arrives; with START_MM_S set to 30 (no ramp) the mock motor stalls",
     good and W2.x < 50, "with ramp: %.2f mm true; no ramp: %.2f mm true" % (W.x, W2.x))

say("%d of %d mock cases pass. This is a desktop mock: MicroPython on a board is NOT tested." % (sum(RESULTS), len(RESULTS)))
io.open(HERE + "/sim_result.txt", "w", encoding="utf-8", newline="\n").write("\n".join(OUT) + "\n")
