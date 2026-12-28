#!/bin/bash
# Export factory files, parts lists and pictures for Rev H, and copy them to Downloads.
set -e
cd "/c/Users/riley/Documents/Beer Elevator PCB/revH/pcb"
K="/c/Users/riley/AppData/Local/Programs/KiCad/10.0/bin"
"$K/kicad-cli.exe" pcb export gerbers --layers "F.Cu,B.Cu,F.Mask,B.Mask,F.Paste,F.SilkS,B.SilkS,Edge.Cuts" --no-x2 --subtract-soldermask -o gerbers/ board.kicad_pcb >/dev/null 2>&1
"$K/kicad-cli.exe" pcb export drill --format excellon --excellon-separate-th --drill-origin absolute --excellon-units mm -o gerbers/ board.kicad_pcb >/dev/null 2>&1
"$K/kicad-cli.exe" pcb export pos --format csv --units mm --side front --smd-only -o pos_all.csv board.kicad_pcb >/dev/null 2>&1
py make_bom_revH.py
py -I export_pack.py
for s in top bottom; do "$K/kicad-cli.exe" pcb render --side $s -w 2400 -h 1100 --quality high -o ../RevH_board_$s.png board.kicad_pcb >/dev/null 2>&1; done
"$K/kicad-cli.exe" pcb render --rotate "-50,0,25" --perspective -w 2200 -h 1300 --quality high --zoom 0.9 -o ../RevH_board_3d.png board.kicad_pcb >/dev/null 2>&1
"$K/kicad-cli.exe" pcb export svg --layers "F.Cu,B.Cu,Edge.Cuts,F.SilkS" --mode-single --exclude-drawing-sheet --page-size-mode 2 -o routed.svg board.kicad_pcb >/dev/null 2>&1
py -I export_pics.py
cp BOM_RevH_full.csv BOM_RevH_factory_assembly.csv RevH_pick_and_place_top.csv ../
cd ..
cp BeerElevator_RevH_gerbers.zip BOM_RevH_full.csv BOM_RevH_factory_assembly.csv RevH_pick_and_place_top.csv RevH_board_top.png RevH_board_bottom.png RevH_board_3d.png RevH_board_copper.png /c/Users/riley/Downloads/
echo exported
