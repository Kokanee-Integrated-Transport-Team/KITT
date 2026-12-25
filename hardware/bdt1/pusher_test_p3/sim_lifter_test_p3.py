"""Desktop mock of the Rev H pins and a simple plant, to run the logic of lifter_test_p3.py. Not hardware.
py sim_lifter_test_p3.py lifter_test_p3.py CASE   with CASE one of: normal boot_mid nocan jam tall loose slipw stuck_home_w wire_cw beam2dead stuckcan lost"""
import sys, types, time as _t
SRC = sys.argv[1]
CASE = sys.argv[2]
SPM = 200 * 16 / 65.973
W = dict(pos=5.0 * SPM if CASE in ("boot_mid",) else 0.0, dir=1, en=1, can="car", t=0.0, slip_w=0.0, stall_at=None, pins={})
if CASE == "jam": W["stall_at"] = 15.0
if CASE == "tall": W["stall_at"] = 5.75
if CASE == "loose": W["stall_at"] = 0.0
if CASE == "nocan": W["can"] = "none"
if CASE == "slipw": W["slip_w"] = 4.0


def mm(): return W["pos"] / SPM


def level(n):
    t = mm(); tw = t - W["slip_w"]
    if n == 13: return 0 if t <= 1.0 else 1
    if n == 12: return 0 if (tw <= 1.0 or CASE == "stuck_home_w") else 1
    if n == 11: return 0 if t >= 8.5 else 1
    if n == 9: return 0 if (tw >= 8.5 and CASE != "wire_cw") else 1
    if n == 10: return 0 if W["can"] in ("car", "plates") else 1
    if n == 8: return 0 if (W["can"] == "ramp" and CASE != "beam2dead") else 1
    if n == 44: return 1
    return 1


class Pin:
    OUT, IN, PULL_UP = 1, 2, 3
    def __init__(self, n, mode=None, pull=None, value=None):
        self.n = n; self.v = value or 0
    def value(self, v=None):
        if v is None:
            return self.v if self.n in (6, 5, 4, 3) else level(self.n)
        if self.n == 6 and v == 1 and W["pins"].get(4, 1) == 0:
            d = 1 if W["pins"].get(5, 0) == 1 else -1
            new = W["pos"] + d
            if W["stall_at"] is not None and d > 0 and new / SPM > W["stall_at"]: new = W["pos"]
            if new / SPM < -2.0 or new / SPM > 31.0: new = W["pos"]
            W["pos"] = new
            if W["can"] in ("car", "plates"):
                W["can"] = "plates" if mm() > 11.0 else "car"
                if mm() > 27.2 and CASE != "stuckcan": W["can"] = "ramp" if CASE != "lost" else "none"
        self.v = v; W["pins"][self.n] = v


class UART:
    def __init__(self, *a, **k): pass
    def write(self, d): pass


m = types.ModuleType("machine"); m.Pin = Pin; m.UART = UART; sys.modules["machine"] = m
tm = types.ModuleType("time")
tm.sleep_us = lambda u: W.__setitem__("t", W["t"] + u / 1e6)
tm.sleep_ms = lambda u: W.__setitem__("t", W["t"] + u / 1e3)
tm.ticks_ms = lambda: int(W["t"] * 1000)
tm.ticks_diff = lambda a, b: a - b
sys.modules["time"] = tm
g = {}
exec(compile(open(SRC, encoding="utf-8").read(), SRC, "exec"), g)
r = g["recover"]()
print("recover ->", r, "state", g["state"], "pos %.1f" % mm(), "TRAIN_OK", W["pins"].get(3))
if r:
    d = g["deliver"]()
    print("deliver ->", d, "state", g["state"], "pos %.1f" % mm(), "TRAIN_OK", W["pins"].get(3), "can", W["can"], "motor off", W["pins"].get(4))
