"""Load check for the KITT track supports. Paper only; a second engineer must check it (D-552).

Run: python docs/track-supports/load_check.py
Units: N, m, Pa. Every input marked E is an estimate; none is a site measurement.
"""
g = 9.81
E = 200e9
FY = 227e6          # E: 33 ksi strut steel, to confirm on the maker's sheet
PHI = 0.9
SLOT = 0.85         # E: section left after slots
# Strut section properties, maker's published values (41x82 = P5000 size, 41x41 = P1000 size)
S82, I82, W82 = 10.3e-6, 45.7e-8, 4.54
S41, I41, W41 = 3.31e-6, 7.70e-8, 2.81

PLY = 600           # kg/m3, E
TRAIN = 1.5         # kg/m, E
PERSON_DOWN = 1000  # N, one person's hand load or hang, E
PERSON_SIDE = 500   # N, E
S02 = 1.3           # E: bounding S(0.2); the real value needs the hazard tool and the site class
SP = 4.0            # the code's upper limit for Sp, so building height and Rp do not matter
CE = 0.3 * S02 * 1.0 * SP
CV = 1.0            # vertical shake allowance, own choice

BEAM = 2.591; SLAB = 3.302; RAIL = 2.300
DECK_TOP = RAIL - 0.015
TRAPEZE_BOTTOM = DECK_TOP - 0.018 - 0.082 - 0.041


def line_load(width, extra):
    deck = width * 0.018 * PLY
    lips = 2 * 0.118 * 0.012 * PLY
    return deck + lips + extra + 2 * W82 + TRAIN


single = line_load(0.25, 2.5)
double = line_load(0.50, 3.5)
w1, w2 = 19.0, 25.0   # kg/m used below, rounded up
assert single <= w1 and double <= w2, (single, double)


def bend(name, M, S):
    s = M / S
    u = s / (PHI * FY)
    print(f"  {name}: {M:6.0f} Nm -> {s/1e6:5.0f} MPa, use {u:4.0%}")
    assert u < 1


def carrier():
    L = 2.65
    w = w1 * g
    print("CARRIER, two 41x82 rails, 2.65 m clear, the longest bay")
    dead = w * L**2 / 8
    # a person at the lip loads one rail more than the other
    share = (0.131 + 0.105) / 0.210
    live = PERSON_DOWN * L / 4 * share
    bend("worst rail, person at mid-span", 1.25 * dead / 2 + 1.5 * live, S82 * SLOT)
    print(f"  same load on 41x41 rails: {(1.25*dead/2+1.5*live)/(S41*SLOT)/1e6:.0f} MPa, too much")
    sag = 5 * w * L**4 / (384 * E * 2 * I82) * 1e3
    tr = 5 * TRAIN * g * L**4 / (384 * E * 2 * I82) * 1e3
    loco = 2 * 0.7 * g * L**3 / (48 * E * 2 * I82) * 1e3
    print(f"  own sag {sag:.1f} mm (shimmed out), train {tr+loco:.2f} mm (target 1)")
    side = CE * w * L**2 / 8
    print(f"  sideways shake: {side:.0f} Nm shared by both rails")


def post_h():
    print("TYPE H, beam hanger: 4 posts, 0.50 x 0.34 m, 3.05 m of shelf")
    W = w1 * g * 3.05
    dead = W / 4
    down = PERSON_DOWN * (0.17 + 0.131) / 0.34
    T1 = 1.25 * dead + 1.5 * down
    print(f"  shelf on one hanger {W/g:.0f} kg; worst post, person hanging {T1:.0f} N")
    arm = BEAM - TRAPEZE_BOTTOM
    H = CE * W
    Mp = H / 4 * arm
    T2 = (1 + CV) * dead / 2 + Mp / 0.10   # posts act as cantilevers; base with 2 anchors 100 mm apart
    print(f"  earthquake side force {H:.0f} N; post moment {Mp:.0f} Nm; one anchor {T2:.0f} N pull, {H/8:.0f} N shear")
    Ms = 1.5 * PERSON_SIDE / 4 * arm
    print(f"  person pulling sideways: post moment {Ms:.0f} Nm; one anchor {1.25*dead/2+Ms/0.10:.0f} N")
    bend("post 41x41", max(Mp, Ms), S41 * SLOT)
    # along the track the 2 anchors give no lever, so side diagonals do the work
    V = H * arm / 0.50 / 2
    V1 = H * arm / 0.65
    print(f"  along the track, diagonal each side: {V:.0f} N up or down a post; corner with one diagonal {V1:.0f} N")
    print(f"  without the diagonal one anchor would see {Mp/0.04:.0f} N, so the diagonal is required")
    T2 = max(T2, (1 + CV) * dead + V1)
    print(f"  one anchor of a pair lost, person hanging: {T1:.0f} N on the other")
    return max(T1, T2)


def cross_rail():
    L, a, trib = 2.34, 0.75, 1.20
    print("TYPE R, cross rail 41x82, 2.34 m clear, one frame, 1.2 m of double shelf")
    P = w2 * trib * g
    M = (1.25 * P + 1.5 * PERSON_DOWN) * a * (L - a) / L
    bend("cross rail", M, S82 * SLOT)
    R = (1.25 * P + 1.5 * PERSON_DOWN) * (L - a) / L
    print(f"  end next to the wall: {R:.0f} N down, 2 anchors in shear, {R/2:.0f} N each")
    # phase 1, west leg: single shelf almost at mid-span, frames up to 1.4 m apart
    a1, P1 = 1.32, w1 * 1.4 * g
    bend("cross rail, frame near mid-span", (1.25 * P1 + 1.5 * PERSON_DOWN) * a1 * (L - a1) / L, S82 * SLOT)
    # rail R1 carries two frames: west leg at 1.32 m and the hatch 1 stub at 2.14 m
    q = 1.25 * P1
    rl = (q + 1.5 * PERSON_DOWN) * (L - 1.32) / L + q * (L - 2.14) / L
    bend("cross rail R1, two frames", rl * 1.32, S82 * SLOT)
    # carrier end in front of hatch 2, 0.80 m past its last frame, person at the tip
    # deck there reaches 165 past the straight track on the lounge side (see hatch2), lip outside at 177, hand at 171
    tip = 0.80
    dead = 1.25 * w2 * g * tip**2 / 4
    for name, hand in (("250 wide deck", 0.131), ("290 wide deck", 0.171)):
        bend(f"carrier tip at hatch 2, {name}", dead + 1.5 * PERSON_DOWN * tip * (hand + 0.105) / 0.210, S82 * SLOT)
    # R8 outside hatch 2: posts 650 apart so that both tracks pass
    bend("trapeze R8, 41x41, posts 650 apart", (1.25 * P + 1.5 * PERSON_DOWN) * 0.65 / 4, S41 * SLOT)
    arm = SLAB - 0.15 - 0.082 - TRAPEZE_BOTTOM   # longest post
    H = CE * P
    Ms = max(H, 1.5 * PERSON_SIDE) / 2 * arm
    print(f"  longest post {arm:.2f} m; earthquake {H:.0f} N; person sideways {1.5*PERSON_SIDE:.0f} N")
    bend("post 41x41, knee brace ignored", Ms, S41 * SLOT)
    leg = w2 * 4.8 * g * CE
    print(f"  along the leg: {leg:.0f} N in all, two 45 degree braces, {leg/2/0.7071:.0f} N each")
    return max(R / 2, leg / 4)


def hatch2():
    """Track centres at hatch 2 with the turnout moved 0.17 m towards B (proposed, not decided).
    Scaled from the layout map (+/- 15 %). Two shapes bound it: the map's curve moved whole, or stretched."""
    M, move, wall = 36.1, 0.17, 0.117           # map units per metre; m; m
    toe = 0.37 + move                           # toe to panel, m
    def gap(d, length):                         # d metres past the toe
        t = 1 - (1 - d * M / length) ** 0.5
        return 29.4 * t * t / M * 1000
    print("HATCH 2, distance between the two track centres, mm (stretched curve, moved curve)")
    out = {}
    for name, d in (("panel", toe), ("far face", toe + wall), ("frame R8", toe + 0.27)):
        out[name] = gap(d, 32 + move * M), gap(d, 32)
        print(f"  {name}: {out[name][0]:.0f} to {out[name][1]:.0f}")
    side = 44                                   # clearance each side of a track centre in a 559 curve
    print(f"  deck edge needed {out['panel'][1] + side:.0f} past the straight track, 165 given")
    print(f"  R8 post face needed {out['frame R8'][1] + side:.0f} past the straight track, 460 given")
    assert out["panel"][1] + side <= 165 and out["frame R8"][1] + side <= 460


def sizing():
    """What decides the steel: the person or the earthquake, and what a lighter rail would carry."""
    L, w, share = 2.65, w1 * g, 0.236 / 0.210
    dead = 1.25 * w * L**2 / 16                    # one rail
    person = 1.5 * PERSON_DOWN * L / 4 * share
    quake = CE * w * L**2 / 8 / 2
    print("WHAT DECIDES THE SIZE, carrier rail, 2.65 m clear, moment on one rail")
    print(f"  person {person:.0f} Nm, own weight and trains {dead:.0f} Nm, earthquake sideways {quake:.0f} Nm")
    cap41 = PHI * FY * S41 * SLOT
    print(f"  41x41 rail carries {cap41:.0f} Nm: without a person {dead/cap41:.0%} used, "
          f"with a person {(dead+person)/cap41:.0%} used")
    print(f"  heaviest pull a 41x41 rail allows at mid-span: {(cap41-dead)/(1.5*L/4*share):.0f} N of the 1000 N")
    s = 2.65
    while 1.25 * w * s**2 / 16 + 1.5 * PERSON_DOWN * s / 4 * share > cap41:
        s -= 0.01
    print(f"  longest clear span for 41x41 with a person: {s:.2f} m; the beams are 3.05 m apart")
    # two 41x41 back to back, joined at the factory, not slotted: S 0.572 in3, I 0.930 in4, 3.80 lb/ft (P1001 size)
    SB, WB = 0.572 * 16.387e-6, 3.80 * 1.488
    extra = 2 * (WB - W82) * g
    assert SB > S82 * SLOT
    bend("back-to-back rail, person at mid-span", dead + 1.25 * extra * L**2 / 16 + person, SB)
    bend("back-to-back rail, tip at hatch 2, 290 wide deck",
         1.25 * (w2 * g + extra) * 0.8**2 / 4 + 1.5 * PERSON_DOWN * 0.8 * 0.276 / 0.210, SB)
    # hatch 2 with the turnout outside the wall (one option of D-819), 900 mm radius: single shelf, narrow frames
    bend("hatch 2 option with the turnout outside, tip, 250 wide deck",
         1.25 * w1 * g * 0.8**2 / 4 + 1.5 * PERSON_DOWN * 0.8 * share, S82 * SLOT)
    off = 0.37**2 / (2 * 0.9) * 1000
    print(f"  same option, R8 moved 0.3 m south: tracks {off:.0f} mm apart there, post needed at {off+44:.0f}, 149 given")
    assert off + 44 < 125


print(f"Line load: single {single:.1f} -> {w1} kg/m, double {double:.1f} -> {w2} kg/m")
print(f"Earthquake: {CE:.2f} x weight sideways, {CV} x weight extra down")
print(f"Lowest steel {TRAPEZE_BOTTOM*1000:.0f} mm; rail to beam {(BEAM-RAIL)*1000:.0f} mm")
carrier()
t = post_h()
v = cross_rail()
hatch2()
sizing()
print(f"ANCHOR to ask for: rated factored pull at least 4000 N, shear 2000 N (found {t:.0f} and {v:.0f})")
assert t < 4000 and v < 2000
