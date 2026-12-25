#!/usr/bin/env bash
# One picture of every KITT LINK tab, with demo traffic and an empty sample data folder.
set -u
mkdir -p pictures data
tabs=$(python3 -c "from services.pi_services import link_admin as l; print(*l.TABS)")
shot() { n=$1; shift; GDK_SCALE=2 timeout 90 xvfb-run -a -s "-screen 0 3840x2400x24" python3 -m services.pi_services.link_monitor --gui --demo --demo-speed 3 --duration 6 --no-log --no-usbmon --data-dir "$PWD/data" --webapp-data "$PWD/data" --snapshot-size 1600x900 --snapshot "pictures/$n.png" "$@" > "pictures/$n.log" 2>&1; echo "$n exit $? $(ls -s pictures/$n.png 2>/dev/null | cut -d' ' -f1) KB"; }
export -f shot
for t in $tabs; do shot "$t" --tab "$t" --snapshot-admin; done
shot monitor-everyone --tab monitor
# The full layout view: with the demo's marked trains, at the Pi's screen size, and as it looks without --demo (no trains).
shot monitor-full --tab monitor --layout-view full
shot monitor-full-pi --tab monitor --layout-view full --snapshot-size 1920x1040
shot monitor-pi --tab monitor --snapshot-size 1920x1040
GDK_SCALE=2 timeout 90 xvfb-run -a -s "-screen 0 3840x2400x24" python3 -m services.pi_services.link_monitor --gui --duration 6 --no-log --no-usbmon --socket "$PWD/data/link.sock" --data-dir "$PWD/data" --webapp-data "$PWD/data" --snapshot-size 1600x900 --snapshot pictures/monitor-full-no-demo.png --layout-view full > pictures/monitor-full-no-demo.log 2>&1; echo "monitor-full-no-demo exit $?"
python3 -m services.pi_services.link_monitor --headless --demo --duration 1 --no-log --layout-view full > pictures/terminal-full.txt 2>&1
shot roster-window --roster-window --pick-roster 6313
shot cirkitt-simulate --tab cirkitt --snapshot-admin --cirkitt-panel Simulate
python3 - > pictures/scope.log 2>&1 <<'PY'
# The virtual oscilloscope's screen: a simulation of the recorded wiring, not a measurement.
from services.pi_services import cirkitt_gui as g, cirkitt_model as cm, cirkitt_scope as s
w = cm.load_wiring()
ch = s.channels_for(w); print([c.label for c in ch][:40])
v = [c for c in ch if c.label == "V U2 TRACK_A_1"]
r = s.run(w, v, 5e-4); print(s.readout_text(r), r.error)
open("pictures/scope.png", "wb").write(g.render_scope_png(r, 1400, 620))
PY
cat > shot_fault.py <<'PY'
# TEST PICTURE ONLY: the System tab with Kind = Sensors and a MADE-UP fault on the EX-CSB1. Then Find is typed into and
# its Esc signal sent, to see that it clears the filters. Nothing here is a real report.
import sys
import gi
gi.require_version("Gtk", "3.0")
from gi.repository import GLib, Gtk
from services.pi_services import link_bms as b, link_monitor as lm, link_system as ls
real, entries, old = ls.live_health, [], Gtk.SearchEntry.set_placeholder_text
def health(*a, **k):
    out = real(*a, **k)
    out["csb1"] = out["track:main"] = ls.Health(ls.FAULT, "MADE-UP FAULT")
    return out
ls.live_health = health
def placeholder(self, text):
    entries.append(self)
    return old(self, text)
Gtk.SearchEntry.set_placeholder_text = placeholder
if "--esc" in sys.argv:
    sys.argv.remove("--esc")
    def esc():
        e = [e for e in entries if e.get_placeholder_text() == "tag, name or id"][0]
        e.set_text("fridge")
        def send():
            print("Find before Esc:", repr(e.get_text()))
            e.emit("stop-search")
            print("Find after Esc:", repr(e.get_text()))
            return False
        GLib.timeout_add(1000, send)
        return False
    GLib.timeout_add(2000, esc)
else:
    d = b.Filters.__init__.__defaults__
    b.Filters.__init__.__defaults__ = (d[0], d[1], frozenset({"sensors"}), *d[3:])
sys.exit(lm.main(sys.argv[1:]))
PY
for n in system-hidden-fault system-esc; do
  e=; [ $n = system-esc ] && e=--esc
  GDK_SCALE=2 PYTHONPATH=. timeout 90 xvfb-run -a -s "-screen 0 3840x2400x24" python3 shot_fault.py $e --gui --demo --demo-speed 3 --duration 6 --no-log --no-usbmon --data-dir "$PWD/data" --webapp-data "$PWD/data" --snapshot-size 1600x900 --snapshot "pictures/$n.png" --tab system --snapshot-admin > "pictures/$n.log" 2>&1; echo "$n exit $?"
done
tail -n 3 pictures/*.log | cut -c1-300
exit 0
