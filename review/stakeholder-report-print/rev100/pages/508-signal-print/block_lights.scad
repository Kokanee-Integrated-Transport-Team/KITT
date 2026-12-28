// KITT block lights, fourth draft (2026-12-25): six 5 mm lights in a row, one fixture per block.
// Colours as in real life (host 2026-12-25): 1 and 2 red (track occupied, as on a control panel), 3 white (route planned),
// 4 and 5 yellow (fault, Ron's choice), P lunar white (as the power light of a crossing cabinet).
// P power: lit while the box has power and its program runs, so a dark P means: do not trust the others.
// Seen from the aisle, left to right: P, a wider gap, 1 current (red, wired to the BD20 track detector), 2 sensor (red) and 3 logic (white, turnout box),
// a wider gap, 4 computer lost and 5 controller lost (yellow, self-flashing, fed by the rest contact of the keep-alive relay).
// 9 wires in the mast: 1 and 5 have a pair each, P and 2 to 4 share +5 V. 5 resistors in the foot; the one of light 5 sits in the
// turnout box, before the cable, so a cable fault cannot feed the always-on 5 V into the light supply. Lies in a row, so nobody takes it for a signal, which stands upright.
// Replaces the one-piece body of hardware/3d/block-lights/block_lights.scad: its head hung over the print bed and its front wall was thin.
// Like real freight equipment (host 2026-12-25): a hood on every light, a white sign with block, line and mile, and the foot looks like a
// trackside equipment case. No A plate: that belongs on a signal a train must obey (CROR 439), and this is not a signal.
// Stands on the mast and base of the turnout signals (turnout_signal_masts.scad); the case has the same inside as their foot. No socket: the wires go down the mast.
// DRAFT: not printed, not tested. Export:  openscad -D 'part="head"' -D 'label="B1"' -o head_B1.stl block_lights.scad
// Print: head, cover, sign, case. From turnout_signal_masts.scad: mast_low (test table) or mast_high (shelf at 2.3 m), base.   Units: mm.
use <turnout_signal_masts.scad>
part = "head";
label = "B1"; line = "NELSON LINE"; mile = "MILE 0.4";     // example: distance from loading in HO miles (18.5 m each)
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
    for (i = [0 : count - 1]) translate([led_x(i), d - eps, boss_h + led_z]) rotate([-90, 0, 0]) intersection() {     // hoods
        difference() { cylinder(d = led_d + 2.3, h = 5.4); translate([0, 0, -1]) cylinder(d = led_d + 0.7, h = 8); }
        translate([-6, -6, -1]) cube([12, 7, 8]);
    }
}
sign_w = 38; sign_h = 9.4; sign_t = 1.2; sign_z = -4.6;            // glued on the front of the socket block, below the lights
module sign_text() {
    translate([12.8, 0, sign_z + 2.2]) rotate([90, 0, 180]) num(label, 5);
    translate([-5, 0, sign_z + 5.3]) rotate([90, 0, 180]) num(line, 2.3);
    translate([-5, 0, sign_z + 1.7]) rotate([90, 0, 180]) num(mile, 2.3);
}
module sign() { translate([-sign_w / 2, d, sign_z]) cube([sign_w, sign_t, sign_h]); }
module sign_ink() { intersection() { translate([0, d + sign_t, 0]) sign_text(); translate([-30, d + sign_t - eps, -20]) cube([60, 0.3, 40]); } }
f_w = 16; f_l = 22; f_h = 15;                                      // outside of foot(): door side is +x, towards the room
module case() {
    difference() {
        union() {
            foot();
            translate([0, 0, f_h - 1.6]) linear_extrude(1.6) offset(1) square([f_w, f_l], center = true);             // roof edge
            for (s = [-1, 1]) translate([f_w / 2 - eps, s * 4.6 - 4.2, 1.4]) cube([0.6, 8.4, 11]);                    // two doors
            for (s = [-1, 1], z = [3, 6.4, 9.8]) translate([f_w / 2 + 0.3, s * 9, z]) cylinder(d = 1, h = 1.6, $fn = 16);   // hinges
            translate([f_w / 2, 0.9, 5]) cube([1.2, 0.9, 3.4]);                                                         // handle
        }
        for (s = [-1, 1], k = [0 : 2]) translate([f_w / 2 + 0.2, s * 4.6 - 2.4, 9 + k * 1.1]) cube([1, 4.8, 0.5]);      // vents
        translate([0, 0, f_h - 4]) cylinder(d = 4.25, h = 6);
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
if (part == "sign") rotate([-90, 0, 0]) translate([0, -d, 0]) sign();
if (part == "sign_view") sign();
if (part == "sign_ink") sign_ink();
if (part == "case") translate([0, 0, f_h]) rotate([180, 0, 0]) case();
if (part == "cut_case") back_off(40) case();
if (part == "check") { intersection() { head(); sign(); } intersection() { sign(); leds(); } intersection() { head(); cover(); } intersection() { head(); leds(); } intersection() { cover(); leds(); } }
echo(light_centre_low = 17 + 15 + boss_h + led_z, total_low = 17 + 15 + boss_h + h, light_centre_high = 17 + 45 + boss_h + led_z, total_high = 17 + 45 + boss_h + h);
