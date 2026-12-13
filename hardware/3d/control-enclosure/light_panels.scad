// Light panels for the control enclosure: how every status light is installed.
//
// Owner 2026-12-12 (via Mom): EPICAC's "WOPR" lights must be clearly separate from the temperature lights
// and the track-power lamp. All of them use the SAME type of LED, so position, framing and labels do the
// distinguishing. So there are two panels on two different walls:
//   - EPICAC panel ("WOPR"): its own bezel on the front wall, west half. 8 x 8 activity grid, each LED in
//     its own square window, the blue beer-order row under a divider, engraved EPICAC label.
//   - Status face: the tower front. Two framed cells: TRACK POWER (3 lamps with visors) on top and
//     PI TEMP (10-LED thermometer with a bulb outline and colour ticks) below.
//
// Install stack, front to back (the same on both panels):
//   1. Panel plate, 3 mm, sits in the wall opening; the bezel frame (4 mm proud, overlapping the wall by
//      5 mm) is the visible frame. 4 x M3 screws from INSIDE through the wall into the bezel back, so no
//      screw shows and the panel comes off from inside with the roof lid up.
//   2. LED in a hole of led_d + 0.15 mm. The LED's rim (flange) seats against the back of the plate.
//   3. Retainer plate, 2 mm, clamps every rim; 2 lead holes per LED on 2.54 mm. Held by 4 x M2 into bosses
//      on the plate back. Swap an LED: undo 4 screws, lift the retainer, replace, refit. No glue.
//   4. Driver board on 4 standoffs on the plate back (EPICAC: its driver or Nano Every; status face: the
//      temp-bar board: a PCA9685 at 0x43, channels 0-9, OE on Mega D5 with its pull-up on this board (hut-0
//      pin map, approved 2026-12-12); the lamp LEDs stay on Mega D31-D33). Each LED's leads go to it
//      on short wires; the board carries one keyed IDC header.
//   5. One keyed IDC ribbon per panel into the enclosure: EPICAC 2 x 5; status 2 x 5, pins 1-10 = 5 V, SDA, GND,
//      SCL, GND, OE, lamp G, lamp R, lamp Y, spare (SDA and SCL each beside a GND). Board notes: README.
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
module driver_board(pw, ph, size, label, idc_pins, top=false) {
    sx = size[0]; sz = size[1]; th = size[2];
    y0 = panel_t + led_rimh() + ret_t + lead_gap;
    z0 = top ? ph - 6 - sz : (ph - sz) / 2;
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

// ---- EPICAC "WOPR" panel ---------------------------------------------------------------------------
wopr_m   = 12;
wopr_lab = 24;                                  // extra left margin for the row-label strip
wopr_pw  = (epicac_cols - 1) * led_pitch + 2 * wopr_m + wopr_lab;
wopr_zb  = 9;                                   // blue row
wopr_zg  = wopr_zb + 2 * led_pitch;             // bottom grid row: one empty row (gap) above the blue row (EPICAC 7.4)
wopr_ph  = wopr_zg + (epicac_rows - 1) * led_pitch + 16;   // 115 with 8 rows: fits under the eave
function wopr_leds() = concat(
    [for (c = [0 : epicac_cols - 1], r = [0 : epicac_rows - 1]) [wopr_lab + wopr_m + c * led_pitch, wopr_zg + r * led_pitch, [1.0, 0.72, 0.25]]],
    // blue beer-order row, in line with the grid's columns (EPICAC 7.4)
    [for (c = [0 : epicac_blue - 1]) [wopr_lab + wopr_m + c * (epicac_cols - 1) * led_pitch / max(1, epicac_blue - 1), wopr_zb, [0.25, 0.45, 1.0]]]);
// Rows top to bottom (EPICAC docs/epicac.md 7.4): csb1, mega, maestro, fridge, lift, elevator, spare, spare.

module wopr_panel(show_leds=true) {
    leds = wopr_leds();
    color([0.13, 0.14, 0.16]) difference() {
        panel_plate(wopr_pw, wopr_ph, leds);
        engraved_text(wopr_lab + (wopr_pw - wopr_lab) / 2, wopr_ph - 7, wopr_label, 6);
    }
    color(wopr_bezel_colour) bezel(wopr_pw, wopr_ph);
    label_fill(wopr_lab + (wopr_pw - wopr_lab) / 2, wopr_ph - 7, wopr_label, 6);
    wopr_label_strip();
    // WOPR look: each grid LED sits in its own square window frame; a divider over the blue row
    color([0.30, 0.31, 0.34]) {
        for (l = leds) if (l[1] >= wopr_zg) translate([l[0] - led_pitch / 2 + 0.6, -1.2, l[1] - led_pitch / 2 + 0.6])
            difference() { cube([led_pitch - 1.2, 1.2, led_pitch - 1.2]); translate([1, -1, 1]) cube([led_pitch - 3.2, 3.2, led_pitch - 3.2]); }
        translate([bezel_in, -1.6, wopr_zb + led_pitch - 0.7]) cube([wopr_pw - 2 * bezel_in, 1.6, 1.4]);   // divider in the gap row
    }
    if (show_leds) for (l = leds) led_fitted(l[0], l[1], l[2]);
}
// Row labels on a separate printed strip, so rows can be relabelled without reprinting the panel
// (EPICAC: row 3 and the spares may still change). The strip (2 mm) sits in a 2.2 mm recess left of the
// grid, trapped by the bezel at top and bottom; lift the panel out to swap it. Text engraved, paint-filled.
module wopr_label_strip() {
    color([0.20, 0.21, 0.24]) translate([bezel_in + 1, -0.01, wopr_zg - led_pitch / 2]) cube([wopr_lab + wopr_m - led_pitch / 2 - bezel_in - 2, 0.6, epicac_rows * led_pitch]);
    for (r = [0 : epicac_rows - 1]) {
        t = epicac_row_labels[epicac_rows - 1 - r];
        if (t != "") color([0.92, 0.90, 0.84]) translate([bezel_in + 3, -0.2, wopr_zg + r * led_pitch]) rotate([90, 0, 0])
            linear_extrude(0.2) text(t, size=2.6, halign="left", valign="center", font="Liberation Sans:style=Bold");
    }
}
module wopr_back(ex=0) {
    leds = wopr_leds();
    translate([0, ex, 0]) color([0.85, 0.85, 0.80]) retainer(wopr_pw, wopr_ph, leds);
    translate([0, 2 * ex, 0]) driver_board(wopr_pw, wopr_ph, epicac_driver_allow, "EPICAC driver", 5, top=true);
}

// ---- status face: TRACK POWER cell over PI TEMP cell -----------------------------------------------
// (sizes come from the tower: FW x FH, set by the caller)
function status_leds(fw, fh) = concat(
    [for (i = [0 : 2]) [fw / 2 + (i - 1) * 22, fh - 30, lamp_colours[i]]],
    [for (i = [0 : len(bar_colours) - 1]) [fw / 2 - 8, 18 + i * bar_pitch, bar_colours[i]]]);
module status_panel(fw, fh, show_leds=true) {
    leds = status_leds(fw, fh);
    split = fh - 48;                                            // line between the two cells
    color([0.13, 0.14, 0.16]) difference() {
        panel_plate(fw, fh, leds);
        engraved_text(fw / 2, fh - 13, "TRACK POWER", 5);
        engraved_text(fw / 2 + 18, (split) / 2 + 4, "PI TEMP", 6, 90);
    }
    color(status_bezel_colour) bezel(fw, fh);
    label_fill(fw / 2, fh - 13, "TRACK POWER", 5);
    label_fill(fw / 2 + 18, (split) / 2 + 4, "PI TEMP", 6, 90);
    color([0.30, 0.31, 0.34]) {
        // cell divider: a full-width bar, so the two groups read as two
        translate([0, -bezel_h, split - 1.5]) cube([fw, bezel_h, 3]);
        // lamp visors (signal-style hoods) over each track-power LED
        for (i = [0 : 2]) translate([fw / 2 + (i - 1) * 22, 0, fh - 30]) rotate([90, 0, 0])
            difference() { cylinder(d=led_dd() + 7, h=6); translate([0, 0, -1]) cylinder(d=led_dd() + 4, h=8); translate([-10, -20, -1]) cube([20, 18, 8]); }
        // thermometer: a stem outline round the bar and a bulb round LED 1
        tx = fw / 2 - 8;
        translate([tx, 0, 18]) rotate([90, 0, 0]) difference() { cylinder(d=led_dd() + 9, h=1.2); translate([0, 0, -1]) cylinder(d=led_dd() + 6.6, h=3.4); }
        for (s = [-1, 1]) translate([tx + s * (led_dd() / 2 + 2.6) - 0.6, -1.2, 18 + led_dd() / 2 + 3]) cube([1.2, 1.2, (len(bar_colours) - 1) * bar_pitch]);
    }
    // colour ticks beside each bar LED (printed in the LED's colour, or painted)
    for (i = [0 : len(bar_colours) - 1]) color(bar_colours[i]) translate([fw / 2 - 8 - led_dd() / 2 - 9, -0.8, 18 + i * bar_pitch - 0.8]) cube([4, 0.8, 1.6]);
    if (show_leds) for (l = leds) led_fitted(l[0], l[1], l[2]);
}
module status_back(fw, fh, ex=0) {
    leds = status_leds(fw, fh);
    translate([0, ex, 0]) color([0.85, 0.85, 0.80]) retainer(fw, fh, leds);
    translate([0, 2 * ex, 0]) driver_board(fw, fh, status_driver_allow, "bar + lamp", 8);
}
