// Light panels for the control enclosure: how every status light is installed.
//
// One square panel on the front wall holds every light (owner 2026-12-12, see light_panel below).
//
// Install stack, front to back (the same on both panels):
//   1. Panel plate, 3 mm, sits in the wall opening; the bezel frame (4 mm proud, overlapping the wall by
//      5 mm) is the visible frame. 4 x M3 screws from INSIDE through the wall into the bezel back, so no
//      screw shows and the panel comes off from inside with the roof lid up.
//   2. LED in a hole of led_d + 0.15 mm. The LED's rim (flange) seats against the back of the plate.
//   3. Retainer plate, 2 mm, clamps every rim; 2 lead holes per LED on 2.54 mm. Held by 4 x M2 into bosses
//      on the plate back. Swap an LED: undo 4 screws, lift the retainer, replace, refit. No glue.
//   4. Driver boards on standoffs on the plate back: EPICAC's driver (or Nano Every), and the temp-bar
//      PCA9685 at 0x43, ch 0-9, OE on Mega D5 with its pull-up on this board (hut-0 map, approved
//      2026-12-12); the lamp and LIVE TEST LEDs wire to the Mega via the status ribbon. Each LED's leads go to it
//      on short wires; the board carries one keyed IDC header.
//   5. Two keyed IDC ribbons into the enclosure: EPICAC 2 x 5; status 2 x 5, pins 1-10 = 5 V, SDA, GND,
//      SCL, GND, OE, lamp G, lamp R, lamp Y, LIVE TEST (was spare). Board notes: README.
//
// Local axes for every module here: x along the wall, z up, y INTO the wall. y = 0 is the wall's outside
// face; negative y is in front of the wall.
//
// Sizes still to confirm with the owner's LED (Amazon B073QMYKDM): diameter, rim diameter, rim thickness.
// Until then the drawing uses led_draw values (PLACEHOLDERS, labelled in params.scad).

include <params.scad>

function led_dd()   = led_d > 0 ? led_d : led_draw_d;          // diameter used for geometry
function led_hole() = led_dd() + led_hole_clear;
function led_rimd() = led_rim_d > 0 ? led_rim_d : led_draw_rim_d;
function led_rimh() = led_rim_h > 0 ? led_rim_h : led_draw_rim_h;

panel_t   = 3;      // plate (= wall thickness, so it sits flush in the opening)
bezel_h   = 4;      // bezel stands this far proud of the wall
bezel_lap = 5;      // bezel overlaps the wall on every side (screws go into this)
bezel_in  = 3;      // bezel frame width inside the opening
ret_t     = 2;      // retainer plate
engrave   = 0.6;    // label depth (panels print face down, so engraved text stays crisp)

// ---- one LED, as fitted (lens through the plate, rim on the back, leads behind) ---------------------
module led_fitted(x, z, col) {
    d = led_dd();
    translate([x, 0, z]) rotate([90, 0, 0]) {
        color(col) { translate([0, 0, -panel_t]) cylinder(d=d, h=panel_t + led_protrude - d / 2);
                     translate([0, 0, led_protrude - d / 2]) sphere(d=d, $fn=24); }
        color(col) translate([0, 0, -panel_t - led_rimh()]) cylinder(d=led_rimd(), h=led_rimh());
        color("silver") for (s = [-1, 1]) translate([s * 1.27, 0, -panel_t - led_rimh() - 8]) cylinder(d=0.5, h=8, $fn=6);
    }
}

// ---- generic panel plate with bezel, LED holes, screw pilots ----------------------------------------
// leds = [[x, z, colour], ...] in panel coordinates (0..pw, 0..ph).
// The bezel is printed as part of the plate (one part); it is drawn in its own colour because the
// frame colour is one of the things that tells the two panels apart (print it in a second filament
// with a colour change, or paint it).
module bezel(pw, ph) {
    fw = bezel_lap + bezel_in;     // frame bar width
    difference() {
        union() {   // four bars (built, not cut, so the preview renders cleanly)
            translate([-bezel_lap, -bezel_h, -bezel_lap]) cube([pw + 2 * bezel_lap, bezel_h, fw]);
            translate([-bezel_lap, -bezel_h, ph - bezel_in]) cube([pw + 2 * bezel_lap, bezel_h, fw]);
            translate([-bezel_lap, -bezel_h, -bezel_lap]) cube([fw, bezel_h, ph + 2 * bezel_lap]);
            translate([pw - bezel_in, -bezel_h, -bezel_lap]) cube([fw, bezel_h, ph + 2 * bezel_lap]);
        }
        for (p = panel_corners(pw, ph, -bezel_lap / 2)) translate([p[0], -bezel_h + 1.2, p[1]]) rotate([-90, 0, 0]) cylinder(d=m3_tap, h=bezel_h);
    }
}
module panel_plate(pw, ph, leds) {
    difference() {
        union() {
            cube([pw, panel_t, ph]);                                              // plate in the opening
            // retainer bosses (rim height) and driver standoffs on the back
            for (p = panel_corners(pw, ph, 8)) translate([p[0], panel_t, p[1]]) rotate([-90, 0, 0]) cylinder(d=5, h=led_rimh());
        }
        for (l = leds) translate([l[0], -bezel_h - 1, l[1]]) rotate([-90, 0, 0]) cylinder(d=led_hole(), h=bezel_h + panel_t + 2, $fn=24);
        // M3 pilots in the bezel back, reached from inside through the wall
        for (p = panel_corners(pw, ph, -bezel_lap / 2)) translate([p[0], -bezel_h + 1.2, p[1]]) rotate([-90, 0, 0]) cylinder(d=m3_tap, h=bezel_h);
        // M2 pilots for the retainer
        for (p = panel_corners(pw, ph, 8)) translate([p[0], panel_t - 2, p[1]]) rotate([-90, 0, 0]) cylinder(d=m2_tap, h=led_rimh() + 3);
    }
}
function panel_corners(pw, ph, inset) = [[inset, inset], [pw - inset, inset], [inset, ph - inset], [pw - inset, ph - inset]];

// Wall cut-out for a panel at (x0, z0): the opening plus the 4 screw clearance holes.
panel_clear = 0.3;  // gap round the plate in the wall opening (print tolerance)
module panel_cutout(pw, ph) {
    translate([-panel_clear, -1, -panel_clear]) cube([pw + 2 * panel_clear, wall + 2, ph + 2 * panel_clear]);
    for (p = panel_corners(pw, ph, -bezel_lap / 2)) translate([p[0], -1, p[1]]) rotate([-90, 0, 0]) cylinder(d=m3_clear, h=wall + 2);
}

module retainer(pw, ph, leds) {
    difference() {
        translate([4, panel_t + led_rimh(), 4]) cube([pw - 8, ret_t, ph - 8]);
        for (l = leds, s = [-1, 1]) translate([l[0] + s * 1.27, panel_t, l[1]]) rotate([-90, 0, 0]) cylinder(d=1.2, h=10, $fn=8);
        for (p = panel_corners(pw, ph, 8)) translate([p[0], panel_t, p[1]]) rotate([-90, 0, 0]) cylinder(d=2.4, h=10, $fn=12);
    }
}

// Driver board allowance behind a panel: lead_gap for the LED leads and wiring, then the board(s) and
// a translucent box for the full allowance depth (EPICAC's options run to two layers of boards).
// top = true packs it against the top of the panel (EPICAC: keeps it above the Mega stack behind it).
lead_gap = 10;
module driver_board(pw, ph, size, label, idc_pins, top=false, bottom=false) {
    sx = size[0]; sz = size[1]; th = size[2];
    y0 = panel_t + led_rimh() + ret_t + lead_gap;
    z0 = top ? ph - 6 - sz : (bottom ? 6 : (ph - sz) / 2);
    translate([(pw - sx) / 2, y0, z0]) {
        color([0.10, 0.35, 0.25]) cube([sx, 1.6, sz]);
        color([0.12, 0.12, 0.12]) translate([sx / 2 - idc_pins * 1.27 - 2, 1.6, sz - 12]) cube([idc_pins * 2.54 + 4, 9, 9]);
        color([0.10, 0.35, 0.25, 0.25]) cube([sx, th, sz]);
        color("white") translate([sx / 2, 1.7, sz / 2]) rotate([-90, 0, 0]) rotate([0, 0, 180]) mirror([1, 0, 0])
            linear_extrude(0.4) text(label, size=4, halign="center", valign="center");
    }
    color([0.6, 0.6, 0.6]) for (p = panel_corners(pw, ph, 12)) translate([p[0], panel_t, p[1]]) rotate([-90, 0, 0]) cylinder(d=4, h=y0 - panel_t);
}

// The paint that fills an engraved label (render only; the print is just the engraving).
module label_fill(x, z, txt, size, rot=0) {
    color([0.92, 0.90, 0.84]) translate([x, engrave - 0.1, z]) rotate([90, 0, 0]) rotate([0, 0, rot])
        linear_extrude(0.2) text(txt, size=size, halign="center", valign="center", font="Liberation Sans:style=Bold");
}
module engraved_text(x, z, txt, size, rot=0) {
    translate([x, engrave, z]) rotate([90, 0, 0]) rotate([0, 0, rot])
        linear_extrude(bezel_h + 2) text(txt, size=size, halign="center", valign="center", font="Liberation Sans:style=Bold");
}

// ---- the light panel: ONE square panel, every light the same size, printed dividers between groups ----
// Owner 2026-12-12 (via Mom): "EPICAC layout better the first iteration, the thermostat looking thing is not
// wanted. all lights are the same size and should occupy one square with 3D printed little divisions
// separating the power/temp/blue/and EPICAC/WOPR lights". So, as in the first iteration: the temperature bar
// is a plain vertical line up the left, the track-power lamp a short row across the top, the EPICAC grid in
// the middle and the blue beer-order row under it. Thin printed dividers (ribs) separate the groups. The
// planned LIVE TEST light (PR 135, owner to confirm) has its own small cell above the bar.
//
// Layout on the led_pitch grid (panel coordinates, x right, z up):
//   left column  : temp bar, 10 LEDs, LED 1 at the bottom (level with the blue row), LIVE TEST cell on top
//   top row      : track power G R Y in its own cell in the top-right corner (owner 2026-12-12, approving the panel)
//   middle       : EPICAC 8 x 8
//   bottom row   : blue beer-order row, in line with the grid columns
lp_m   = 7;                                  // margin, panel edge to the first LED centre
lp_gap = 5;                                  // extra space where a divider runs between two groups
lp_xb  = lp_m;                               // temp bar column
lp_xg  = lp_xb + led_pitch + lp_gap;         // first grid column
lp_zb  = lp_m;                               // blue row
lp_zg  = lp_zb + led_pitch + lp_gap;         // bottom grid row
lp_zl  = lp_zg + (epicac_rows - 1) * led_pitch + led_pitch + lp_gap;   // lamp row
lp_w0  = lp_xg + (epicac_cols - 1) * led_pitch + lp_m;
lp_h0  = lp_zl + lp_m;
lp_sq  = max(lp_w0, lp_h0);                  // square
lp_dx  = (lp_sq - lp_w0) / 2;  lp_dz = (lp_sq - lp_h0) / 2;   // centre the content in the square
wopr_pw = lp_sq;  wopr_ph = lp_sq;          // names the building file uses for the opening
lp_bar_pitch = (lp_zl - lp_zb - lp_gap - led_pitch) / (len(bar_colours) - 1) ;   // bar fills blue row to under the LIVE cell

function lp_leds() = concat(
    [for (i = [0 : len(bar_colours) - 1]) [lp_dx + lp_xb, lp_dz + lp_zb + i * lp_bar_pitch, bar_colours[i]]],
    [for (i = [0 : 2]) [lp_dx + lp_xg + (epicac_cols - 3 + i) * led_pitch, lp_dz + lp_zl, lamp_colours[i]]],   // top-right corner (owner)
    [[lp_dx + lp_xb, lp_dz + lp_zl, live_test_colour]],
    [for (c = [0 : epicac_cols - 1], r = [0 : epicac_rows - 1]) [lp_dx + lp_xg + c * led_pitch, lp_dz + lp_zg + r * led_pitch, [1.0, 0.72, 0.25]]],
    [for (c = [0 : epicac_blue - 1]) [lp_dx + lp_xg + c * (epicac_cols - 1) * led_pitch / max(1, epicac_blue - 1), lp_dz + lp_zb, [0.25, 0.45, 1.0]]]);

// Dividers: thin ribs standing 2 mm proud of the plate, printed with it.
rib_w = 1.2;  rib_h = 2;
module lp_ribs() {
    xd = lp_dx + lp_xb + led_pitch / 2 + lp_gap / 2;              // between the left column and the rest
    zd1 = lp_dz + lp_zb + led_pitch / 2 + lp_gap / 2;            // blue row | grid
    zd2 = lp_dz + lp_zl - led_pitch / 2 - lp_gap / 2;            // grid | lamp row (and bar | LIVE TEST)
    xl = lp_dx + lp_xg + (epicac_cols - 3) * led_pitch - led_pitch / 2 - 1;   // left edge of the lamp group (top-right cell)
    translate([xd - rib_w / 2, -rib_h, bezel_in]) cube([rib_w, rib_h, lp_sq - 2 * bezel_in]);
    translate([xd, -rib_h, zd1 - rib_w / 2]) cube([lp_sq - bezel_in - xd, rib_h, rib_w]);
    translate([bezel_in, -rib_h, zd2 - rib_w / 2]) cube([lp_sq - 2 * bezel_in, rib_h, rib_w]);
    translate([xl - rib_w / 2, -rib_h, zd2]) cube([rib_w, rib_h, lp_sq - bezel_in - zd2]);
}
module light_panel(show_leds=true) {
    leds = lp_leds();
    color([0.13, 0.14, 0.16]) panel_plate(lp_sq, lp_sq, leds);
    color(wopr_bezel_colour) bezel(lp_sq, lp_sq);
    color([0.42, 0.44, 0.48]) lp_ribs();
    if (show_leds) for (l = leds) led_fitted(l[0], l[1], l[2]);
}
// Behind: retainer, EPICAC's driver allowance packed at the top (clear of the Mega stack behind the front
// wall), the temp-bar PCA9685 (0x43) at the bottom (thin, so it clears the Mega in depth). Two keyed 2 x 5
// ribbons: EPICAC's, and the status one (5 V, SDA, GND, SCL, GND, OE, lamp G, R, Y, spare).
module light_panel_back(ex=0) {
    leds = lp_leds();
    translate([0, ex, 0]) color([0.85, 0.85, 0.80]) retainer(lp_sq, lp_sq, leds);
    translate([0, 2 * ex, 0]) driver_board(lp_sq, lp_sq, epicac_driver_allow, "EPICAC driver", 5, top=true);
    translate([0, 2 * ex, 0]) driver_board(lp_sq, lp_sq, status_driver_allow, "temp bar 0x43", 5, bottom=true);
}
