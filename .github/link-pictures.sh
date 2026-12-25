#!/usr/bin/env bash
# One picture of every KITT LINK tab, with demo traffic and an empty sample data folder.
set -u
mkdir -p pictures data
tabs=$(python3 -c "from services.pi_services import link_admin as l; print(*l.TABS)")
shot() { n=$1; shift; timeout 60 xvfb-run -a -s "-screen 0 1920x1200x24" python3 -m services.pi_services.link_monitor --gui --demo --demo-speed 3 --duration 6 --no-log --no-usbmon --data-dir "$PWD/data" --webapp-data "$PWD/data" --snapshot-size 1600x900 --snapshot "pictures/$n.png" "$@" > "pictures/$n.log" 2>&1; echo "$n exit $? $(ls -s pictures/$n.png 2>/dev/null | cut -d' ' -f1) KB"; }
export -f shot
for t in $tabs; do shot "$t" --tab "$t" --snapshot-admin; done
shot monitor-everyone --tab monitor
shot roster-window --roster-window --pick-roster 6313
shot cirkitt-simulate --tab cirkitt --snapshot-admin --cirkitt-panel Simulate
python3 - > pictures/scope.log 2>&1 <<'PY'
# The virtual oscilloscope's screen: a simulation of the recorded wiring, not a measurement.
from services.pi_services import cirkitt_gui as g, cirkitt_model as cm, cirkitt_scope as s
w = cm.load_wiring()
ch = s.channels_for(w); print([c.label for c in ch][:40])
v = [c for c in ch if c.kind == "v"][:1] + [c for c in ch if c.kind == "i"][:1]
r = s.run(w, v, 1e-3); print(s.readout_text(r), r.error)
open("pictures/scope.png", "wb").write(g.render_scope_png(r, 900, 420))
PY
tail -n 3 pictures/*.log | cut -c1-300
exit 0
