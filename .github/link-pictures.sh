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
tail -n 3 pictures/*.log | cut -c1-300
exit 0
