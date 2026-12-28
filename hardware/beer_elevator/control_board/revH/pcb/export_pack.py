"""Write the pick-and-place file (no solder jumpers) and zip the Gerber and drill files."""
import csv
import os
import zipfile

rows = list(csv.reader(open("pos_all.csv")))
out = [rows[0]] + [r for r in rows[1:] if not r[0].startswith("JP")]
csv.writer(open("RevH_pick_and_place_top.csv", "w", newline="")).writerows(out)
print("placement rows", len(out) - 1)
z = zipfile.ZipFile("../BeerElevator_RevH_gerbers.zip", "w", zipfile.ZIP_DEFLATED)
for f in sorted(os.listdir("gerbers")):
    if f.endswith((".gbl", ".gbs", ".gbo", ".gm1", ".gtl", ".gts", ".gtp", ".gto", ".drl")):
        z.write("gerbers/" + f, f)
z.close()
