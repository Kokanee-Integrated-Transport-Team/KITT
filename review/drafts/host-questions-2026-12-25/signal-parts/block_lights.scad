// KITT block lights, third draft (2026-12-25): six 5 mm lights in a row, one fixture per block.
// Colours as in real life (host 2026-12-25): 1 and 2 red (track occupied, as on a control panel), 3 white (route planned),
// 4 and 5 yellow (fault, Ron's choice), P lunar white (as the power light of a crossing cabinet).
// P power: lit while the box has power and its program runs, so a dark P means: do not trust the others.
// Seen from the aisle, left to right: P, a wider gap, 1 current (red, wired to the BD20 track detector), 2 sensor (red) and 3 logic (white, turnout box),
// a wider gap, 4 computer lost and 5 controller lost (yellow, self-flashing, fed by the rest contact of the keep-alive relay).
// 9 wires in the mast: 1 and 5 have a pair each, P and 2 to 4 share +5 V. 5 resistors in the foot; the one of light 5 sits in the
// turnout box, before the cable, so a cable fault cannot feed the always-on 5 V into the light supply. Lies in a row, so nobody takes it for a signal, which stands upright.
// Replaces the one-piece body of hardware/3d/block-lights/block_lights.scad: its head hung over the print bed and its front wall was thin.
// Stands on the same mast, foot and base as the turnout signals (turnout_signal_masts.scad). No socket: the wires go down the mast.
// DRAFT: not printed, not tested. Export:  openscad -D 'part="head"' -D 'label="B1"' -o head_B1.stl block_lights.scad
// Print: head, cover. From turnout_signal_masts.scad: mast_low (test table) or mast_high (shelf at 2.3 m), foot, base.   Units: mm.
use <turnout_signal_masts.scad>
part = "head";
label = "B1";
$fn = 64; eps = 0.01;
led_d = 5.0; led_rim_d = 5.8; led_rim_t = 1.0; led_len = 8.6;   // common size, MEASURE ONE FIRST
xs = [25.5, 13.5, 4.5, -4.5, -16.5, -25.5]; names = ["P", "1", "2", "3", "4", "5"]; count = 6;
wall = 1.2; t_face = 2.5; cav = 4.5; d = cav + t_face;          // 7 deep, as the signal housings
w = 60; h = 12; led_z = 7;
boss_w = 12; boss_h = 5.5; mast_d = 4.25; mast_in = 3.5; bore = 2.6;
cover_t = 1.2;
// light 1 is on the left for a person in front of it, so on the +x side
function led_x(i) = xs[i];
module num(t, s) { linear_extrude(1) text(t, size = s, halign = "center", font = "Arial:style=Bold"); }
module texts(dep) {
    for (i = [0 : count - 1]) translate([led_x(i), d - dep, boss_h + 1.0]) rotate([90, 0, 180]) translate([0, 0, 0]) num(names[i], 2.2);
    translate([0, d - dep, 1.2]) rotate([90, 0, 180]) num(label, 3.4);
}
module head() {                                                  // assembled: y = 0 back to d face, z = 0 bottom of the socket block
    difference() {
        union() { translate([-w / 2, 0, boss_h]) cube([w, d, h]); translate([-boss_w / 2, 0, 0]) cube([boss_w, d, boss_h + eps]); }
        translate([-w / 2 + wall, -eps, boss_h + wall]) cube([w - 2 * wall, cav + eps, h - 2 * wall]);
        translate([0, d / 2, -eps]) cylinder(d = mast_d, h = mast_in + eps);
        translate([0, d / 2 - 0.6, 0]) cylinder(d = bore, h = boss_h + wall + 1);
        for (i = [0 : count - 1]) translate([led_x(i), cav - 1, boss_h + led_z]) rotate([-90, 0, 0]) cylinder(d = led_d + 0.25, h = t_face + 2);
        translate([0, 0, 0]) texts(0.5);
    }
}
module cover() {
    translate([-w / 2, -cover_t, boss_h]) cube([w, cover_t, h]);
    translate([-w / 2 + wall + 0.15, -eps, boss_h + wall + 0.15]) cube([w - 2 * wall - 0.3, 0.9, h - 2 * wall - 0.3]);
}
module leds() { for (i = [0 : count - 1]) translate([led_x(i), cav - led_rim_t, boss_h + led_z]) rotate([-90, 0, 0]) led(); }
if (part == "head") rotate([90, 0, 0]) head();                              // open back on the bed, lights up
if (part == "cover") translate([0, 0, cover_t]) rotate([90, 0, 0]) cover();
if (part == "cut_head") difference() { head(); translate([-2.1, -1, -1]) cube([4.2, 1 + d / 2 - 0.3, boss_h + wall + 1.01]); }                    // picture only
if (part == "paint") intersection() { texts(0.45); translate([-w, d - 0.45, -1]) cube([2 * w, 0.35, 40]); }                                   // picture only
                                                                                                      // picture only
if (part == "check") { intersection() { head(); cover(); } intersection() { head(); leds(); } intersection() { cover(); leds(); } }
echo(light_centre_low = 17 + 15 + boss_h + led_z, total_low = 17 + 15 + boss_h + h, light_centre_high = 17 + 45 + boss_h + led_z, total_high = 17 + 45 + boss_h + h);
