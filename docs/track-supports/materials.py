"""Material list and priced lines for the track supports, Phases 1 and 2. Paper only, not an order.

Run: python docs/track-supports/materials.py
Lengths come from the paper design, not from site measurements. Prices are shop pages read on 2026-12-26, in CAD,
before tax and shipping. A part without a shop price is printed as "not known yet" and is in no sum.
"""
from math import ceil

STOCK = 3.048      # m, a 10 ft length
KERF = 0.003
FT = 0.3048
R = 0.559          # curve radius, m

# unit prices, CAD (sources in materials-and-prices.md)
P = dict(deep=313.49, b2b=99.00, s41=30.00, plate=21.99, angle=3.94, brace=13.8413, splice=3.94, corner=7.6042,
         nut=0.88, bolt50=18.48, ply18=142.00, ply12=86.18)


def lengths(pieces):
    """Whole 10 ft lengths needed, longest piece first. Longer runs are cut and spliced."""
    cut = []
    for p in pieces:
        while p > STOCK:
            cut.append(STOCK - KERF); p -= STOCK - KERF
        if p > 0.02:
            cut.append(p)
    bins = []
    for p in sorted(cut, reverse=True):
        for i, b in enumerate(bins):
            if b + p + KERF <= STOCK:
                bins[i] = b + p + KERF
                break
        else:
            bins.append(p)
    return len(bins)


def H(posts, traps, diag):
    return dict(p=[0.447] * posts, t=[0.46] * traps, d=[diag[1]] * diag[0], n_plate=posts, n_angle=posts,
                n_brace=2 * diag[0], cross=0, end=0, traps=traps, anchors=2 * posts)


def Rr(frames, trap, leg):
    # longest post (930) taken; knee brace at each frame, leg brace where the leg has one
    return dict(p=[0.93] * 2 * frames, t=[trap] * frames, d=[0.283] * frames + [0.85] * leg, n_plate=0,
                n_angle=4 * frames, n_brace=2 * (frames + leg), cross=1, end=2, traps=frames, anchors=4)


phase = {
    1: dict(sup={"H1": H(2, 1, (0, 0)), "H2": H(4, 2, (2, 0.50)), "H3": H(4, 2, (2, 0.50)),
                 "R1": Rr(2, 0.46, 0), "R2": Rr(1, 0.46, 1), "R3": Rr(1, 0.46, 1), "R4": Rr(1, 0.46, 0),
                 "R5": Rr(1, 0.56, 1), "R6": Rr(1, 0.46, 1), "R7": Rr(1, 0.46, 0), "R8": Rr(1, 0.74, 0)},
            # one rail line of each leg: north (each side of hatch 1), east (each side of hatch 2), south with the
            # stub to H3, west
            runs=[0.9, 2.7, 3.57, 0.5, 5.2, 4.1], corners=4, splices=3, headers=2,
            deck=2 * (11.86 + 13.5) * FT - 4 * (2 - 3.1416 / 2) * R + 5.2 * FT, pieces=13, s18=4, s12=2),
    2: dict(sup={"H4": H(4, 2, (1, 0.67)), "H5": H(4, 2, (2, 0.50)), "H6": H(4, 2, (2, 0.50)),
                 "H7": H(4, 2, (1, 0.67)), "H8": H(4, 2, (2, 0.50)), "H9": H(4, 2, (2, 0.50)),
                 "R9": Rr(1, 0.46, 1), "R10": Rr(1, 0.46, 0), "R11": Rr(1, 0.46, 0), "R12": Rr(1, 0.46, 1)},
            runs=[10.3 * FT, 14.5 * FT, 27.36 * FT, 15.3 * FT], corners=3, splices=7, headers=0,
            deck=(10.3 + 14.5 + 27.36 + 15.3) * FT - 3 * (2 - 3.1416 / 2) * R, pieces=20, s18=4, s12=2),
}


def one(s, rail):
    """Material in one support at the price per metre used, without anchors, offcuts and carrier rails."""
    m41 = sum(s["p"] + s["t"] + s["d"])
    joints = s["n_angle"] * 4 + s["n_brace"] * 2 + 2 * s["traps"] + 4 * s["cross"]
    return (m41 * P["s41"] + s["cross"] * 2.33 * P[rail]) / STOCK + s["n_plate"] * P["plate"] \
        + (s["n_angle"] + s["end"]) * P["angle"] + s["n_brace"] * P["brace"] + joints * (P["nut"] + P["bolt50"] / 50), m41


for n, ph in phase.items():
    S = ph["sup"].values()
    print(f"\nPHASE {n}")
    nh = sum(k[0] == "H" for k in ph["sup"]); nr = len(ph["sup"]) - nh
    an = sum(s["anchors"] for s in S)
    print(f" supports: {nh} H and {nr} R; anchors {an}; deck {ph['deck']:.1f} m in {ph['pieces']} pieces")
    carrier = 2 * sum(ph["runs"]); cross = [2.33] * sum(s["cross"] for s in S)
    small = [x for s in S for x in s["p"] + s["t"] + s["d"]] + [0.46] * ph["headers"] + [0.6] * ph["corners"]
    deep = lengths(ph["runs"] * 2 + cross); s41 = lengths(small)
    print(f" 41x82: carrier {carrier:.1f} m + cross rails {sum(cross):.1f} m = {carrier+sum(cross):.1f} m, {deep} lengths")
    print(f" 41x41: {sum(small):.1f} m, {s41} lengths; steel in all {carrier+sum(cross)+sum(small):.1f} m, "
          f"{(carrier+sum(cross))*4.54+sum(small)*2.81:.0f} kg")
    q = dict(plate=sum(s["n_plate"] for s in S),
             angle=sum(s["n_angle"] + s["end"] for s in S) + 2 * ph["headers"],
             brace=sum(s["n_brace"] for s in S) + 2 * ph["corners"],
             splice=4 * ph["splices"], corner=2 * ph["corners"])
    beam_side = 2 * sum(s["end"] for s in S)          # holes of the end angles that go to the beam, not to strut
    q["nut"] = 4 * q["angle"] - beam_side + 2 * q["brace"] + 4 * q["splice"] + 3 * q["corner"] \
        + 2 * sum(s["traps"] for s in S) + 6 * ph["pieces"]
    q["bolt50"] = ceil(q["nut"] / 50)
    q.update(ply18=ph["s18"], ply12=ph["s12"], s41=s41)
    tot = 0
    for k, v in dict(deep=deep, **q).items():
        print(f"  {k:7s} {v:4d} x {P[k]:8.2f} = {v*P[k]:9.2f}")
        tot += round(v * P[k], 2)
    alt = tot - deep * (P["deep"] - P["b2b"])
    print(f"  PRICED LINES, not the full cost: {tot:.2f}; with back-to-back rails instead of deep ones {alt:.2f}")
    print(f"  carrier rails, fittings apart, per metre of shelf: deep {2*P['deep']/STOCK:.2f}, back-to-back {2*P['b2b']/STOCK:.2f}")
    wood = ph["s18"] * P["ply18"] + ph["s12"] * P["ply12"]
    print(f"  plywood {wood:.2f}, {wood/ph['deck']:.2f} per metre of shelf")
    print(f"  all priced lines per metre of shelf: {tot/ph['deck']:.2f}, or {alt/ph['deck']:.2f}")
    for k, s in ph["sup"].items():
        c, m = one(s, "deep"); c2, _ = one(s, "b2b")
        print(f"   {k}: {m:.2f} m of 41x41, {s['anchors']} anchors, {c:.2f} deep, {c2:.2f} back-to-back")
assert sum(s["anchors"] for s in phase[1]["sup"].values()) == 52
assert sum(s["anchors"] for s in phase[2]["sup"].values()) == 64
