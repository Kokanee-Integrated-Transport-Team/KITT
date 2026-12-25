KP="$LOCALAPPDATA/Programs/KiCad/10.0/bin"; B=kitt-node.kicad_pcb; rm -rf factory; mkdir -p factory/gerbers
"$KP/kicad-cli.exe" pcb export gerbers -l F.Cu,B.Cu,F.Mask,B.Mask,F.Paste,F.SilkS,B.SilkS,Edge.Cuts --subtract-soldermask -o factory/gerbers/ $B | tail -1
"$KP/kicad-cli.exe" pcb export drill --format excellon --excellon-separate-th -o factory/gerbers/ $B | tail -1
"$KP/kicad-cli.exe" pcb export pos --format csv --units mm --side front -o pos.csv $B | tail -1
"$KP/kicad-cli.exe" pcb export step --subst-models -f -o kitt-node.step $B 2>&1 | tail -1
"$KP/kicad-cli.exe" sch export pdf -o kitt-node-schematic.pdf kitt-node.kicad_sch | tail -1
PYTHONIOENCODING=utf8 py - <<'P'
import csv,shutil,os
from design import PARTS
fac={r for r,p in PARTS.items() if p[7]=="factory"}
g={}
for r in sorted(fac,key=lambda r:(r[0],int(r[1:]))):
    p=PARTS[r]; g.setdefault((p[1],p[2].split(":")[1],p[8]),[]).append(r)
w=csv.writer(open("factory/BOM.csv","w",newline="")); w.writerow(["Comment","Designator","Footprint","LCSC Part #"])
for (v,f,l),rs in g.items(): w.writerow([v,",".join(rs),f,l])
w=csv.writer(open("factory/CPL.csv","w",newline="")); w.writerow(["Designator","Mid X","Mid Y","Layer","Rotation"]); n=0
for d in csv.DictReader(open("pos.csv")):
    if d["Ref"] in fac: w.writerow([d["Ref"],d["PosX"]+"mm",d["PosY"]+"mm","Top",d["Rot"]]); n+=1
assert n==len(fac),(n,len(fac)); print("factory parts",n,"lines",len(g))
shutil.make_archive("factory/kitt-node-gerbers","zip","factory/gerbers"); os.remove("pos.csv")
P
for s in top bottom; do "$KP/kicad-cli.exe" pcb render --side $s -w 1100 --height 1080 --zoom 1 -o kitt-node-$s.png $B >/dev/null 2>&1; done
rm -f r_*.png cu.png; ls -la . factory factory/gerbers
