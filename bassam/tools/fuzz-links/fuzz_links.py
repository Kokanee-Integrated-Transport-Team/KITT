from h import *
import random, json, sys
R = random.Random(7); out = []
nets = ["", "dc", "dcc", "ac", "logic"]
for n in range(4000):
    k = R.randint(2, 4); devs = []
    for i in range(k):
        o = {}
        if R.random() < .4: o["supply_v"] = R.choice([5.0, 12.0, 24.0, 48.0, 120.0])
        if R.random() < .3: o["supply_a"] = R.choice([1.0, 5.0])
        if R.random() < .4: o["draw_a"] = R.choice([0.5, 8.0])
        devs.append((f"d{i}", R.choice(["power", "controller", "output", "track"]), o))
    ids = ["mains", "psu", "csb1", "mega"] + [x[0] for x in devs]
    links = []
    for _ in range(R.randint(1, 4)):
        a, b = R.sample(ids, 2); o = {}
        net = R.choice(nets)
        if net: o["net"] = net
        o["kind"] = "power" if R.random() < .8 else "logic"
        if R.random() < .3: o["volts"] = R.choice([5.0, 12.0, 48.0, 120.0])
        if R.random() < .7: o["awg"] = R.choice([14, 18, 22, 26])
        if R.random() < .7: o["length_m"] = R.choice([1.0, 10.0])
        if R.random() < .7: o["current_a"] = R.choice([0.1, 3.0, 20.0])
        if R.random() < .3: o["fuse_a"] = 10.0
        if R.random() < .3: o["trip_a"] = 5.0
        links.append((a, b, o))
    if len({(a, b) for a, b, _ in links}) < len(links): continue
    d = bench(devs, links)
    wires = [{"id": f"W{i}", "from": f"{a}:X", "to": f"{b}:X", "link": f"{a} -> {b}", **{q: v for q, v in o.items() if q in ("awg", "length_m", "current_a")}} for i, (a, b, o) in enumerate(links)]
    try:
        s = ls.parse_system(d)
        rep = [[r.subject, r.check, r.verdict] for r in cc.run_checks(s, "b").results]
        used = sorted({x for a, b, _ in links for x in (a, b)})
        w = cm.parse_wiring(s, {"t": pp("t", [("X", "passive")])}, [("w.toml", {"schema_version": 1, "place": [{"id": u, "part": "t", "ref": u.upper()} for u in used], "wires": wires})])
        wr = [[r.subject, r.check, r.verdict] for r in wc.run(w)]
        out.append([n, links, rep, wr])
    except Exception as e: out.append([n, links, repr(e), None])
json.dump(out, open(sys.argv[1], "w"))
