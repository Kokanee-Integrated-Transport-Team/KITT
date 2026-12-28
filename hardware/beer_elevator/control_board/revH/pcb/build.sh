#!/bin/bash
# Rev H full build: netlist -> placed board -> routed board, ground ties, clean-up and all checks.
set -e
cd "/c/Users/riley/Documents/Beer Elevator PCB/revH/pcb"
K="/c/Users/riley/AppData/Local/Programs/KiCad/10.0/bin"
py board.py > board_skidl.log 2>&1
"$K/python.exe" gen_board.py
bash route_and_check.sh
