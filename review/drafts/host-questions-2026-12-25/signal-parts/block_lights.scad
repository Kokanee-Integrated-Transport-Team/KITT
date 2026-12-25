// KITT block lights, second draft (2026-12-25): five 5 mm lights in a row, one fixture per block.
// 1 to 3 white, 4 and 5 red (owner, 2026-12-12). Lies flat in a row so it is never confused with a signal, which stands upright.
// New: stands on the same short mast, foot and base as the signals (turnout_signal_masts.scad), no socket (D-725), wires go down the mast.
// DRAFT: not printed, not tested. Export:  openscad -D 'part="head"' -D 'label="B1"' -o head_B1.stl block_lights.scad
// Parts: head, cover (print these); mast_low, foot, base come from turnout_signal_masts.scad.   cut_head = picture only.   Units: mm.
use <turnout_signal_masts.scad>
part = "head";
label = "B1";
$fn = 64; eps = 0.01;
led_d = 5.0; led_rim_d = 5.8; led_rim_t = 1.0; led_len = 8.6;   // common size, MEASURE ONE FIRST
pitch = 9; gap = 3; count = 5; white = 3;                       // a wider gap parts the white lights from the red ones
wall = 1.6; t_face = 2.5; cav = 4.5; d = cav + t_face;          // same depth as the signal housings
h = 14; w = count * pitch + gap + 2 * wall + 2;                 // 53.2 wide
boss_h = 5; boss_w = 9; mast_d = 4.25; mast_in = 3.5; bore = 2.6;
cover_t = 1.2; led_z = 8.4;
function led_x(i) = (i - (count - 1) / 2) * pitch + (i < white ? -gap / 2 : gap / 2);
// assembled: x along the row, y = 0 back to d face, z = 0 bottom of the boss
module head() {
    difference() {
        union() {
            translate([-w / 2, 0, boss_h]) cube([w, d, h]);
            translate([-boss_w / 2, 0, 0]) cube([boss_w, d, boss_h + eps]);
        }
        translate([-w / 2 + wall, -eps, boss_h + wall]) cube([w - 2 * wall, cav + eps, h - 2 * wall]);
        translate([0, d / 2, -eps]) cylinder(d = mast_d, h = mast_in + eps);
        translate([0, d / 2 - 0.6, 0]) cylinder(d = bore, h = boss_h + wall + 1);
        for (i = [0 : count - 1]) {
            translate([led_x(i), cav - 1, boss_h + led_z]) rotate([-90, 0, 0]) cylinder(d = led_d + 0.25, h = t_face + 2);
            translate([led_x(i), d - 0.5, boss_h + 1.3]) rotate([90, 0, 180]) linear_extrude(1) text(str(i + 1), size = 2.6, halign = "center", font = "Arial:style=Bold");
        }
        translate([0, d / 2, boss_h + h - 0.6]) rotate([0, 0, 180]) linear_extrude(1) text(label, size = 4.2, halign = "center", valign = "center", font = "Arial:style=Bold");
    }
}
module cover() {
    translate([-w / 2, -cover_t, boss_h]) cube([w, cover_t, h]);
    translate([-w / 2 + wall + 0.15, -eps, boss_h + wall + 0.15]) cube([w - 2 * wall - 0.3, 0.9, h - 2 * wall - 0.3]);
}
module leds() { for (i = [0 : count - 1]) translate([led_x(i), cav - led_rim_t, boss_h + led_z]) rotate([-90, 0, 0]) led(); }
if (part == "head") rotate([90, 0, 0]) head();                              // open back on the bed, lights up
if (part == "cover") translate([0, 0, cover_t]) rotate([90, 0, 0]) cover();
if (part == "cut_head") difference() { head(); translate([-2.1, -1, -1]) cube([4.2, 1 + d / 2 - 0.3, boss_h + wall + 1.01]); }
if (part == "head_paint") for (i = [0 : count - 1]) translate([led_x(i), d - 0.45, boss_h + 1.3]) rotate([90, 0, 180]) linear_extrude(0.4) text(str(i + 1), size = 2.6, halign = "center", font = "Arial:style=Bold");
if (part == "check") { intersection() { head(); cover(); } intersection() { head(); leds(); } intersection() { cover(); leds(); } }
echo(w = w, depth = d + cover_t, height = boss_h + h, light_centre_above_shelf = 2 + 15 + 15 + boss_h + led_z, total = 2 + 15 + 15 + boss_h + h);
