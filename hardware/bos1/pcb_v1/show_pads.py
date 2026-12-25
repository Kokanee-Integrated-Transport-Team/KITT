import os, sys
import pcbnew
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bos1_parts import PARTS, FPLIB

mm = pcbnew.FromMM
for ref, (lib, name, x, y, rot, val, nets) in PARTS.items():
    fp = pcbnew.FootprintLoad(f"{FPLIB}/{lib}.pretty", name)
    fp.SetPosition(pcbnew.VECTOR2I(mm(x), mm(y)))
    fp.SetOrientationDegrees(rot)
    cy = fp.GetCourtyard(pcbnew.F_CrtYd).BBox()
    print(f"{ref:4} crt x {pcbnew.ToMM(cy.GetLeft()):6.2f}..{pcbnew.ToMM(cy.GetRight()):6.2f} y {pcbnew.ToMM(cy.GetTop()):6.2f}..{pcbnew.ToMM(cy.GetBottom()):6.2f}  ", end="")
    print("  ".join(f"{p.GetNumber()}:{nets.get(p.GetNumber(), nets.get(int(p.GetNumber()) if p.GetNumber().isdigit() else p.GetNumber(), '-'))}"
                    f"({pcbnew.ToMM(p.GetPosition().x):.2f},{pcbnew.ToMM(p.GetPosition().y):.2f})" for p in fp.Pads()))
