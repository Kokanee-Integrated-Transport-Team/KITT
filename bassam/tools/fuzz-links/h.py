import sys, types, os
for name in ("fcntl", "termios", "pwd", "grp"):
    try: __import__(name)
    except ImportError:
        m = types.ModuleType(name); m.__getattr__ = (lambda a: [] if a == "__all__" else 0); sys.modules[name] = m
ROOT = os.environ["TREE"]
sys.path.insert(0, ROOT); os.chdir(ROOT)
from services.pi_services import cirkitt_checks as cc, cirkitt_erc as ce, cirkitt_model as cm, cirkitt_wirechecks as wc, link_system as ls
from tests.unit import test_cirkitt_checks as lb
REAL = cm.load_parts()

def pp(ident, pins, **extra):
    return cm.parse_part({"id": ident, "title": ident, "pins": [dict(name=p[0], type=p[1], **({"v_max": p[2]} if len(p) > 2 and p[2] else {})) for p in pins], **extra}, ident)

P = dict(REAL)
for p in [
    pp("outlet", [("L", "passive"), ("N", "passive"), ("PE", "passive")]),
    pp("psu", [("V_POS", "power_out"), ("V_NEG", "passive")], drives=[{"plus": "V_POS", "minus": "V_NEG"}]),
    pp("psuac", [("AC_L", "power_in", 264.0), ("AC_N", "passive", 264.0), ("PE", "passive"), ("V_POS", "power_out"), ("V_NEG", "passive")],
       drives=[{"plus": "V_POS", "minus": "V_NEG"}]),
    pp("relay", [("VCC", "power_in", 5.0), ("GND", "passive"), ("IN", "input", 5.0), ("COM", "passive", 250.0), ("NO", "passive", 250.0)]),
    pp("strip0", [("L_IN", "passive"), ("L_OUT", "passive")]),
    pp("inverter", [("DC_POS", "power_in", 15.0), ("DC_NEG", "passive"), ("AC_L", "passive", 250.0), ("AC_N", "passive", 250.0)]),
    pp("decoder15", [("A", "passive", 15.0), ("B", "passive", 15.0)], loads=[{"plus": "A", "minus": "B", "kind": "dcc"}]),
    pp("decoder15v", [("A", "passive"), ("B", "passive")], loads=[{"plus": "A", "minus": "B", "kind": "dcc", "volts": 15.0}]),
    pp("dccrail", [("R1", "passive"), ("R2", "passive")], loads=[{"plus": "R1", "minus": "R2", "kind": "dcc"}]),
    pp("term", [("A", "passive"), ("B", "passive")], bridges=[["A", "B"]]),
    pp("fuse", [("A", "passive", 250.0), ("B", "passive", 250.0)]),
    pp("passive5", [("X", "passive", 5.0), ("OC", "open_collector", 5.0), ("OUT", "output", 5.0)]),
]: P[p.id] = p

def erc(wires, data=None, places=(), full=True, mains="outlet", psu="psu"):
    data = data if data is not None else lb.bench()
    system = ls.parse_system(data)
    ids = {d["id"] for d in data["devices"]}
    base = [{"id": "mains", "part": mains, "ref": "X1"}, {"id": "psu", "part": psu, "ref": "PS1"},
            {"id": "mega", "part": "arduino-mega-2560", "ref": "U2"}, {"id": "csb1", "part": "ex-csb1", "ref": "U1"},
            {"id": "track", "part": "track-section", "ref": "TR1"}]
    base = [b for b in base if b["id"] in ids]
    doc = {"schema_version": 1, "place": base + list(places),
           "wires": [dict(zip(("id", "from", "to"), (f"W{i+1}",) + tuple(w[:2])), **(w[2] if len(w) > 2 else {})) for i, w in enumerate(wires)]}
    w = cm.parse_wiring(system, P, [("b.toml", doc)])
    return w, (ce.run_erc(w) if full else ce.check_domains(w))

def show(title, wires, data=None, places=(), wire=False, **k):
    print("##", title)
    try: w, f = erc(wires, data, places, **k)
    except Exception as e: print("   EXC", type(e).__name__, e); return
    f = [x for x in f if x.level != "INFO"]
    for x in f: print(f"   {x.level:12} {x.rule}: {x.text[:230]}")
    if not f: print("   (nothing)")
    if wire:
        for r in wc.run(w): print(f"      wire {r.verdict} | {r.check} | {r.text[:110]} {r.missing}")
def place(i, part, ref=None): return {"id": i, "title": i, "part": part, "ref": ref or i.upper()}
def bench(devs=(), links=(), **chg):
    d = lb.bench()
    d["devices"] += [lb.device(i, k, 540 + 80 * n, **(o[0] if o else {})) for n, (i, k, *o) in enumerate(devs)]
    d["links"] += [lb.link(*l[:2], **(l[2] if len(l) > 2 else {})) for l in links]
    return d
