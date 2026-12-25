#!/bin/bash
# stops only this folder's own background loop: no new slices after the running one
for p in $(ps -ef | grep "[b]g.sh" | awk '{print $2}'); do kill $p; done
