cd /c/Users/Matthew/Ron/KITT-dispatcher; O=/c/Users/Matthew/Ron/out-2026-12-24/map-dispatch/kitt/ut; mkdir -p $O; rm -f $O/*
for c in SameAsThePage PlainData Proof BeerFirst Directions Faults RightOfWayDecides Modes LongRun TestOval; do (s=$SECONDS; timeout 90 python -m unittest tests.unit.test_traffic_planner.$c > $O/$c 2>&1; echo "exit $? $((SECONDS-s)) s" >> $O/$c) & done; wait
for f in $O/*; do echo "== $(basename $f) $(tail -1 $f)"; grep -v "^\.*$\|^Ran\|^OK\|^exit" $f | cut -c1-400 | head -${1:-25}; done
