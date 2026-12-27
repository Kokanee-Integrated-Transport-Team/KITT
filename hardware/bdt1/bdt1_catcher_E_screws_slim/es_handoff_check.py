"""Top hand-off re-run on the DRAFT gondola for the screw pegs (lip 4.45 at 58, ledge falling to the room, two 14 peg holes).
Runs the 13 checks of ../bdt1_catcher_E_pegs_in_tray/ce_handoff_check.py (read only, method of ../handoff_check) on THIS folder's tub.
That script asks its model for one opening in the floor (EXT_X0, EXT_X1, EXT_H). Here the two 14 holes at y -33 and +33 are given to it
as ONE opening from y -40 to +40 between x 27.1 and 41.1, which is worse than the truth (the floor between the holes is ignored).
The wording of the three rows that describe the opening is rewritten below to say that. No limit is changed.
Run:  py -B es_handoff_check.py      writes check_handoff_E_gondola.json in this folder."""
import sys, os, json, types
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/"); DC = os.path.dirname(HERE)
sys.path.insert(0, HERE); sys.path.insert(1, DC + "/bdt1_catcher_E_pegs_in_tray")

if __name__ == "__main__":
    import es_model as E
    shim = types.ModuleType("ce_model"); shim.__dict__.update({k: v for k, v in E.__dict__.items() if not k.startswith("__")})
    shim.EXT_X0, shim.EXT_X1, shim.EXT_H = E.XP - E.HOLE_R, E.XP + E.HOLE_R, E.YP + E.HOLE_R
    sys.modules["ce_model"] = shim
    import ce_handoff_check as CH
    CH.HERE = HERE; CH.main()
    p = HERE + "/check_handoff_E_gondola.json"; d = json.load(open(p))
    hole = "Two 14 peg holes at y -33 and +33, x 27.1 to 41.1, taken here as one opening from y -40 to +40 (worse than the truth). The finger slot is not changed"
    for q in d["checks"]:
        if q["name"].startswith("floor under each half of the can"): q["note"] = "floor volume met by a can lowered 0.6 from rest, each end, x 38.1 to 76 in steps of 2, mm3, on the draft tub solid. " + hole
        elif q["name"].startswith("floor left under each can end"): q["note"] = "length of floor under the can end; the can is 123 long. Limit taken: 10 with the can 10 off centre. " + hole
        elif q["name"].startswith("seated can cannot drop"):
            q["name"] = "seated can cannot drop into the two peg holes"; q["note"] = "the holes are 14 across under a can of 66.2; each can end has floor beyond the hole. " + hole
    d["note"] = "Top hand-off against the DRAFT gondola for the screw pegs. Model only. Nothing printed or tested. Speeds, forces and stiffness are estimates. The 2D roll model does not contain the floor slot or the peg holes."
    json.dump(d, open(p, "w"), indent=1, default=float)
    print("passed %d failed %d" % (d["passed"], d["failed"])); [print("FAIL:", q["name"], q["value"] if not isinstance(q["value"], dict) else "") for q in d["checks"] if q["result"] == "FAIL"]
