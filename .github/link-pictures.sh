#!/usr/bin/env bash
# One picture of every KITT LINK tab, with demo traffic and an empty sample data folder; then the panels with
# made-up data (--demo-panels, each marked DEMO DATA, NOT REAL).
set -u
mkdir -p pictures data data-orders
tabs=$(python3 -c "from services.pi_services import link_admin as l; print(*l.TABS)")
shot() { n=$1; shift; timeout 60 xvfb-run -a -s "-screen 0 1920x1200x24" python3 -m services.pi_services.link_monitor --gui --demo --demo-speed 3 --duration 6 --no-log --no-usbmon --data-dir "$PWD/data" --webapp-data "$PWD/data" --snapshot-size 1600x900 --snapshot "pictures/$n.png" "$@" > "pictures/$n.log" 2>&1; echo "$n exit $? $(ls -s pictures/$n.png 2>/dev/null | cut -d' ' -f1) KB"; }
export -f shot
for t in $tabs; do shot "$t" --tab "$t" --snapshot-admin; done
shot monitor-everyone --tab monitor
shot roster-window --roster-window --pick-roster 6313
# The panels with made-up data
shot alarms-demo --tab alarms --demo-panels
shot alarms-picked --tab alarms --demo-panels --pick-alarm track-overload:A
shot orders-demo --tab orders --demo-panels
shot runmode-demo --tab runmode --demo-panels
shot monitor-demo --tab monitor --demo-panels
shot console-panels --tab console --demo-panels --console-input status --console-input alarms --console-input stops --console-input mode
# The alarms that the demo traffic itself raises, after the grace period at the start
shot alarms-traffic --tab alarms --duration 14
# A queue with made-up names: the places and clocks of real queue records, in admin mode
python3 - <<'PY'
import pathlib
from services.pi_services import beer_orders as bo
from services.pi_services import kitt_users as ku

data = pathlib.Path("data-orders").resolve()
users, queue = ku.Users(data, webapp_data=data), bo.BeerQueue(data)
for name, qty, place in (("Pat Example", 1, "ELEV-UNLOAD-01"), ("Sam Sample", 2, "ELEV-UNLOAD-01"), ("Alex Moss", 1, "")):
    print(queue.place(users, name, qty, "test picture", new=users.find(name) is None, place=place).message)
queue.step()
PY
shot orders-queue --tab orders --snapshot-admin --data-dir "$PWD/data-orders" --webapp-data "$PWD/data-orders"
# A smaller window, as on a small screen
shot alarms-small --tab alarms --demo-panels --pick-alarm mega-silent --snapshot-size 1280x720
shot orders-small --tab orders --data-dir "$PWD/data-orders" --webapp-data "$PWD/data-orders" --snapshot-size 1280x720
shot monitor-small --tab monitor --demo-panels --snapshot-size 1280x720
# The planned full layout with an active alarm: made up, and from the demo traffic itself
shot monitor-full-alarm --tab monitor --layout-view full --demo-panels
shot monitor-full-alarm-small --tab monitor --layout-view full --demo-panels --snapshot-size 1280x720
shot monitor-full-traffic --tab monitor --layout-view full --duration 14
shot runmode-full --tab runmode --layout-view full --demo-panels
# Sound muted, in a small window; and with a mute setting that cannot be read
mkdir -p data-muted data-bad
python3 -c "import pathlib; from services.pi_services import kitt_mute as km; km.write_state(True, 'test picture', pathlib.Path('data-muted') / km.STATE_FILE.name)"
echo broken > data-bad/mute_state.json
shot muted-small --tab monitor --demo-panels --data-dir "$PWD/data-muted" --webapp-data "$PWD/data-muted" --snapshot-size 1280x720
shot mute-problem-small --tab monitor --demo-panels --data-dir "$PWD/data-bad" --webapp-data "$PWD/data-bad" --snapshot-size 1280x720
# The longest header there is: the firmware warning, sound muted and a mute problem
timeout 60 xvfb-run -a -s "-screen 0 1920x1200x24" python3 -c "
import sys
from services.pi_services import link_firmware as f, link_monitor as m
f.top_bar_text = lambda checks: 'FIRMWARE: Mega runs kitt_mega 1, expected kitt_mega 2 · CSB1 routes differ from the flashed sketch · readings may be wrong (see Sensors, Board links)'
sys.exit(m.main(sys.argv[1:]))" --gui --demo --demo-panels --demo-speed 3 --duration 6 --no-log --no-usbmon --data-dir "$PWD/data-bad" --webapp-data "$PWD/data-bad" --snapshot-size 1280x720 --snapshot pictures/header-longest-small.png > pictures/header-longest-small.log 2>&1
tail -n 3 pictures/*.log | cut -c1-300
# What a click on the panels does (skipped on CI, which has no GTK)
timeout 60 xvfb-run -a -s "-screen 0 1920x1200x24" python3 -m unittest -v tests.unit.test_link_panel_widgets > pictures/widgets.txt 2>&1
result=$?
cat pictures/widgets.txt
exit $result
