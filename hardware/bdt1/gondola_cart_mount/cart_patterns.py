"""OpenBuilds C-Beam gantry plate hole patterns, as researched on 2026-12-22. Units mm.
Coordinates are from the plate centre: u = along the beam (the direction the cart travels), v = across the beam.
The face described is the OUTSIDE face (the face away from the wheels: counterbores and the centre recess are on it).

Status words used below:
  "2 sources agree"  the two sources named in SRC give the same number
  "1 source"         one source only
  "NV"               not verified, or an estimate
Nothing here was measured on a part.
"""

SRC = {
    "ooz_xl_page": "https://ooznest.co.uk/product/c-beam-xl-gantry-plate-kit",
    "ooz_xl_drawing": "https://ooznest.co.uk/wp-content/uploads/2026/10/Extra-Large-C-Beam-Gantry-Plate-125x125mm_drawing.png",
    "ooz_m_page": "https://ooznest.co.uk/product/c-beam-gantry-plate/",
    "ooz_m_drawing": "https://ooznest.co.uk/wp-content/uploads/2026/10/Medium-C-Beam-Gantry-Plate-77.5x77.5mm_drawing.png",
    "ooz_l_drawing": "https://ooznest.co.uk/wp-content/uploads/2026/10/Large-C-Beam-Gantry-Plate-75x155mm_drawing.png",
    "bdw_source": "https://bd-warehouse.readthedocs.io/en/latest/_modules/open_builds.html",
    "bdw_docs": "https://bd-warehouse.readthedocs.io/en/latest/openbuilds.html",
    "spool_nut": "https://spool3d.ca/anti-backlash-nut-block-for-8mm-lead-screw-injection-moulded/",
    "spool_xl": "https://spool3d.ca/extra-large-c-beam-gantry-plate/",
    "ooz_m_resources": "https://resources.ooznest.co.uk/aluminium-extrusion-system/linear-motion/extrusion-gantries/c-beam-gantry-plates/medium-c-beam-gantry-plate-77-5x77-5mm-var-cbgp-m",
    "ooz_ms003": "https://resources.ooznest.co.uk/aluminium-extrusion-system/linear-motion/ms-003-motion-set-var-ms-003",
    "ooz_ts012": "https://resources.ooznest.co.uk/aluminium-extrusion-system/transmission/ts-012-transmission-set-var-ts-012",
}


def _grid(du, dv, nu, nv, cu=0.0, cv=0.0):
    return [(cu + (i - (nu - 1) / 2) * du, cv + (j - (nv - 1) / 2) * dv) for i in range(nu) for j in range(nv)]


# ---------------------------------------------------------------- XLarge, 125 x 125 x 6
XL = dict(
    key="xl", name="C-Beam Gantry Plate XLarge", size_u=125.0, size_v=125.0, t=6.0, corner_r=10.0,
    recess=(35.0, 35.0, 1.6),                                   # centre recess on the outside face: u, v, depth
    wheel_fixed=[(u, 50.3) for u in (-50.3, 0.0, 50.3)],        # 5.1 hole, counterbore 9.1 x 1.6
    wheel_ecc=[(u, -50.3) for u in (-50.3, 0.0, 50.3)],         # 7.2 hole for the eccentric spacer, counterbore 12.25 x 1.6
    tapped=_grid(100.6, 60.0, 2, 2),                            # M5 x 0.8 tapped, countersunk on the outside face
    clear=_grid(30, 30, 3, 3) + _grid(20, 80.6, 2, 2) + _grid(65, 80.6, 2, 2) + _grid(60, 20, 2, 2) + _grid(60, 100.6, 2, 2),   # 5.2
    nut=_grid(20, 20, 2, 2),                                    # 5.2, the nut block uses two of these
    slots=[(51.3, 10.0), (51.3, -10.0), (-51.3, 10.0), (-51.3, -10.0)],   # 7.1 x 5.1 slot, long way along u
    d_clear=5.2, d_wheel=5.1, d_ecc=7.2, cb_wheel=9.135, cb_ecc=12.25, cb_depth=1.6,
    status={
        "size 125 x 125 x 6": "2 sources agree (Ooznest drawing, bd_warehouse model); Spool3D lists the same size",
        "wheel holes 100.6 x 100.6 (and a middle pair)": "2 sources agree",
        "four M5 tapped holes 100.6 (u) x 60 (v)": "2 sources agree on the positions. The drawing shows an M5x0.8 thread callout; bd_warehouse models them as tapped, countersunk",
        "5.2 holes: 30 grid 3 x 3; 20 x 80.6; 65 x 80.6; 60 x 20; 60 x 100.6; 20 x 20": "2 sources agree",
        "centre recess 35 x 35 x 1.6": "depth 1.6 in both; 35 x 35 from bd_warehouse only",
        "slots 7.1 x 5.1 at u 51.3, v 10": "1 source (bd_warehouse); the drawing shows them, not dimensioned",
        "which holes are eccentric (7.2)": "1 source (bd_warehouse: the v = -50.3 row); the drawing shows a larger counterbore on one row",
        "one forum user measured 99.7 across the wheel holes": "from the wall_lift README; the forum page could not be opened this time",
    },
    sources=["ooz_xl_drawing", "bdw_source", "ooz_xl_page", "spool_xl"],
)

# ---------------------------------------------------------------- standard ("medium"), 77.15 x 77.15 x 6
STD = dict(
    key="std", name="C-Beam Gantry Plate (standard)", size_u=77.15, size_v=77.15, t=6.0, corner_r=4.635,
    recess=(29.9, 29.9, 1.5),
    wheel_fixed=[(-30.0, -14.25), (30.0, -14.25)],              # 5.1, counterbore 9 x 1.5
    wheel_ecc=[(-30.0, 14.25), (30.0, 14.25)],                  # 7.2, counterbore 12 x 1.5
    tapped=_grid(40, 40, 2, 2) + _grid(20, 60, 2, 2),           # M5 x 0.8: (+/-20, +/-20) and (+/-10, +/-30)
    clear=_grid(60, 30, 2, 3) + _grid(20, 20, 3, 2) + [(0.0, 20.0), (0.0, -20.0), (10.0, 0.0)],    # 5.1
    nut=[(-10.0, 10.0), (-10.0, -10.0)],                        # 5.1, in the recess; (0, +/-10) are in the list above
    slots=[(-5.0, 0.0)],                                        # centre slot, 10 between centres, 5.1 wide
    d_clear=5.1, d_wheel=5.1, d_ecc=7.2, cb_wheel=9.0, cb_ecc=12.0, cb_depth=1.5,
    status={
        "size 77.15 x 77.15 x 6 (sold as 77.5)": "2 sources agree (Ooznest drawing 77.15, bd_warehouse 2 x 38.575)",
        "hole spacings 10, 40, 60 both ways": "2 sources agree",
        "M5 tapped at (+/-20, +/-20) and (+/-10, +/-30)": "bd_warehouse positions; the drawing shows the same eight holes filled as threaded",
        "wheel holes 60 (u) x 28.5 (v)": "1 source for 28.5 (bd_warehouse 2 x 14.25); the drawing shows them, not dimensioned across",
        "centre recess 29.9 x 29.9 x 1.5": "depth 1.5 in both; 29.9 from bd_warehouse only",
        "how far the plate stands off the beam with mini wheels": "EST 0.4: wheel plane 10 below the beam face, half of the 8.8 wheel, 6 spacer. No drawing found. Measure",
        "wheel hardware": "Ooznest MS-003 set: 4 mini V wheels, 4 x M5 x 25 low profile, 2 x 5x10x6 spacers, 2 x 6 eccentric spacers, 4 nyloc nuts, 4 shims 5x8x1 (1 source)",
        "nut block hardware": "Ooznest TS-012 set: 2 x M5 x 20 low profile, 2 nyloc nuts, stand-off nut block (1 source)",
        "seller static ratings": "Cy 35.59 N, Cz 28.98 N, Mx 0.507 N.m, My 5.338 N.m, Mz 4.341 N.m (Ooznest; axes not defined on the page)",
    },
    sources=["ooz_m_drawing", "bdw_source", "ooz_m_page"],
)

# ---------------------------------------------------------------- "Large" / Double Wide, 155 x 77.5 x 6: only partly read
LARGE = dict(
    key="large", name="C-Beam Gantry Plate Double Wide (Ooznest: Large)", size_u=77.52, size_v=155.02, t=6.0,
    read_from_drawing=dict(columns_between=[10, 30, 40, 57.51, 77.51, 97.51, 137.51], rows_between=[20, 40, 60], recess_depth=1.5, thread="M5x0.8"),
    status={
        "size 155.02 x 77.52 x 6": "1 source (Ooznest drawing). Resellers list 155 x 77.5",
        "hole by hole positions": "NV: the drawing gives the spacings above but they were not all matched to holes. No second source. No template and no hanger variant made",
    },
    sources=["ooz_l_drawing"],
)

# ---------------------------------------------------------------- anti-backlash nut block for the 8 mm screw
NUT_BLOCK = dict(
    size=(34.0, 33.0, 12.0),          # across the screw, along the screw, thickness
    hole_spacing=20.0,                # two 5.1 holes, 20 apart across the screw
    hole_offset_along_screw=6.5,      # the two holes are 6.5 off the block centre along the screw
    standoff=6.0,                     # 6 spacer between block and plate in the bd_warehouse assembly
    screw_axis_behind_plate=12.0,     # 6 spacer + half of the 12 block
    status={
        "34 x 33 x 12, holes 20 apart": "2 sources agree (Spool3D listing, bd_warehouse model)",
        "holes 6.5 off centre along the screw; hex pocket for the nut on the far face": "1 source (bd_warehouse)",
        "6 spacers between block and plate, screw axis 12 behind the plate": "1 source (bd_warehouse assembly). NV on a part",
        "screw heads sit in the plate centre recess": "follows from the recess; head height above the plate face NV",
    },
    sources=["spool_nut", "bdw_source"],
)


def used_and_free(p, wheels=4):
    """holes taken by the wheels and the nut block, and what is left. wheels = 4 or 6."""
    wf = [h for h in p["wheel_fixed"] + p["wheel_ecc"] if wheels == 6 or abs(h[0]) > 1.0]
    nut = [h for h in p["nut"] if h[0] == max(q[0] for q in p["nut"])] if p["key"] == "xl" else list(p["nut"])
    free_clear = [h for h in p["clear"]] + [h for h in p["nut"] if h not in nut]
    free_wheel = [h for h in p["wheel_fixed"] + p["wheel_ecc"] if h not in wf]
    return dict(wheel=wf, nut=nut, free_tapped=list(p["tapped"]), free_clear=free_clear, free_wheel=free_wheel)


def open_from_behind(p, beam_half=40.0):
    """free through holes that are outside the 80 wide beam: a screw can be put in from the back of the plate there"""
    f = used_and_free(p)
    return [h for h in f["free_clear"] + f["free_wheel"] if abs(h[1]) > beam_half + 5.0]


if __name__ == "__main__":
    for p in (XL, STD):
        f = used_and_free(p)
        print(p["name"], {k: len(v) for k, v in f.items()}, "open from behind:", open_from_behind(p))
