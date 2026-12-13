// KITT central control enclosure, dressed as the Columbia Brewery (1:87 massing).
// CONCEPT STAGE: for the owner's approval before any printable parts are released.
//
// Axes match the brewery plan: x = east, y = north (front / sign side at y = 0), z = up.
//
// Render a view from the command line, e.g.
//   openscad -D 'view="assembled"' -o out.png control_enclosure.scad
// views: assembled | lids_off | cutaway | power_open | power_plan | exploded | fan_tower | deck_plan | panels_front | panels_back
//
// Layout in one sentence: a power storey below a removable-tile deck (supplies and power bar, hidden
// behind a removable west panel), an electronics storey above (boards on bolt-anywhere sleds,
// reached by lifting two roof lids), a fixed rear roof strip carrying the three-fan cooling tower,
// and cable downspouts on the outside walls.

include <params.scad>
use <../common/fan_tower.scad>
include <light_panels.scad>

view = "assembled";
explode = 0;              // exploded spacing (mm) for view = "exploded"
$fn = 32;

// colours
C_WALL  = [0.78, 0.76, 0.72];   // corrugated grey-beige cladding
C_TRIM  = [0.35, 0.36, 0.38];
C_ROOF  = [0.55, 0.57, 0.60];
C_LID   = [0.42, 0.58, 0.78];   // removable parts in blue, so they read as "lifts off"
C_DECK  = [0.90, 0.88, 0.82];
C_PANEL = [0.42, 0.58, 0.78];
C_SPOUT = [0.30, 0.31, 0.33];

fan   = fan_size;
fthk  = fan_thick;
fpit  = fan_hole_pitch_placeholder;
fhole = fan_hole_d_placeholder;

// Fan tower position on the rear strip (centre of the module)
ft_x = 112;
ft_y = D - rear_strip_d / 2;

// ---------------------------------------------------------------------------------------------
// small helpers
module box(p0, p1) { translate(p0) cube([p1[0] - p0[0], p1[1] - p0[1], p1[2] - p0[2]]); }

// Louvred vent cut through a wall lying in the XZ plane (front/rear) at height z, width w, height h.
module vent_xz(x, z, w, h, depth=20) {
    translate([x, -depth / 2, z]) cube([w, depth, h]);
}
module vent_yz(y, z, w, h, depth=20) {
    translate([-depth / 2, y, z]) cube([depth, w, h]);
}
// Louvre slats left inside a vent opening (front/rear walls).
module slats_xz(x, z, w, h, y0) {
    for (zz = [z + 2 : 4 : z + h - 2]) translate([x, y0, zz]) rotate([-35, 0, 0]) cube([w, wall, 1.2]);
}
module slats_yz(y, z, w, h, x0) {
    for (zz = [z + 2 : 4 : z + h - 2]) translate([x0, y, zz]) rotate([0, 35, 0]) cube([wall, w, 1.2]);
}

// Corrugation relief: vertical grooves 0.6 mm deep every 3.5 mm (about 30 cm full size).
module corrugate_xz(x0, x1, z0, z1, yface, inward) {
    for (x = [x0 + 2 : 3.5 : x1 - 2]) translate([x, yface - (inward > 0 ? 0 : 0.6), z0]) cube([1.2, 0.6, z1 - z0]);
}
module corrugate_yz(y0, y1, z0, z1, xface, inward) {
    for (y = [y0 + 2 : 3.5 : y1 - 2]) translate([xface - (inward > 0 ? 0 : 0.6), y, z0]) cube([0.6, 1.2, z1 - z0]);
}

// ---------------------------------------------------------------------------------------------
// Main block walls (everything except the removable west power panel)
module main_walls() {
    color(C_WALL) difference() {
        union() {
            box([0, 0, 0], [W, wall, H]);                 // front
            box([0, D - wall, 0], [W, D, H]);             // rear
            box([0, 0, deck_z], [wall, D, H]);            // west, upper band only (lower = panel)
            box([W - wall, 0, 0], [W, D, H]);             // east
            // west wall lower frame: corner posts the panel sits between
            box([0, 0, 0], [wall, post, deck_z]);
            box([0, D - post, 0], [wall, D, deck_z]);
            // deck ledge all round (deck tiles rest on it)
            box([wall, wall, deck_z - 4], [W - wall, wall + 6, deck_z]);
            box([wall, D - wall - 6, deck_z - 4], [W - wall, D - wall, deck_z]);
            box([wall, wall, deck_z - 4], [wall + 6, D - wall, deck_z]);
            box([W - wall - 6, wall, deck_z - 4], [W - wall, D - wall, deck_z]);
        }
        // FRONT: status face opening (tower part of the front wall, from the face bottom to the eave)
        translate([FX0, 0, face_z0]) panel_cutout(FW, FH);
        // FRONT: EPICAC panel opening, west half, its own bezel well apart from the status face
        translate([wopr_x0, 0, WZ0]) panel_cutout(wopr_pw, wopr_ph);
        // FRONT: intake louvres just above the deck, skipping the EPICAC panel
        for (x = [18 : 26 : W - TW - 30]) if (x + 18 < wopr_x0 - bezel_lap - 2 || x > wopr_x0 + wopr_pw + bezel_lap + 2) vent_xz(x, deck_top + 10, 18, 16);
        // FRONT: the plan's high vents (1.5 x 1.2 m at 13 m), only where the EPICAC panel isn't
        for (xm = [4, 10, 16]) if (xm * S > wopr_x0 + wopr_pw + bezel_lap + 2) vent_xz(xm * S, 13 * S, 1.5 * S, 1.2 * S);
        // FRONT: sign band relief, moved east of the EPICAC panel (between it and the tower)
        translate([wopr_x0 + wopr_pw + bezel_lap + 14, -0.1, 16 * S]) cube([W - TW - 10 - (wopr_x0 + wopr_pw + bezel_lap + 14), 0.8, 2.5 * S]);
        corrugate_xz(0, W, 0, 16 * S - 2, 0, 1);
        // WEST upper: intake louvres above the deck (clear of the controller fan)
        for (y = [30 : 26 : D - 30]) if (abs(y + 9 - pc_fan_ctrl_y) > pc_fan / 2 + 12 && abs(y + 9 - D / 2) > post / 2 + 11) {
            vent_yz(y, deck_top + 10, 18, 16);
            vent_yz(y, deck_top + 34, 18, 16);   // second row: makes up the intake the EPICAC panel took
        }
        // WEST upper: controller fan opening (PC fan, intake, behind a printed grille and filter frame)
        translate([0, pc_fan_ctrl_y, CTRL_FAN_Z]) rotate([0, 0, -90]) pc_fan_cutout();
        corrugate_yz(0, D, deck_z, H, 0, 1);
        // REAR: cable scuppers (slots under the eave that feed the downspouts)
        for (x = spout_x_rear) let(si = spout_inside(x == spout_hut_x ? spout_hut_size : spout_rear_size)) translate([x - si[0] / 2, D - wall - 1, H - 30]) cube([si[0], wall + 2, 18]);
        // REAR: power fan opening (PC fan, exhaust out of the power storey)
        translate([pc_fan_power_x, D, POWER_FAN_Z]) rotate([0, 0, 180]) pc_fan_cutout();
        // REAR: power cord exit at floor level, west end
        translate([20, D - wall - 1, floor_t]) cube([24, wall + 2, 14]);
        corrugate_xz(0, W, 0, H, D, -1);
        // EAST: scupper for the east downspout (DCC trunks from the CSB1)
        for (y = spout_y_east) translate([W - wall - 1, y - spout_inside(spout_east_size)[0] / 2, H - 30]) cube([wall + 2, spout_inside(spout_east_size)[0], 18]);
        // EAST: opening from the power room into the annex (lower band)
        translate([W - wall - 1, AY0 + 10, floor_t]) cube([wall + 2, AD - 20, power_room_h_allow - 6]);
        // EAST: louvres in the exposed lower band (power room, passive)
        for (y = [80 : 24 : AY0 - 26]) vent_yz(y, floor_t + 20, 16, 40);
        corrugate_yz(0, AY0, 0, H, W, -1);
        // deck seam groove (shows where the storeys split)
        translate([-1, -1, deck_z]) difference() { cube([W + 2, D + 2, 0.8]); translate([1.6, 1.6, -1]) cube([W - 1.2, D - 1.2, 3]); }
    }
    // pilasters at the panel joints (they are the joint posts: cosmetic outside, structural inside)
    color(C_TRIM) {
        for (x = [0, W / 2 - post / 2, W - post]) { box([x, -1.2, 0], [x + post, 0, H]); box([x, D, 0], [x + post, D + 1.2, H]); }
        for (y = [0, D / 2 - post / 2, D - post]) { box([-1.2, y, 0], [0, y + post, H]); box([W, y, 0], [W + 1.2, y + post, AY0 > y ? H : H]); }
        // eave trim
        box([-1.5, -1.5, H - 4], [FX0 - bezel_lap, 0, H]);     // front eave trim stops at the status face bezel
        box([FX0 + FW + bezel_lap, -1.5, H - 4], [W + 1.5, 0, H]);
        box([-1.5, D, H - 4], [W + 1.5, D + 1.5, H]);
        box([-1.5, -1.5, H - 4], [0, D + 1.5, H]);
    }
}

// Removable west power panel: lower band of the west wall, held by a bottom lip and two M3
// thumbscrews into the deck ledge. Louvred for the supplies. Blue = removable.
module power_panel() {
    color(C_PANEL) difference() {
        box([0, post, floor_t], [wall, D - post, deck_z - 0.4]);
        for (y = [post + 16 : 22 : D - post - 30]) vent_yz(y, floor_t + 18, 14, 50);
        // thumbscrew holes near the top
        for (y = [post + 20, D - post - 20]) translate([-1, y, deck_z - 10]) rotate([0, 90, 0]) cylinder(d=m3_clear, h=wall + 2);
    }
    // finger pull
    color(C_TRIM) translate([-4, D / 2 - 15, deck_z - 22]) cube([4, 30, 6]);
}

// ---------------------------------------------------------------------------------------------
// Tower (front-east), rises from the roof to 25 m. Hollow, open to the electronics storey below
// the roof, so the back of the status face is reached from inside with the east lid off. The cap lifts off.
FX0 = W - TW + face_mx;  FW = TW - face_mx - post - 1 - 2 * bezel_lap;  FH = face_z1 - face_z0;   // bezel clears the corner pilaster
WZ0 = deck_top + 2;      // EPICAC panel bottom (its bezel clears the deck seam and the eave trim)
module tower() {
    color(C_WALL) difference() {
        box([W - TW, 0, H], [W, TD, TH - lid_t]);
        box([W - TW + wall, wall, H - 1], [W - wall, TD - wall, TH]);
        translate([FX0, 0, face_z0]) panel_cutout(FW, FH);                    // status face opening
    }
    color(C_TRIM) box([W - TW - 1.5, -1.5, TH - lid_t - 4], [W + 1.5, TD + 1.5, TH - lid_t]);
    translate([FX0, 0, face_z0]) status_panel(FW, FH);
}
module tower_cap() {
    color(C_LID) box([W - TW - 1, -1, TH - lid_t], [W + 1, TD + 1, TH]);
    color(C_LID) box([W - TW + wall + 0.4, wall + 0.4, TH - lid_t - lid_lip], [W - wall - 0.4, wall + 0.6 + 2, TH - lid_t]);
}
// Panel backs (retainer + driver board), shown in the assembled building
module panel_backs(ex=0) {
    translate([FX0, 0, face_z0]) status_back(FW, FH, ex);
    translate([wopr_x0, 0, WZ0]) wopr_back(ex);
}

// ---------------------------------------------------------------------------------------------
// Two PC case fans, vertical (owner 2026-12-12). Local axes for these modules: x along the wall, y INTO
// the building from the wall's outside face, z up; centred on the fan axis.
POWER_FAN_Z = floor_t + power_room_h_allow / 2;      // 52: centred in the power storey
CTRL_FAN_Z  = deck_top + 66;                         // 170: upper part of the controller storey
module pc_fan_cutout() {
    translate([0, -1, 0]) rotate([-90, 0, 0]) cylinder(d=pc_fan - 4, h=wall + 2, $fn=48);
    for (sx = [-1, 1], sz = [-1, 1]) translate([sx * pc_fan_hole_pitch / 2, -1, sz * pc_fan_hole_pitch / 2])
        rotate([-90, 0, 0]) cylinder(d=m3_clear, h=wall + 2, $fn=12);
}
// Outside: a printed louvred grille (brewery vent look, finger-safe). Intake fans get a filter frame
// behind the grille (printed frame; filter media is the owner's choice, or a fine printed mesh).
module pc_fan_grille(filter=false) {
    color(C_TRIM) translate([0, -3, 0]) difference() {
        translate([-pc_fan / 2 - 4, 0, -pc_fan / 2 - 4]) cube([pc_fan + 8, 3, pc_fan + 8]);
        for (z = [-pc_fan / 2 + 6 : 7 : pc_fan / 2 - 6]) translate([-pc_fan / 2 + 4, -1, z]) cube([pc_fan - 8, 5, 3.5]);
    }
    color(C_TRIM) for (z = [-pc_fan / 2 + 6 : 7 : pc_fan / 2 - 6]) translate([-pc_fan / 2 + 4, -3, z + 3.5]) rotate([-35, 0, 0]) cube([pc_fan - 8, 4, 1]);
    if (filter) color([0.85, 0.85, 0.80, 0.9]) translate([-pc_fan / 2, wall, -pc_fan / 2]) cube([pc_fan, 3, pc_fan]);
}
// Inside: the fan itself (stand-in) on 4 x M3 x 35 screws through grille, wall, (filter frame) and fan.
module pc_fan_dummy(filter=false) {
    y0 = wall + (filter ? 3 : 0);
    color([0.12, 0.12, 0.13]) translate([0, y0, 0]) difference() {
        translate([-pc_fan / 2, 0, -pc_fan / 2]) cube([pc_fan, pc_fan_t, pc_fan]);
        translate([0, -1, 0]) rotate([-90, 0, 0]) cylinder(d=pc_fan - 4, h=pc_fan_t + 2, $fn=48);
    }
    color([0.25, 0.25, 0.27]) translate([0, y0, 0]) rotate([-90, 0, 0]) cylinder(d=pc_fan * 0.4, h=pc_fan_t, $fn=32);
    color([0.25, 0.25, 0.27]) for (a = [0 : 51 : 359]) translate([0, y0 + pc_fan_t / 2, 0]) rotate([0, a, 0]) translate([pc_fan * 0.2, -1, -4]) rotate([20, 0, 0]) cube([pc_fan * 0.27, 2, 8]);
}
module pc_fans() {
    // power storey: exhaust out of the rear wall (blows outward)
    translate([pc_fan_power_x, D, POWER_FAN_Z]) rotate([0, 0, 180]) { pc_fan_grille(false); pc_fan_dummy(false); }
    // controller storey: filtered intake through the west wall (blows inward)
    translate([0, pc_fan_ctrl_y, CTRL_FAN_Z]) rotate([0, 0, -90]) { pc_fan_grille(true); pc_fan_dummy(true); }
}

// ---------------------------------------------------------------------------------------------
// Annex (rear-east): extension of the power room. Its east wall (with the roll-up door) also lifts
// out, a second way into the supplies.
module annex() {
    color(C_WALL) difference() {
        box([W, AY0, 0], [W + AW, D, AH]);
        box([W - 1, AY0 + wall, floor_t], [W + AW - wall, D - wall, AH - lid_t]);
        // entrance door on the annex front (plan: 2 x 2.4 m, 2 m from the main block)
        translate([W + 2 * S, AY0 - 1, 0]) cube([2 * S, wall + 2, 2.4 * S]);
        corrugate_xz(W, W + AW, 0, AH, AY0, 1);
    }
    // the removable east panel with the roll-up door relief
    color(C_PANEL) difference() {
        box([W + AW - wall, AY0 + wall, floor_t], [W + AW, D - wall, AH - lid_t]);
        for (z = [floor_t + 4 : 4 : 4 * S]) translate([W + AW - 0.6, AY0 + 4 * S, z]) cube([1, 4 * S, 0.8]);
    }
    // canopy over the entrance and the annex roof
    color(C_TRIM) box([W + 1 * S, AY0 - 6, 3.0 * S], [W + 5 * S, AY0, 3.3 * S]);
    color(C_ROOF) box([W - 1, AY0 - 1.5, AH - lid_t], [W + AW + 1.5, D + 1.5, AH]);
}

// ---------------------------------------------------------------------------------------------
// Roof: two lift-off lids (west and east, each fits the bed) over the front 2/3, and a fixed rear
// strip with the cooling tower. Lids are held by gravity on a deep locating lip, no tools.
module lid_west() {
    color(C_LID) difference() {
        union() {
            box([-1.5, -1.5, H], [W / 2, D - rear_strip_d, H + lid_t]);
            // locating lip (drops inside the walls)
            box([wall + 0.4, wall + 0.4, H - lid_lip], [wall + 2.8, D - rear_strip_d - 2, H]);
            box([wall + 0.4, wall + 0.4, H - lid_lip], [W / 2 - 2, wall + 2.8, H]);
            // standing seams
            for (x = [20 : 25 : W / 2 - 10]) box([x, 0, H + lid_t], [x + 1.4, D - rear_strip_d - 4, H + lid_t + 1.2]);
        }
        // finger notch at the front edge
        translate([W / 4 - 15, -3, H - 1]) cube([30, 8, lid_t + 4]);
    }
}
module lid_east() {
    color(C_LID) difference() {
        union() {
            box([W / 2, -1.5, H], [W + 1.5, D - rear_strip_d, H + lid_t]);
            box([W / 2 + 2, wall + 0.4, H - lid_lip], [W - TW - 2, wall + 2.8, H]);
            box([W - wall - 2.8, TD + 2, H - lid_lip], [W - wall - 0.4, D - rear_strip_d - 2, H]);
            for (x = [W / 2 + 15 : 25 : W - 10]) box([x, x > W - TW ? TD + 2 : 0, H + lid_t], [x + 1.4, D - rear_strip_d - 4, H + lid_t + 1.2]);
        }
        // tower notch
        box([W - TW, -5, H - lid_lip - 1], [W + 5, TD, H + lid_t + 5]);
        translate([W / 2 + (W / 2 - TW) / 2 - 15, -3, H - 1]) cube([30, 8, lid_t + 4]);
    }
}
module rear_strip() {
    color(C_ROOF) difference() {
        box([-1.5, D - rear_strip_d, H], [W + 1.5, D + 1.5, H + lid_t]);
        translate([ft_x, ft_y, H - 1]) linear_extrude(lid_t + 2) { fan_tower_seat_cutout(fan); fan_tower_seat_holes(fan); }
    }
    translate([ft_x, ft_y, H + lid_t]) fan_tower(fan, fthk, fpit, fhole);
}

// ---------------------------------------------------------------------------------------------
// Cable downspouts: U-channel with a snap-on cover, hopper head at the scupper. They carry all
// low-voltage wiring (track bus, sensors, servos, fan, lights) down the outside to the table.
// One group per downspout (Test Table Wiring, PR 106): east = DCC trunks, rear 40 = B1 feed via
// its BD20, rear 230 = logic (Mega), rear 360 = servo (PCA9685). Mains stays at the rear-west corner.
// [outside width along the wall, outside depth off the wall]; walls 1.6, snap cover 1.2.
spout_x_rear = [40, 230, 360];
spout_y_east = [62];          // east wall, front section (the west wall is the power panel: keep it clear)
spout_rear_size = [16, 12];   // inside 12.8 x 9.2 = 118 mm2
// Rear 360 is RESERVED for the hut links (owner 2026-12-12: six block huts "soon"; today one Mega).
// Test Table Wiring PR 106: one Cat5e leaving (chain Pi > H1 > H3 > H4 > H2 > H6 > H5, ends at H5) plus six
// 20 AWG 12 V home-run pairs from the annex supply: about 24 + 31 = 55 mm2 in 229 mm2 inside, 24 % fill.
// (Conductor sizes are as-bought figures, not measured.)
spout_hut_x    = 360;
spout_hut_size = [22, 15];
spout_east_size = [22, 15];   // DCC: 9 x 16 AWG (about 2.3 mm OD each, as bought) = 37 mm2 in 229 mm2 inside, 16 % fill
spout_t = 1.6;  spout_cover = 1.2;
function spout_inside(sz) = [sz[0] - 2 * spout_t, sz[1] - spout_t - spout_cover];
// Downspout in local axes: u along the wall, v away from the wall (v = 0 at the wall face), z up.
module downspout(sz) {
    w = sz[0]; d = sz[1];
    color(C_SPOUT) {
        difference() {   // U-channel, open face against the wall... closed by the wall; cover on the outside
            translate([-w / 2, 0, 0]) cube([w, d, H - 34]);
            translate([-w / 2 + spout_t, -1, -1]) cube([w - 2 * spout_t, d - spout_cover + 1, H - 34 + 2]);
        }
        difference() {   // hopper head at the scupper
            translate([-w / 2 - 3, 0, H - 34]) cube([w + 6, d + 3, 24]);
            translate([-w / 2 + spout_t, -1, H - 34 - 1]) cube([w - 2 * spout_t, d - spout_cover + 1, 24]);
        }
        for (z = [6, H / 2]) difference() {   // straps
            translate([-w / 2 - 1, 0, z]) cube([w + 2, d + 1, 6]);
            translate([-w / 2 + spout_t, -1, z - 1]) cube([w - 2 * spout_t, d - spout_cover + 1, 8]);
        }
    }
}
module downspout_rear(x) { translate([x, D + 1.2, 0]) downspout(x == spout_hut_x ? spout_hut_size : spout_rear_size); }
module downspout_east(y) { translate([W + 1.2, y, 0]) rotate([0, 0, -90]) mirror([1, 0, 0]) downspout(spout_east_size); }

// ---------------------------------------------------------------------------------------------
// Inside: base, deck tiles, power storey contents, electronics on sleds
module base() {
    // base follows the footprint: main block plus annex
    color(C_TRIM) { box([-2, -2, -3], [W + 2, D + 2, 0]); box([W, AY0 - 2, -3], [W + AW + 2, D + 2, 0]); }
    color(C_DECK) { box([wall, wall, 0], [W - wall, D - wall, floor_t]); box([W - wall, AY0 + wall, 0], [W + AW - wall, D - wall, floor_t]); }
}
module deck() {
    color(C_DECK) difference() {
        box([wall + 0.4, wall + 0.4, deck_z], [W - wall - 0.4, D - wall - 0.4, deck_top]);
        // tile seams (2 x 2 tiles, each fits the bed)
        translate([W / 2 - 0.3, 0, deck_z - 1]) cube([0.6, D, deck_t + 2]);
        translate([0, D / 2 - 0.3, deck_z - 1]) cube([W, 0.6, deck_t + 2]);
        // rear cable slot: DC cords from the supplies come up here. Closed round the cords by a printed
        // grommet strip, so supply air stays in the power storey (it leaves by the rear 80 mm fan)
        translate([40, D - wall - 18, deck_z - 1]) cube([W - 80, 12, deck_t + 2]);
        // Arduino power slot along the west wall: each Mega's DC cord comes up right at its barrel jack
        // (the jack and USB-B are on the Mega's west edge in this layout)
        translate([wall + 2, 20, deck_z - 1]) cube([9, 150, deck_t + 2]);
        // sled grid holes
        for (x = [wall + 10 : sled_grid : W - 15], y = [wall + 10 : sled_grid : D - 30])
            translate([x, y, deck_z - 1]) cylinder(d=m3_clear, h=deck_t + 2, $fn=8);
    }
}
module labelled(p, size, col, txt, h) {
    translate(p) {
        color(col) cube([size[0], size[1], h]);
        color("white") translate([size[0] / 2, size[1] / 2, h]) linear_extrude(0.4)
            text(txt, size=min(7, size[1] / 4), halign="center", valign="center");
    }
}
// Front-row boards start at x = 36 so the controller fan (west wall, 31 mm deep inside) clears them.
// Board on its sled (sled = printed plate with standoffs at the board's own holes, bolted to the
// deck grid with 2 x M3). Positions are a first layout for the owner to react to.
module electronics() {
    z = deck_top;
    // sleds
    for (b = board_layout) color([0.25, 0.25, 0.27]) translate([b[1][0] - 4, b[1][1] - 4, z]) cube([b[2][0] + 8, b[2][1] + 8, 2.4]);
    for (b = board_layout) labelled([b[1][0], b[1][1], z + 2.4], b[2], b[3], b[0], b[4]);
}
// [label, [x, y] lower-left, [l, w], colour, height]. Three rows: front (Mega, servo board, DCC input),
// middle (future Megas), rear under the fixed roof and fans (Pi, hubs, RS-485); CSB1 east; tower corner kept.
board_layout = [
    ["Pi 5",        [ 24, 200], [pi_l, pi_w],     [0.10, 0.45, 0.25], 18],
    ["USB hub 1",   [120, 225], [usb_hub_allow[0], usb_hub_allow[1]], [0.20, 0.20, 0.22], usb_hub_allow[2]],
    ["USB hub 2",   [120, 180], [usb_hub_allow[0], usb_hub_allow[1]], [0.20, 0.20, 0.22], usb_hub_allow[2]],
    ["Mega (lights)", [ 36,  44], [mega_l, mega_w], [0.05, 0.40, 0.60], 30],
    ["Mega 2 (future)", [ 36, 112], [mega_l, mega_w], [0.55, 0.62, 0.70], 6],
    ["Mega 3 (future)", [150, 112], [mega_l, mega_w], [0.55, 0.62, 0.70], 6],
    ["PCA9685 servo", [150,  44], [pca9685_allow[0], pca9685_allow[1]], [0.15, 0.30, 0.55], pca9685_allow[2]],
    ["DCC opto",    [225,  44], [dcc_opto_allow[0], dcc_opto_allow[1]], [0.35, 0.25, 0.50], dcc_opto_allow[2]],
    ["EX-CSB1 + shield", [262, 150], [csb1_l, csb1_w], [0.60, 0.15, 0.15], 30],
    // Owner 2026-12-12: the enclosure KEEPS a Mega on USB for its own lights (EPICAC, temp bar, lamp), today
    // and after the six huts. So the front-row Mega stays for good; the tower corner is a spare bay again.
    ["spare bay",   [292, 14], [70, 45], [0.80, 0.55, 0.55], 4],
    ["RS-485 (next)", [242, 225], [45, 25], [0.55, 0.45, 0.70], 12],
];
// Owner go-ahead 2026-12-12: every Arduino has its own supply, on the same power bar as the CSB1; USB is data
// only after the swap. LED driver boards and servos share their own 5 V supply. Lights and fans never draw
// through an Arduino's regulator. Grounds common. Supply sizes are ALLOWANCES until the owner confirms models.
// Row 1 stands in the power bar along the rear wall; row 2 sits on the floor in front of it (bricks on
// cords, or a second bar if the owner's bar has too few outlets: question for the owner).
// "fans 12V": the 3 cooling-tower fans need 12 V; which supply feeds them is for Pin Map to settle.
psu_row1 = ["Pi 5 V", "CSB1 12V", "LED+servo 5V", "hubs"];
psu_row2 = ["Mega 1", "Mega 2*", "Mega 3*", "fans 12V"];   // * = future boards, space kept
module power_storey() {
    z = floor_t;
    // NEXT: the 12 V supply for the hut links (P-12V, Test Table Wiring), in the annex
    labelled([W + 6, AY0 + 20, z], [psu_brick_allow[0], psu_brick_allow[1]], [0.55, 0.45, 0.70], "huts 12V", psu_brick_allow[2]);
    y_bar = D - wall - 8 - power_bar_allow[1];
    labelled([24, y_bar, z], [power_bar_allow[0], power_bar_allow[1]], [0.85, 0.85, 0.80], "power bar", power_bar_allow[2]);
    for (i = [0 : len(psu_row1) - 1]) labelled([30 + i * 82, y_bar - 4 - psu_brick_allow[1], z],
        [psu_brick_allow[0], psu_brick_allow[1]], [0.18, 0.18, 0.18], psu_row1[i], psu_brick_allow[2]);
    for (i = [0 : len(psu_row2) - 1]) labelled([30 + i * 82, y_bar - 12 - 2 * psu_brick_allow[1], z],
        [psu_brick_allow[0], psu_brick_allow[1]], i == 3 ? [0.20, 0.25, 0.45] : [0.10, 0.30, 0.45], psu_row2[i], psu_brick_allow[2]);
}

// ---------------------------------------------------------------------------------------------
// views
module everything(lids=true, panel=true, ex=0, cut=false) {
    base();
    if (cut) difference() {
        main_walls();
        // cutaway: remove the front wall above the deck so the boards show (render only)
        box([-20, -20, deck_z + 1], [W - TW, wall + 0.5, H + 20]);
    } else main_walls();
    if (panel) translate([-ex, 0, 0]) power_panel();
    annex();
    translate([0, 0, ex * 0.5]) deck();
    translate([0, 0, ex * 0.5]) electronics();
    power_storey();
    translate([0, 0, ex * 1.6]) tower();
    if (lids) {
        translate([0, 0, ex * 2.4]) tower_cap();
        translate([-ex * 0.3, -ex * 0.3, ex * 2.0]) lid_west();
        translate([ex * 0.3, -ex * 0.3, ex * 2.0]) lid_east();
        translate([0, ex * 0.2, ex * 1.4]) rear_strip();
    } else {
        translate([0, 0, 0]) rear_strip();
    }
    for (x = spout_x_rear) downspout_rear(x);
    for (y = spout_y_east) downspout_east(y);
    translate([wopr_x0, 0, WZ0]) wopr_panel();
    panel_backs();
    pc_fans();
}

if (view == "assembled")  everything();
if (view == "lids_off")   everything(lids=false);
if (view == "cutaway")    everything(lids=false, cut=true);
if (view == "power_open") everything(panel=false);
if (view == "exploded")   everything(ex = explode > 0 ? explode : 90);
if (view == "fan_tower")  fan_tower(fan, fthk, fpit, fhole);
if (view == "deck_plan")  { deck(); electronics(); }
// Power storey seen from above with the deck lifted out (walls cut at the deck line).
if (view == "power_plan") {
    base();
    intersection() { union() { main_walls(); annex(); power_panel(); } box([-30, -30, -5], [W + AW + 30, D + 30, deck_z - 1]); }
    power_storey();
}

// Light panels close up: EPICAC panel and status face side by side, front and exploded back.
if (view == "panels_front") { wopr_panel(); translate([wopr_pw + 30, 0, 0]) status_panel(FW, FH); }
if (view == "panels_back")  { wopr_panel(); wopr_back(18); translate([wopr_pw + 30, 0, 0]) { status_panel(FW, FH); status_back(FW, FH, 18); } }
