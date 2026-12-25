"""The gondola of ../basket_gondola_print/gondola_print.py, rebuilt LONGER along the track and WITHOUT the roof arm.
That file is only read: its model part (everything above its checks) is run here with three numbers changed, so every part
(tub section, end walls, skyline inlays, roof, front stripe, bosses, can, pad) is the same construction at the new length.
Changes (owner decisions 2026-12-24):
  HY      66.5 -> 71.5   inside length 133 -> 143, so a can 6 off centre and turned 3 degrees rolls in
  EAVE    2.0  -> 0.0    the roof ends flush with the end walls: the sensor brackets on the beam keep their 3 clearance
  arm     removed        no arm part and no arm screw holes in the roof (the arm hit the ceiling at the top stop)
Nothing is written outside this folder."""
import sys, os
sys.dont_write_bytecode = True
_HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
_SRC = _HERE + "/../basket_gondola_print/gondola_print.py"
HY_OLD, HY_NEW = 66.5, 71.5
EAVE_OLD, EAVE_NEW = 2.0, 0.0
_s = open(_SRC, encoding="utf-8").read()
_s = _s[:_s.index("# ---------------- checks ----------------")]
def _rep(a, b):
    global _s
    assert _s.count(a) == 1, a
    _s = _s.replace(a, b)
_rep("HY = 66.5 ", "HY = %.1f " % HY_NEW)
_rep("W_BACK, W_END, SKIN, FLOOR_T, ROOF_T, EAVE = 3.0, 2.5, 2.0, 2.0, 2.0, 2.0", "W_BACK, W_END, SKIN, FLOOR_T, ROOF_T, EAVE = 3.0, 2.5, 2.0, 2.0, 2.0, %.1f" % EAVE_NEW)
_rep("    for x in ARM_SCREWS: m -= rod_z(1.7, x, 0, ZSPR, ZSPR + RISE + 2)\n", "")
_g = globals(); _keep = dict(__file__=_SRC, __name__="gondola_long_src")
_ns = dict(_keep); exec(compile(_s, _SRC, "exec"), _ns)
for _k in ("ASM", "NAMES", "COLOUR", "HOW", "POSE"): _ns[_k].pop("hanger_arm", None)
_ns.pop("ARM", None)
for _k, _v in _ns.items():
    if _k not in ("__file__", "__name__", "__builtins__"): _g[_k] = _v
INSIDE = 2 * HY_NEW; ADDED = 2 * (HY_NEW - HY_OLD)
